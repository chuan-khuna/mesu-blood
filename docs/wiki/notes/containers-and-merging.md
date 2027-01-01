# Containers, joining and new codecs

Three kinds of work that are easily mixed up:

| Work | What happens | Cost | Needs |
| --- | --- | --- | --- |
| remux | the same streams in another box | reading and writing | a reader and a writer of containers |
| join | two files with one stream each into one box | the same | the same |
| transcode | decode and encode again | much time, lower quality | codecs |

**Almost every download needs only the first two.** yt-dlp joins with `-c copy`. Transcoding is for MP3, GIF and odd wishes.

## An ordinary MP4

YouTube sends fragmented MP4: a small table (`moof`) before every few seconds of data (`mdat`). Joining such files into another
fragmented one is easy, and then [the old media player of Windows does not open it, and the new one stops at a jump](../raw/hirudin-checks-2027-01-01.md).
yt-dlp lets ffmpeg rewrite even a file with only sound.

So `src/hirudin/mp4.blood` writes an ordinary file: one table (`moov`) in front, and the data behind it.

1. Read the `moov` of each file, and go through its `moof` boxes. Note for each sample its size, its length, how much later it is shown
   (`ctts`) and whether it stands alone (`stss`).
2. Sort the chunks of both tracks by time, so that picture and sound of the same moment lie side by side.
3. Build the table twice: once for its length, and then with the places of the data behind it. Above 4 GB the places need `co64`.
4. Copy the data in blocks of 4 MiB. It is never in memory as a whole.

The description of the codec (`stsd`) is copied as it is, so H.264, AV1 and AAC all work. Every length from the file is checked before it
is used, because Blood ends the program at a wrong index. A test cuts a file at every byte and changes every byte.

## Joining fragments

The first try, and not in the app. Video and sound from YouTube are fragmented MP4: one `moov` with the description, then many pairs of `moof` and `mdat`. To join
two of them:

1. Put both `trak` boxes in one `moov`, and both `trex` in its `mvex`. Give the sound the track number 2.
2. Write this track number in every `tfhd` of the sound too.
3. Sort all pairs by their start (`tfdt` divided by the scale of the track), and number them again in `mfhd`.
4. Leave out `sidx`. Copy everything else as it is.

A Python script did this on 2027-01-01 in about 50 lines, and then
[Blood in about 150](../raw/blood-youtube-trials-2027-01-01.md), in 12 ms for 42 MB. ffmpeg decoded the result without an error, and both streams had the
same checksums as before. The script and its limits are in [the probes](../raw/media-downloader-probes-2027-01-01.md).
Positions in the file must be relative to the `moof`. The script stops if they are not.

## Harder cases

- **MP4 that is not fragmented** has one table of positions for the whole file. `mp4.blood` writes such a file but does not read one. Which kind Reddit
  sends was not checked.
- **MPEG-TS from HLS into MP4**: take the packets apart, turn start codes into lengths, build the tables. Much more work than
  joining. A `.ts` file can be kept as it is at first.
- **WebM**: another container. It is not needed for quality: YouTube had av1 in mp4 up to 2160p.
- **MP3**: [the packages of smear](sound-to-mp3.md) make it from AAC. Saving the m4a that the site has is still better.
- **GIF**: needs a video decoder. smear has some, and nobody tried them here.

Write to a temporary file and rename it, as [every download](resumable-downloads.md) does.
