# Licences of cobalt and yt-dlp

| Source | Licence | For Mesu |
| --- | --- | --- |
| yt-dlp, source code | Unlicense, public domain | port freely |
| yt-dlp, the released `.exe` | GPLv3+ as a whole | may be started as a separate program. To ship it, follow the GPL |
| solver for YouTube (EJS) | Unlicense, with parts under ISC and MIT | fine with their notices |
| cobalt, `api/` | AGPL-3.0 | a port is a derived work, so the whole program is under AGPL-3.0 |
| cobalt, `web/` | CC BY-NC-SA 4.0 | do not copy code or pictures. Learn from it |
| cobalt, name and mascots | all rights reserved | do not use |
| [smear](sound-to-mp3.md) | MIT | its packages may be in the program, with the licence beside them |
| ffmpeg | LGPL or GPL, by build | as a separate program |

- **Mesu holds AGPL-3.0 code already**, [Firecrawl](firecrawl.md). A port from `api/` adds no new duty. It does make it harder to
  take Firecrawl out later, so port sites from yt-dlp where both have them.
- **`web/` is different.** "Not commercial" does not go together with the AGPL. Ideas are free: one input, a queue, steps.
- Write the source and the commit at the top of each ported file.

This is a reading of the licence files, not legal advice. See [cobalt](cobalt.md) and [yt-dlp](yt-dlp.md).
