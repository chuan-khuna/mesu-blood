# Choosing a format

Give each format a list of values and compare the lists from left to right. Then "best" is one sort and no pile of conditions.

- **First what the person wants**, then what is good: has video, language, resolution, frames, codec, sound codec, bitrate, and at
  the end things that only break ties.
- **Resolution is the shorter side.** Otherwise a vertical 1080 by 1920 video counts as 1920p.
- **"1080p" means at most 1080p.** If nothing fits, take the smallest above it.
- **Choose video and sound separately**, and compare the pair with the best finished file. The best quality is nearly always
  separate. On YouTube every listed format was.
- **The codec decides more than quality.** yt-dlp prefers av1, then vp9, then h264. cobalt uses h264, because it plays
  everywhere. For a person without plans for the file, h264 is the better default. [Hirudin](hirudin.md#which-picture) goes one step further: up to 1080p
  it takes a smaller h264 before a larger av1, because [av1 did not play in Windows](../raw/hirudin-checks-2027-01-01.md).
- **Choose a pair that fits one [container](containers-and-merging.md).** h264 or av1 with m4a goes into mp4. Opus in mp4 is valid,
  but some players refuse it.
- **Never offer** formats with DRM, or formats whose address is known not to work.

yt-dlp has a language for this (`bestvideo*+bestaudio/best`). A window does not need it: quality, codec and "only sound" are
three controls. Source: `FormatSorter` in [yt-dlp](../raw/yt-dlp-source-2027-01-01.md).
