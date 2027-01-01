# Notes

## The app

- [Architecture](architecture.md) - how the parts fit together, why there is no C, what Windows does with AVIF, drawing during a resize, the button in the title strip, the list of the tools, the icons, the name, the shared list of files, the dithered bars, and pitfalls in Blood 0.0.27
- [Firecrawl](firecrawl.md) - why its source is in `vendor/`, how the app calls it without a command line, what the licence means, how a run stops and goes on, which files belong to it, and what is left out
- [X likes](x-likes.md) - how the X likes downloader became the third tool, where its engine is, which files it keeps, what to do when X changes, and what was never checked

## Media downloaders

- [A media downloader in Blood](media-downloader-in-blood.md) - the answer: the core of yt-dlp yes, its sites one by one; what is missing in Blood, the shape, and the open decisions
- [Hirudin](hirudin.md) - the engine of the YouTube tool: its files, the way of a video, what it offers first, what to do when YouTube changes, and what comes next
- [cobalt](cobalt.md) - summary: one input, 21 sites, separate steps, and which half a desktop program does not need
- [yt-dlp](yt-dlp.md) - summary: a strict contract, 2,040 extractors, and what their upkeep costs
- [Link matching](link-matching.md) - any form of a link becomes one site and one id
- [Extractor contract](extractor-contract.md) - code for a site only describes; it never downloads
- [Page data](page-data.md) - where sites keep the address of the media, best places first, and links of unknown sites
- [Action decision](action-decision.md) - a pure step that turns what exists and what is wanted into a plan
- [Format choice](format-choice.md) - sort by a list of values; why h264 is the better default
- [Containers and merging](containers-and-merging.md) - remux, join and transcode; how the fragments of YouTube become an ordinary MP4 without ffmpeg
- [From the sound of YouTube to MP3](sound-to-mp3.md) - why M4A is the usual choice, how the packages of smear make an MP3, why not the codecs of Windows, and the limits
- [Resumable downloads](resumable-downloads.md) - `.part`, `Range`, checks, chunks, and what `src/x/` has already
- [Fragment downloads](fragment-downloads.md) - HLS and DASH, keys, order, missing pieces
- [Link expiry](link-expiry.md) - keep the request and not the address; renew after a 403
- [YouTube](youtube.md) - clients, challenges, tokens, and the way without JavaScript that worked on 2027-01-01
- [Reliable YouTube](youtube-reliability.md) - the rules for each download, limited visitor ids, the client in the settings file, a JavaScript interpreter as the second way, and clear messages
- [Browser impersonation](browser-impersonation.md) - TLS fingerprints, why YouTube refuses Blood's TLS, and the TLS of Windows as the way around
- [Browser cookies](browser-cookies.md) - logins through a cookie file or the browser's own store
- [Download queue](download-queue.md) - the window: one input, a look before the choice, states, steps, progress, another try
- [File names](file-names.md) - full-width twins, length, and names that come from strangers
- [Downloader licences](downloader-licences.md) - what may be ported from which project

## How X works

- [X web API client](x-web-api.md) - the session, headers, signature, endpoints, limits and errors of X, as gallery-dl uses them
- [Timelines and media](x-timelines-and-media.md) - how a page of likes becomes a list of files, and which posts are left out
