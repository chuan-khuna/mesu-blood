# yt-dlp

A command line program that downloads from almost every site. Details: [findings](../raw/yt-dlp-source-2027-01-01.md).

- **A strict contract between sites and core.** 2,040 [extractors](extractor-contract.md) only describe. The core chooses,
  downloads and joins.
- **Describe everything, choose later.** An extractor lists all formats, and [one sorter](format-choice.md) ranks them.
- **The protocol picks the downloader**, not the site: plain HTTP, [fragments](fragment-downloads.md), or ffmpeg.
- **Helpers for messy pages.** Most sites are short because [finding data](page-data.md) is shared. The median file has 116
  lines.
- **Assume that it breaks.** Retries, resuming, fallbacks and tests are everywhere.

The upkeep is the real cost. Each year from 2023 to 2025 had between 461 and 530 commits for extractors. In 2026 there were
291, and 77 of them were for [YouTube](youtube.md). 103 files hold an extractor that is marked as broken. A rewrite gets
none of these repairs for free.

Its code is in the public domain, so its logic may be ported line by line ([licences](downloader-licences.md)). That makes it
the best source for single sites, while [cobalt](cobalt.md) is the better model for the whole. What this
means for Mesu: [a media downloader in Blood](media-downloader-in-blood.md).
