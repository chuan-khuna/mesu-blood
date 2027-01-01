# HLS and DASH: a file in many pieces

A playlist names hundreds of short pieces. Load them, put them together in order, and the result is the file.

- **HLS** is text, `.m3u8`. A master playlist lists qualities, a media playlist lists pieces. Only the second has
  `#EXT-X-TARGETDURATION`. Pieces are MPEG-TS or fragmented MP4.
- **DASH** is XML, `.mpd`. Pieces are fragmented MP4 or WebM, and addresses often come from a template with a number.

What a reader of HLS must know:

| Tag | Meaning |
| --- | --- |
| `EXT-X-MAP` | the head of the file. It goes first |
| `EXT-X-KEY` | AES-128-CBC. Without an IV, the number of the piece is the IV. Keep each key by its address |
| `EXT-X-BYTERANGE` | many pieces are in one file |
| `EXT-X-MEDIA-SEQUENCE` | the number of the first piece |
| `EXT-X-DISCONTINUITY` | the streams change here, often for an advertisement |

- **Load several at once, write in order.** Keep a file with the number of the last written piece to go on after a break. If it
  does not fit the output, start again.
- **The size is a guess**: the average of the finished pieces times their number. Say "about".
- **A missing piece** is a gap in the video. yt-dlp goes on, except for the first piece of DASH. Tell the person.
- **Refuse DRM.** Other methods than `AES-128` in `EXT-X-KEY` usually mean it.
- **Live streams** have no end in the playlist. Leave them out.

In Blood, the text and `xml` are easy, and `par_map` or `scope(max_concurrency = N)` loads the pieces. AES-CBC is missing in
`std.crypto`, but `bcrypt.dll` has it, so it can be one more function in an `extern service`. MPEG-TS needs
[a remux](containers-and-merging.md) to become mp4.
