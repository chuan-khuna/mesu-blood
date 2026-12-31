# X web API client

How gallery-dl 1.32.17 talks to X. It imitates the x.com web app: same private GraphQL API, same
headers, the user's own session cookies. Line references are to `extractor/twitter.py` unless
another file is named. Our own code is in `src/x/`, see [X likes](x-likes.md).

## Session

- Base URL: `https://x.com/i/api`, then `/graphql/<query id>/<operation>`.
- Browser imitation: Firefox headers and the Firefox TLS cipher list (`extractor/common.py:530`).
- Cookies that matter:

| Cookie | Use |
| --- | --- |
| `auth_token` | Proves the login. Without it the client falls back to a guest token. |
| `ct0` | Copied into the `x-csrf-token` header. Replaced when a response sets a new one. |
| `twid` | Holds the account's own user id. Used for `x.com/i/history/likes`. |

The cookie file is tab-separated: domain, include-subdomains, path, secure, expiry, name, value.
Lines may start with `#HttpOnly_`, which is stripped; other `#` lines are comments
(`util.py:440`).

## Request headers

Set in `TwitterAPI.__init__` (line 1370):

- `authorization`: a fixed bearer token that belongs to the web app, not to the user
- `x-csrf-token`: the `ct0` cookie
- `x-twitter-auth-type: OAuth2Session` when logged in
- `x-twitter-client-language`, `x-twitter-active-user`, `Referer` and `Sec-Fetch-*`
- `x-client-transaction-id`: computed for each request, see below

## Transaction id

X expects a signature for each method and path. The algorithm is in
`extractor/utils/twitter_transaction_id.py`.

Setup, cached for 3 hours:

1. Fetch the page. gallery-dl uses `https://x.com/home`, where a redirect means expired cookies. Our own
   program uses `https://x.com/i/jf/`, see [X's new web app](#xs-new-web-app).
2. Read the key from `<meta name="twitter-site-verification">` and base64-decode it.
3. Find the `ondemand.s` script hash in the page, fetch that script from `abs.twimg.com`, and
   extract the key-byte indices with the pattern `(x[NN], 16)`.
4. Read the four `loading-x-anim-` SVG paths from the page.
5. Use key bytes to pick one SVG row and a time, run a cubic-bezier colour and rotation
   animation to that time, and hex-encode the result. This is the animation key.

For each request:

1. Take the seconds since 1682924400 as `now`.
2. SHA-256 the text `METHOD!path!now` + `obfiowerehiring` + animation key. Keep 16 bytes.
3. Join a zero byte, the key bytes, `now` as 4 little-endian bytes, the hash and the byte `3`.
4. XOR every byte with one random byte, then base64-encode without padding.

This is the most fragile part: a change to X's pages breaks it.

### X's new web app

Checked on 2026-12-30, without cookies:

- `https://x.com/home` now belongs to a new web app, `x-web`. It has the key and the animation frames,
  but no `ondemand.s`. A logged-in run stopped for the same reason.
- `https://x.com/i/jf/` still belongs to the older web app and has all three. `sign.blood` and
  XClientTransaction 1.0.3 gave the same signature for its real data.
- That page opens with or without a login, so only an API request shows that a login is old.

Other projects use the same page, for example
[x-client-transaction-id](https://github.com/Lqm1/x-client-transaction-id/pull/24). If X removes it,
[twifork](https://github.com/PawiX25/twifork/commit/67bf6f46624dccdfbddaaab2296eae2e2479fb94) (MIT)
describes how to find the key positions in the scripts of `x-web`.

## Endpoints

Each call sends `variables`, `features` and sometimes `fieldToggles` as JSON query parameters.
Query ids are a snapshot from gallery-dl 1.32.17. X changes them, so keep them in one table. Our own table,
`src/x/operations.blood`, comes from X's main script of 2026-12-30, where the ids of
`UserByScreenName` and `Likes` were already different. `uv run src/x/tools/operations.py` updates it.

| Operation | Query id | Line |
| --- | --- | --- |
| `UserByScreenName` | `ck5KkZ8t5cOmoLssopN99Q` | 1865 |
| `Likes` | `TGEKkJG_meudeaFcqaxM-Q` | 1621 |
| `UserMedia` | `jCRhbOzdgOHp6u9H4g2tEg` | 1605 |
| `UserTweets` | `E8Wq-_jFSaU7hxVcuOPR9g` | 1561 |
| `Bookmarks` | `pLtjrO4ubNh996M_Cubwsg` | 1637 |
| `TweetResultByRestId` | `qxWQxcMLiTPcavz9Qy5hwQ` | 1502 |

`Likes` variables: `userId`, `count` (50), `includePromotedContent: false`,
`withClientEventToken: false`, `withBirdwatchNotes: false`, `withVoice: true`, and `cursor` after
the first page. The `features` flags sent with it are at lines 1460 to 1500.

## Rate limits and errors

From `_call` (line 1943) and `_handle_ratelimit` (line 2485):

| Condition | Action |
| --- | --- |
| `x-rate-limit-remaining` below 6 | May pause early: waits if the value is at or below a random 1 to 5 |
| HTTP 429 | Waits until `x-rate-limit-reset` plus 1 second, or 60 seconds without that header |
| HTTP 5xx or network failure | Retries 4 times, waiting 1, 2, 3, then 4 seconds |
| Error text starts with `timeout` | Retries at once |
| `Could not authenticate you` | Stops |
| `this account is temporarily locked` | Stops. The user must unlock the account in a browser. |
| No timeline in the reply, error source `Server` | Retries up to 9 times |

An early pause throws the current response away and requests the same page again.
