# A media downloader in Blood

Can cobalt or yt-dlp be written again in Blood, with a window? This note answers that and sums up the others.

**Since 2027-01-01 the first part exists**: [Hirudin](hirudin.md) saves videos from YouTube, and it is the fourth tool of Mesu.

**cobalt: yes.** It is 21 sites and one clear path from link to file. Only GIF
and some codecs are still missing. **yt-dlp: its core yes, its sites one by one.**
On 2027-01-01 the person said that the goal is a rewrite of yt-dlp in Blood, not a window around it. The core can be written. Its
2,040 extractors are too many to take over at once, and hundreds of commits a year keep them alive. Blood is not the obstacle there. The
sites are. [Hirudin](hirudin.md) says in which order.

## What decides it

| Need | Blood 0.0.27 | Way |
| --- | --- | --- |
| Load pages, APIs and files | has it | `http`, and the download code of `src/x/` |
| Queue, pause, stop, window | has it | the pattern of [the other tools](architecture.md) |
| Sites that refuse Blood's TLS (YouTube) or have only TLS 1.2 (Streamable) | not in `http` | [WinHTTP of Windows](hirudin.md), in use |
| One finished file | has it | enough for 13 of cobalt's 21 sites |
| [Join video and sound](containers-and-merging.md) | nothing | written: `src/hirudin/mp4.blood` |
| [HLS and DASH](fragment-downloads.md) | nothing | write the parsers; AES-CBC from Windows |
| [YouTube](youtube.md) | no JavaScript yet | a client that needs none, in use since 2027-01-01 |
| [MP3](sound-to-mp3.md) | not in Blood itself | the packages of smear, in use |
| GIF, other codecs | not in Blood itself | keep what the site has; smear has packages that nobody tried here |
| [Look like a browser](browser-impersonation.md) | no | leave such sites out |
| [Logins](browser-cookies.md) | has SQLite, AES-GCM | public content first, a cookie file later |

## Shape

An engine package that knows nothing of the window, as `src/x/` does. [Hirudin](hirudin.md) has it for YouTube.

1. [Link](link-matching.md): any form of a link becomes one site and one id.
2. [Extractor](extractor-contract.md): a site and an id become a description with formats. It [finds the data](page-data.md).
3. [Decision](action-decision.md): a description and the wishes of the person become a plan. It [chooses the
   format](format-choice.md) and [the name](file-names.md).
4. Download: the plan becomes files. They can [go on later](resumable-downloads.md), come in
   [fragments](fragment-downloads.md), and get [a new link](link-expiry.md) when the old one ends.
5. [Join](containers-and-merging.md), rename, done. The [queue](download-queue.md) shows all of it.

Steps 1 and 3 are pure functions. Steps 2, 4 and 5 can be tested against a simulated site.

The order of the work is in [Hirudin](hirudin.md#order).

## Decisions

- **No other programs.** This follows from the goal of a rewrite. Packages in Blood inside the
  program are fine: MP3 comes from [smear](sound-to-mp3.md). There is no GIF for now.
- **YouTube is in it**, as the person wants it [to work reliably](youtube-reliability.md). No other site needs so many
  repairs in yt-dlp: 77 of 291 commits for extractors in 2026. Its terms of service also do not allow downloads in general.
- **Who repairs it?** Each site can change on any day. yt-dlp's repairs are public domain: after each of its releases, look at the
  changes in the extractors that Hirudin has, and port them.

## What was not checked

A [spike in Blood](../raw/blood-spike-2027-01-01.md) went from a link to the first bytes for a clip of Twitch.
[Trials](../raw/blood-youtube-trials-2027-01-01.md) loaded and joined one whole video of YouTube and opened 12. [The finished tool](../raw/hirudin-checks-2027-01-01.md)
saved several more. All of this was on one day from one address, and other sites were not tried. Sources: [cobalt](../raw/cobalt-source-2027-01-01.md), [yt-dlp](../raw/yt-dlp-source-2027-01-01.md),
[probes](../raw/media-downloader-probes-2027-01-01.md), [Blood](../raw/blood-capabilities-2027-01-01.md).
