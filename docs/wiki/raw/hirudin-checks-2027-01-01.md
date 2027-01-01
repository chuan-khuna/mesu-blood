# Checks of Hirudin, the YouTube tool

Run on 2027-01-01 with the real package `mesu.hirudin` and the real window, Blood 0.0.27, Windows 11, without a login, from one
address and one network. The numbers of the times are single runs.

## Downloads

| Video | Kept | Result |
| --- | --- | --- |
| `aqz-KE-bpKQ` | everything, 1080p | 292,396,292 bytes in 9.3 s, H.264 and AAC |
| the same | everything, 2160p | 711,644,728 bytes in 39 s, AV1 and AAC |
| `CHqg6qOn4no`, `M4gD1WSo5mA`, `lsguqyKfVQg`, `x41yOUIvK2k` | everything, 720p | saved in 2 to 7 s, H.264 and AAC |
| `YE7VzlLtp-4`, `lsguqyKfVQg`, `M4gD1WSo5mA`, `eQcmzGIKrzg`, `x41yOUIvK2k`, `CHqg6qOn4no` | only sound | saved in 1 to 12 s, AAC |
| `Tq92D6wQ1mg` | | refused: "Sign in to confirm your age" |
| `jfKfPfyJRdk` | | refused: live |
| `notavideo00` | | refused: "This video is unavailable" |

ffprobe read the streams, and ffmpeg decoded all of the first file without an error.

**Killed in the middle.** The process was killed after 4 s, with 157,286,400 bytes in the `.part` file. The next run went on, and the
finished file had the same SHA-256 as that of a run without a break.

**In the window.** Three links in the field: two videos saved one after the other, and the third failed with its reason.

## Which files the players of Windows play

Two engines, both started from PowerShell with the sound off: *old* is `System.Windows.Media.MediaPlayer`, *new* is
`Windows.Media.Playback.MediaPlayer`. A file plays when the position moves on, also after a jump.

| File | Old | New |
| --- | --- | --- |
| H.264 and AAC, fragmented, from the `join.blood` of [the trials](blood-youtube-trials-2027-01-01.md) | no | starts, and stops at the jump |
| H.264 and AAC, ordinary MP4 from ffmpeg | yes | not tried |
| H.264 and AAC, ordinary MP4 from `mp4.blood` | yes | yes |
| AAC alone, ordinary, from `mp4.blood` or from ffmpeg | no answer for both | yes |
| AAC alone, fragmented, as YouTube sends it | no answer | yes |
| AV1, from `mp4.blood` or from ffmpeg | no | no |
| AV1 from the encoder of ffmpeg, no YouTube in it | not tried | no |

So the old engine cannot judge a file with only sound. AV1 did not play although the AV1 Video Extension 2.0.35 is installed. The
apps of Windows themselves were not opened, so they may do better.

## What YouTube offers in MP4

Twelve videos. Ten of them had H.264 up to their largest size. `YE7VzlLtp-4` had H.264 up to 720p and AV1 up to 1080p.
`aqz-KE-bpKQ` had H.264 up to 1080p and AV1 up to 2160p.
