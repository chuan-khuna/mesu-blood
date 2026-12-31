# Image downloader

Saves the images behind a list of links. It is a window for Windows, written in
[Blood](https://github.com/anomalyco/blood).

## Use it

1. Start `imgdl.exe`.
2. Paste the links into the box, one on each line. To take them from files, click **Add text files**. To make them
   from one example, click **Generate links**.
3. To convert WebP and AVIF files, choose **To JPEG** or **To PNG**. **Keep** leaves them as they are.
4. Click **Start**, or press Ctrl+Enter.

The images go into `downloads\yyyy-mm-dd-hhmm\` beside the program. To give that folder another name, type it beside
**save to**. Runs with the same folder add to it, and never replace a file.

- Five images download at the same time. The settings button at the top changes that, the delay
  between images, the retries and the JPEG quality.
- **Generate links** takes one link, such as `https://site.com/image-007.jpg`. Drag over the part that changes,
  or double-click it, and choose the numbers and the leading zeros. It makes up to 10,000 links at a time.
- A red line in the box is not a link. The run skips it, and it skips repeated links.
- A file never replaces another one. A second `photo.jpg` becomes `photo-2.jpg`.
- When the connection is lost or a server is busy, the program tries again, normally three times. The first
  wait is 1 second, each one after that is twice as long, and it waits as long as the server asks, up to a minute.
- The **Failed** tab tells why an image was not saved, and can try it again.
- Animations and files that Windows cannot read are not converted. They stay as they came.
- To convert AVIF, Windows needs its AV1 extension, which Windows 11 normally has.
- The program remembers your choices in `settings.toml` beside it.

> **Warning:** Links with https go through the TLS code of Blood. Nobody has audited that code yet, and it knows
> only TLS 1.3. An older server fails, and the **Failed** tab says so.

## Build it

1. Install [mise](https://mise.jdx.dev) and [LLVM](https://llvm.org) (for `clang`).
2. Run `mise install`.
3. Run `mise run build`. It writes `build/imgdl.exe`.

`mise run test` runs the tests.

## The code

| Folder | What is in it |
| --- | --- |
| `src/core/` | Links, file names, requests, conversion, settings, and the run that joins them. No window. |
| `src/app/` | The state of the window, its loop and tasks, its sentences, and what it asks of Windows |
| `src/ui/` | Drawing: the screen, colours and dithered bars, the box for links, scrolling, the icon |
| `src/assets/` | The icon of the program, made by `src/tools/icon.py` from `src/ui/icon.blood` |

Tests are beside the file that they test, in `*_tests.blood`. See also
[the notes](docs/wiki/notes/index.md).
