# Mesu

> **Mesu** (メス) is a surgeon's knife. Many people in East Asia know the word and take it for English, but it is Dutch: *mes*
> is an ordinary, everyday knife. In the 17th and 18th centuries, Japan learned Western medicine through its few contacts with
> the Dutch, and the word came along. In Japanese it became メス, and only the knife of a surgeon. From there it spread to
> Korea and China, and people still say it in operating rooms today.

Mesu puts your tools in your hand like a nurse in an operating room: call for one, and it is there. It is one window for
Windows with four tools, and it is written in [Blood](https://github.com/anomalyco/blood), hence the knife:

- **Images** saves the images behind a list of links.
- **Firecrawl** reads web pages and saves them as text. It is
  [firecrawl-blood](https://github.com/firecrawl/firecrawl-blood), built into the program. This computer does all the
  work: there is no account, no key and no command line.
- **X likes** saves the photos and videos of the posts that you liked on X. It uses your own X login.
- **YouTube** saves videos, or only their sound as M4A or MP3. It is the beginning of a rewrite of
  [yt-dlp](https://github.com/yt-dlp/yt-dlp) in Blood, and it starts no other program.

All of them can work at the same time. [DOCUMENTS.md](DOCUMENTS.md) tells how to use each tool.

## Build

You need Windows 10 or 11, and an internet connection for the first build.

1. Install the build tools. Skip each one that you have.

   ```powershell
   winget install jdx.mise
   winget install LLVM.LLVM
   winget install Microsoft.VisualStudio.2022.BuildTools --override "--wait --passive --add Microsoft.VisualStudio.Workload.VCTools --includeRecommended"
   ```

2. Open a new terminal in the folder of this project.
3. Tell mise that you trust the project, and install Blood.

   ```powershell
   mise trust
   mise install
   ```

4. If `mesu.exe` is open, close it. Windows does not replace a program that is open.
5. Build the program.

   ```powershell
   mise run build
   ```

The folder `build` now holds `mesu.exe`.

## Run

Double-click `mesu.exe` in the folder `build`, or start it from the terminal:

```powershell
.\build\mesu.exe
```

The program needs no installation. It keeps its settings and everything that it saves in its own folder.

> **Warning:** If you delete the folder `build`, you also delete the settings and the saved files in it.

To keep the program in another place:

1. Make a folder, such as `D:\mesu`. Do not use `C:\Program Files`, because programs cannot save files there.
2. Copy `mesu.exe` from `build` into that folder.
3. Start it there.

On another computer, Windows may say that `VCRUNTIME140.dll` is missing. Then install Microsoft's library on that computer:

```powershell
winget install Microsoft.VCRedist.2015+.x64
```

## Before you use it

> **Warning:** Links with https go through the TLS code of Blood. Nobody has audited that code yet. **X likes** also sends
> your X login through it, so a fault could expose your account. A spare account lowers the risk. **YouTube** uses the TLS
> of Windows, and no login.

X does not support programs like this one. A change at X can stop it, and X can limit or lock an account that makes many
requests. The terms of YouTube do not allow downloads in general, and a change there can stop the program too. Save only
what you may keep, and respect the people who made it.

## Test

```powershell
mise run test             # the app, the X tool and the YouTube tool
mise run test-firecrawl   # the copy of Firecrawl
mise run test-smear       # the copy of smear
```

## The code

| Folder | What is in it |
| --- | --- |
| `src/core/` | Links, file names, requests, conversion, settings, and the runs of Images and Firecrawl. No window. |
| `src/app/` | The state of the window, its loop and tasks, its sentences, and what it asks of Windows |
| `src/ui/` | Drawing: the screen, colours and dithered bars, the box for links, scrolling, the icon |
| `src/x/` | The run of the X tool: signing, requests, history and downloads. `src/x/sim/` is a made-up X for its tests. |
| `src/hirudin/` | The run of the YouTube tool: its answers, the download, and the MP4 or MP3 file. `src/hirudin/sim/` is a made-up YouTube for its tests. |
| `vendor/firecrawl-blood/` | Firecrawl, with [the list of changes](vendor/firecrawl-blood/README.md) |
| `vendor/smear/` | The sound packages of smear, with [the list of changes](vendor/smear/README.md) |
| `src/assets/` | The icon of the program, made by `src/tools/icon.py` from `src/ui/icon.blood` |

Tests are beside the file that they test, in `*_tests.blood`. See also
[the notes](docs/wiki/notes/index.md).

## Credits

| Source | What came from it |
| --- | --- |
| [Firecrawl](https://github.com/firecrawl/firecrawl-blood) | The tool with its name. See the licence below. |
| [gallery-dl](https://github.com/mikf/gallery-dl) by Mike Fährmann | What to save from X, and how X's lists behave, was learned from it. It is GPL-2.0-only, and none of its code is here. |
| [XClientTransaction](https://github.com/iSarabjitDhiman/XClientTransaction) by Sarabjit Dhiman | The way to sign requests to X, rewritten in Blood. MIT licence, see [the notice](src/x/NOTICE.md). |
| [smear](https://github.com/alecharmon/smear) by its contributors | The code that reads AAC and writes MP3. MIT licence, see [the licence](vendor/smear/LICENSE). |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | How to ask YouTube, and what its answers mean, was learned from it. It is in the public domain (Unlicense). |

This project has no connection to X Corp., Google or YouTube.

## Licence of Firecrawl

`vendor/firecrawl-blood/` has the licence [AGPL-3.0](vendor/firecrawl-blood/LICENSE), and `mesu.exe` contains it. If
you give the program to other people, the terms of AGPL-3.0 apply to the whole program. You must then offer them its
source code too.
