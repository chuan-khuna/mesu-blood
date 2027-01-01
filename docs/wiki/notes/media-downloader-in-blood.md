# A media downloader in Blood

Can cobalt or yt-dlp be written again in Blood, with a window? This note answers that and sums up the others.

**cobalt: yes.** It is 21 sites and one clear path from link to file. It fits Mesu as a fourth tool. Only MP3, GIF
and other new codecs stay out of reach without ffmpeg. **All of yt-dlp: no.** Its core would fit, but it has 2,040 extractors, and hundreds of commits a
year keep them alive. Blood is not the obstacle there. The sites are.

## What decides it

| Need | Blood 0.0.27 | Way |
| --- | --- | --- |
| Load pages, APIs and files | has it | `http`, and the download code of `src/x/` |
| Queue, pause, stop, window | has it | the pattern of [the other tools](architecture.md) |
| Sites with only TLS 1.2 (Streamable) | not in `http` | `tls12` in `vendor/` |
| One finished file | has it | enough for 13 of cobalt's 21 sites |
| [Join video and sound](containers-and-merging.md) | nothing | write it: a test script did it in about 50 lines |
| [HLS and DASH](fragment-downloads.md) | nothing | write the parsers; AES-CBC from Windows |
| [YouTube](youtube.md) | no JavaScript | a client that needs none. It worked on 2027-01-01 |
| MP3, GIF, other codecs | nothing | keep the original sound (m4a, opus), or use ffmpeg |
| [Look like a browser](browser-impersonation.md) | no | leave such sites out |
| [Logins](browser-cookies.md) | has SQLite, AES-GCM | public content first, a cookie file later |

## Shape

An engine package, for example `src/media/`, that knows nothing of the window, as `src/x/` does:

1. [Link](link-matching.md): any form of a link becomes one site and one id.
2. [Extractor](extractor-contract.md): a site and an id become a description with formats. It [finds the data](page-data.md).
3. [Decision](action-decision.md): a description and the wishes of the person become a plan. It [chooses the
   format](format-choice.md) and [the name](file-names.md).
4. Download: the plan becomes files. They can [go on later](resumable-downloads.md), come in
   [fragments](fragment-downloads.md), and get [a new link](link-expiry.md) when the old one ends.
5. [Join](containers-and-merging.md), rename, done. The [queue](download-queue.md) shows all of it.

Steps 1 and 3 are pure functions. Steps 2, 4 and 5 can be tested against a simulated site.

## Order

Each step gives something that works:

1. Links, queue, and one site with finished files, for example clips of Twitch. Then more of these 13 sites are cheap.
2. Joining, and with it YouTube through the client `visionos`. It needs no fragments.
3. Reddit, whose video and sound are separate files too.
4. HLS, with Bluesky.
5. More sites, one file each. X already has [its engine](x-likes.md). Streamable also needs TLS 1.2.

## Open decisions

- **May the app start other programs?** An optional `ffmpeg.exe` would give MP3 and every container. An optional
  `yt-dlp.exe` would open every other site. For [Firecrawl](firecrawl.md) the person wanted no other program.
- **Should YouTube be in it?** No other site needs so many repairs in yt-dlp: 77 of 291 commits for extractors in 2026. Its terms
  of service also do not allow downloads in general.
- **Who repairs it?** Each site can change on any day. Only sites that the person really uses are worth it.

## What was not checked

No Blood code was written or compiled for this. Blood's own TLS was tried only with the image servers of some of
these sites. The test of YouTube was one video
on one day. Sources: [cobalt](../raw/cobalt-source-2027-01-01.md), [yt-dlp](../raw/yt-dlp-source-2027-01-01.md),
[probes](../raw/media-downloader-probes-2027-01-01.md), [Blood](../raw/blood-capabilities-2027-01-01.md).
