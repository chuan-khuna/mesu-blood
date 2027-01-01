# One link, one site, one id

People paste the same video in ten forms. Make one canonical form first, and match only that.

1. **Rewrite aliases.** `youtu.be/x`, `/shorts/x` and `/live/x` become `/watch?v=x`. `vxtwitter.com` becomes `twitter.com`.
2. **Remove the rest.** Query, except what the site needs, and login, port and fragment.
3. **Check the host** by its registrable domain and a list of allowed subdomains. `youtube.com.evil.example` is not YouTube.
4. **Match patterns that are data**, such as `video/:id`, and check the length of each part.
5. **Resolve short links** with a request that does not follow the answer. The target must be the same site.

The result is a site and its parts, for example YouTube and `aqz-KE-bpKQ`. It is also the key for "already downloaded", so
ask the archive before any request to the site.

yt-dlp does it otherwise: each [extractor](extractor-contract.md) has a regex, and the first that fits wins. This scales to
2,040 classes. For twenty sites, patterns as data are easier to read and test. In Blood both are possible, as a pure function.

Sources: cobalt `url.js:9` to `:235`, yt-dlp `YoutubeDL.py:1705` ([cobalt](../raw/cobalt-source-2027-01-01.md),
[yt-dlp](../raw/yt-dlp-source-2027-01-01.md)).
