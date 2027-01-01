# Checks of smear, and of MP3 on Windows

Run on 2027-01-01 on one Windows 11 PC with Blood 0.0.27. Times are single runs. smear: https://github.com/alecharmon/smear, commit
`3aad607ae1532790a49473b58063a54bc45ea2bc` of 2026-12-31, MIT licence.

## What smear is

A media toolkit in Blood that takes the arguments of ffmpeg and hands over to an installed ffmpeg what it cannot do. Its README names Linux
and macOS, and Blood 0.0.25. Each codec is a package in `libs/`. `aac` reads and writes AAC-LC with one or two channels. `mp3` reads and
writes MP3 at 32, 44.1 and 48 kHz with one or two channels. Neither calls anything outside Blood.

**On Windows**: `aac.main` and `mp3.main` built with Blood 0.0.27 without a change. The tests of `aac` (21), `loud` (18), `mp3` (15) and
`mp4` (49) pass.

## Speed and length

Sound of YouTube, AAC-LC, 44.1 kHz, stereo, 128 kbit/s. To WAV with `bbaac`, then to MP3 at 192 kbit/s with `bbmp3`.

| Sound | To WAV | To MP3 | Samples in the WAV | Samples from ffmpeg |
| --- | --- | --- | --- | --- |
| 596.5 s | 100 ms | 373 ms | 26,306,560 | 26,306,560 |
| 634.6 s | 121 ms | 375 ms | 27,986,944 | 27,986,944 |
| a tone of 600 s, made by ffmpeg | 87 ms | 311 ms | 26,460,000 | 26,460,160 |

The WAV file of ten minutes has 105 MB. ffmpeg read each MP3 without an error.

## Quality

Against the sound that ffmpeg reads from the M4A, over one minute of the second video. A higher number is nearer. It counts samples and
does not say how it sounds to a person.

| File | Signal to noise |
| --- | --- |
| WAV of `bbaac` | 42.3 dB |
| MP3 of `bbmp3`, 192 kbit/s | 26.2 dB |
| MP3 of LAME through ffmpeg, 192 kbit/s | 28.1 dB |

All three have the same length and no shift.

## The other way: the codecs of Windows

Windows 11 Pro has an AAC decoder and an MP3 encoder in Media Foundation (`MFTEnumEx` found one of each). `MediaTranscoder` turned the tone
of 600 s into MP3 in 2.1 to 2.9 s. The files were too short: 598.6 s at 128, 599.1 s at 192 and 599.5 s at 320 kbit/s. The reason was not looked
for. From Blood, `DispCallFunc` could call two simple methods of a COM object. A whole conversion was not tried.

## In the window

The real Mesu with the real YouTube, and `aqz-KE-bpKQ`: title and sizes were there about 1 s after the link. 360p was saved as 30,064,163
bytes, and MP3 192 as 15,232,731 bytes with 634.67 s. ffmpeg read both without an error. The newer engine of Windows (`Windows.Media.Playback`)
plays the MP3. `YE7VzlLtp-4` offers 720p first, and its 1080p shows the note about AV1.

## Not checked

Sound of many hours, sound with 48 kHz or one channel from the real YouTube, and how the files sound to a person.
