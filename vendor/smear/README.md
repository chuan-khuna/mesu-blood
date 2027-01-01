# The sound packages of smear

This folder has a part of [smear](https://github.com/alecharmon/smear), a media toolkit written in Blood. The YouTube tool makes
MP3 files with it: `aac` reads the sound of YouTube, and `mp3` writes the file. It calls functions and starts no other program.

- **Source:** commit `3aad607ae1532790a49473b58063a54bc45ea2bc` of 2026-12-31, after version 0.1.0.
- **Licence:** MIT, see [LICENSE](LICENSE).
- **Changed:** on 2027-01-01, for Mesu.

smear names Linux and macOS as its systems, and Blood 0.0.25. These four packages also build and pass their tests on Windows with
Blood 0.0.27.

## What is here

| Package | For what |
| --- | --- |
| `libs/aac` | AAC-LC to WAV. It can also write AAC, and the tests of the YouTube tool use that. |
| `libs/mp3` | WAV to MP3 |
| `libs/mp4` | `aac` finds the packets in an MP4 file with it |
| `libs/loud` | `aac` reads and writes the heads of WAV files with it |

Left out: all other packages, and in these four the folders `bench`, `fuzz`, `tools`, `cli` and `disk`.

## What is changed

| File | Change |
| --- | --- |
| each `package.blood` | It is a library: no `entry`. The packages get files and threads, and nothing else. Their tests get more. |
| `main.blood` of `aac`, `loud` and `mp3` | `main()` at the end is gone, because only a program may have one. |

## Take a newer version

1. Copy the four packages and `LICENSE` of the new commit over this folder, without the folders that are left out.
2. Make the changes of the table again.
3. Write the new commit and date at the top of this file.
4. Run `blood pkg lock`.
5. Run `mise run test-smear` and `mise run test`.
