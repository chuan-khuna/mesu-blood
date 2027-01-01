# Containers, joining and new codecs

Three kinds of work that are easily mixed up:

| Work | What happens | Cost | Needs |
| --- | --- | --- | --- |
| remux | the same streams in another box | reading and writing | a reader and a writer of containers |
| join | two files with one stream each into one box | the same | the same |
| transcode | decode and encode again | much time, lower quality | codecs |

**Almost every download needs only the first two.** yt-dlp joins with `-c copy`. Transcoding is for MP3, GIF and odd wishes.

## Joining without ffmpeg

Video and sound from YouTube are fragmented MP4: one `moov` with the description, then many pairs of `moof` and `mdat`. To join
two of them:

1. Put both `trak` boxes in one `moov`, and both `trex` in its `mvex`. Give the sound the track number 2.
2. Write this track number in every `tfhd` of the sound too.
3. Sort all pairs by their start (`tfdt` divided by the scale of the track), and number them again in `mfhd`.
4. Leave out `sidx`. Copy everything else as it is.

A Python script did this on 2027-01-01 in about 50 lines, and then
[Blood in about 150](../raw/blood-youtube-trials-2027-01-01.md), in 12 ms for 42 MB. ffmpeg decoded the result without an error, and both streams had the
same checksums as before. The script and its limits are in [the probes](../raw/media-downloader-probes-2027-01-01.md).
Positions in the file must be relative to the `moof`. The script stops if they are not.

Two details are open: an edit list (`edts`) counts in the scale of the movie, so it must be converted if the two files differ
(here the sound had none), and no player except ffmpeg was tried.

## Harder cases

- **MP4 that is not fragmented** has one table of positions for the whole file. Joining must write this table again. Which kind Reddit
  sends was not checked.
- **MPEG-TS from HLS into MP4**: take the packets apart, turn start codes into lengths, build the tables. Much more work than
  joining. A `.ts` file can be kept as it is at first.
- **WebM**: another container. It is not needed for quality: YouTube had av1 in mp4 up to 2160p.
- **MP3, GIF**: need codecs. Blood has none, so this means ffmpeg. Saving the m4a or opus that the site has is faster and better.

Write to a temporary file and rename it, as [every download](resumable-downloads.md) does.
