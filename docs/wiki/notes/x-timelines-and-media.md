# Timelines and media

How gallery-dl 1.32.17 turns a URL into a list of files. Line references are to
`extractor/twitter.py`. Requests are covered in [X web API client](x-web-api.md); how our own
program saves the files is in [X likes](x-likes.md).

## URL to mode

`x.com`, `twitter.com` and mirror domains such as `fxtwitter.com` all match.

| URL | Source |
| --- | --- |
| `/<user>/likes` | `Likes` |
| `/i/history/likes` | `Likes` for the logged-in account, from the `twid` cookie |
| `/<user>/media` | `UserMedia` |
| `/<user>/tweets` | `UserTweets` |
| `/<user>` | `UserMedia` first, then search for older tweets |
| `/i/bookmarks` | `Bookmarks` |
| `/<user>/status/<id>` | A single tweet |

A plain profile URL continues past the end of the media timeline by searching
`from:<user> max_id:<last id> filter:links`, then the same query without the filter
(`TwitterTimelineExtractor`, line 930). Our tool only uses `/likes`.

## Pagination

From `_pagination_tweets` (line 2116). The timeline is at
`data.user.result.timeline.timeline.instructions`.

1. Collect entries from `TimelineAddEntries` and `TimelineAddToModule`.
2. Sort entries by `entryId` prefix:
   - `tweet-`: one tweet
   - `profile-grid-`, `profile-conversation-`: a module with several tweets in `content.items`
   - `cursor-bottom-`: the next cursor
   - `tombstone-`: a removed or restricted tweet, skipped
3. Read each tweet from `itemContent.tweet_results.result`. If that object has a `tweet` key, use
   the inner object. Skip entries with `promotedMetadata`, which are ads.
4. Request the next page with the new cursor.

Stop when a page has no tweets, when there is no cursor, or when the cursor repeats. If the first
tweet on a page has no `core` user data, the page is requested again.

After an error, gallery-dl prints the last cursor so the run can resume from it.

## Tweet filters

From `items` (line 90), with the choices that our tool has at first:

| Skip when | Because |
| --- | --- |
| `retweeted_status_id_str` is present | `retweets: false` |
| `quoted_by_id_str` is present | `quoted: false` |
| `in_reply_to_user_id_str` is present | `replies: false` |
| The tweet id was already seen in this run | `unique` defaults to `true` |
| The tweet has no media | `text-tweets` defaults to `false` |

## Media selection

From `_extract_media` (line 200). Media is in `legacy.extended_entities.media`, and one tweet can
hold several items.

- **Unavailable:** skip when `ext_media_availability.status` is `Unavailable`.
- **Video and GIF:** when `video_info` is present, take the variant with the highest `bitrate`.
  The streaming playlist has no bitrate, so an MP4 wins.
- **Image:** turn `media_url_https` into `…/media/<id>?format=<ext>&name=orig`. If that fails, try
  `4096x4096`, `large`, `medium`, then `small`.

Fields available for file names include `tweet_id`, `num` (position in the tweet, from 1),
`filename` (media id), `extension`, `author` and `date`.

A tweet's date can be computed from its id: `(id >> 22) + 1288834974657` is Unix time in
milliseconds.
