# Where sites keep the address of the media

Try them in this order, because the first ones change least:

1. **An open JSON API.** Bluesky, Reddit, Streamable. Over half of the extractor files of yt-dlp load JSON.
2. **The API of the site's own player**, often GraphQL. Twitch and Dailymotion need a token that anybody can get. Keep it until
   it expires, and get a new one after an error.
3. **JSON inside the page**: `window.__x = {...}`, `__NEXT_DATA__`, JSON-LD. Find the start, then read one whole JSON value. A
   regex for the end breaks on nested brackets.
4. **Tags**: `og:video`, `<video>`, `<source>`.
5. **A regex on the page.** The last choice.
6. **A guessed address**, checked with HEAD. Reddit's sound is found this way.

## A link of no known site

The generic extractor of yt-dlp reads the first 512 bytes. They tell a media file, a playlist (`#EXTM3U`), XML or a page
apart. For a page it looks for known players, then for tags. Mesu could do the first half cheaply: a direct link to a file or
to a playlist just works.

## In Blood

`std.json`, `html`, `xml` and `regex` cover this. Missing is a reader for JavaScript objects that are not JSON (`{a:1,}`). yt-dlp
has `js_to_json` for that, and it can be ported. [X](x-web-api.md) is a worked example of way 2.
