# From the sound of YouTube to MP3

YouTube has AAC in MP4, and no MP3. **M4A keeps that sound as it is**, and it is the usual choice. MP3 is for players that know nothing
else. It is made from AAC, so it loses a second time and never gains: the sound of YouTube has about 130 kbit/s, and 320 kbit/s only makes the
file larger.

## How

The person asked to try [smear](https://github.com/alecharmon/smear), a media toolkit in Blood. Its packages `aac` and `mp3` are in
[`vendor/smear/`](../../../vendor/smear/README.md), and [Hirudin](hirudin.md) calls them in `sound.blood`:

1. `build` writes the M4A file, as it does without MP3.
2. `aac.decode_track` turns it into a WAV file beside it.
3. `mp3.press` turns that into MP3 on all cores. Then the MP3 takes the place of the M4A, and the WAV goes.

Ten minutes take [about half a second](../raw/smear-checks-2027-01-01.md). The WAV has about 10 MB for each minute, and it is on the disk only in
between. Its packages take open files and no pieces of memory, so this is the way with no change in them.

## Why not the codecs of Windows

Windows has both codecs too, but only as COM objects, which Blood can call only in a roundabout way. In the trial it was also slower, and
each file lost 0.5 to 1.4 s of sound.

## Limits

- Only AAC-LC with one or two channels. The window says so before the download, from `codecs` and `audioChannels` in the answer of YouTube.
- The MP3 has no title or author in it. They are only in the name of the file.
- The number of kbit/s is in the name, as in `A day at sea (192k) [aqz-KE-bpKQ].mp3`. So two sizes of one video are two files.

smear has more packages: FLAC, Opus, H.264, VP9, AV1, GIF and others. Nobody tried them on Windows yet.
