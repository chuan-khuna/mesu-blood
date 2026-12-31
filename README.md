# Utils

Tools in one window for Windows, written in [Blood](https://github.com/anomalyco/blood):

- **Images** saves the images behind a list of links.
- **Firecrawl** reads web pages and saves them as text. It is
  [firecrawl-blood](https://github.com/firecrawl/firecrawl-blood), built into the program. This computer does all the
  work: there is no account, no key and no command line.
- **X likes** saves the photos and videos of the posts that you liked on X. It uses your own X login.

Choose a tool in the list at the left. All of them can work at the same time, and a small square marks a tool that is
working. The settings button shows the settings of the open tool.

## Save images

1. Start `utils.exe`, and click **Images** at the left.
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

## Read web pages

1. Start `utils.exe`, and click **Firecrawl** at the left.
2. Choose what to do:
   - **Scrape** reads the pages that you name.
   - **Crawl** starts at one address and follows the links of the site.
   - **Map** lists the links of a site and saves nothing.
3. Type the web address. For **Scrape**, you can type more than one, with spaces between them.
4. Change the options if you need to.
5. Click **Start**, or press Enter.

The pages go into `pages\yyyy-mm-dd-hhmm\` beside the program. To give that folder another name, type it beside
**save to**. Click a page in the list to read it.

- **Scrape** saves Markdown, HTML, or the HTML as the site sent it. **Crawl** always saves Markdown.
- **Main part** leaves out menus, headers and footers. **Whole page** keeps them.
- A crawl stays below its address. **Whole site** lets it leave that path.
- **only paths** and **but not** take regular expressions, with spaces between them.
- After **Stop**, **Continue** goes on with the same crawl. **Start** begins a new one.
- PDF and Office files become text too.
- The settings change how many pages load at the same time, the delay in a crawl, and the time for each page.
- A site with only TLS 1.2 fails. To read such a site, turn on **Sites with TLS 1.2** in the settings.
- No browser runs the scripts of a page. A page that is empty without its scripts gives little or no text.

Functions that need Firecrawl's Cloud are not in the program: search, sign-in, and reading a page with a browser.

## Save your likes from X

> **Warning:** The program sends your X login through the TLS code of Blood. Nobody has audited that code yet. A fault in
> it could expose your account. A spare account lowers the risk.

X does not support programs like this one. A change at X can stop it, and X can limit or lock an account that makes many
requests. Save only what you may keep, and respect the people who made it.

First, export your login:

> **Warning:** The cookie file holds your X login. A person who has the file can use your account. Do not share it, and
> do not put it in a folder that other people can open.

1. Log in to https://x.com in your browser.
2. Export the cookies of x.com as a `cookies.txt` file in the Netscape format. A browser add-on can do this.
3. Save the file in a private folder.

Then save the likes:

1. Start `utils.exe`, and click **X likes** at the left.
2. Type your X id, such as `ada_l`, or paste the link to your likes.
3. Click **Choose cookie file**, and choose the file with your login.
4. If you want another folder than `likes` beside the program, click **Choose folder**.
5. Choose **ALL** for the first run. Choose **ONLY NEW** later: it stops after 50 known files in a row.
6. Click **Start**, or press Enter.

- The program remembers the id, the cookie file and the folder. The next time, you only click **Start**.
- It sends the cookies only to `x.com`, and writes them only to the cookie file.
- It skips what it already saved, even when you renamed or moved the file.
- After **Stop**, the next run goes on where this one stopped, also in the middle of a video.
- When X limits requests, the program waits and shows for how long.
- **Settings** has the files at the same time, the most new files of one run, the file names, and whether liked
  retweets, quotes and replies count.
- If the window says that you are not logged in, export the cookies again.
- To go on with a folder of `twdl`, the older program for X likes, choose that folder. Its history counts here too.

> **Warning:** Links with https go through the TLS code of Blood. Nobody has audited that code yet, and it knows
> only TLS 1.3. An older server fails, and the **Failed** tab says so.

## Build it

1. Install [mise](https://mise.jdx.dev) and [LLVM](https://llvm.org) (for `clang`).
2. Run `mise install`.
3. Run `mise run build`. It writes `build/utils.exe`.

`mise run test` runs the tests of the app and of the X tool. `mise run test-firecrawl` runs the tests of the Firecrawl copy.

## The code

| Folder | What is in it |
| --- | --- |
| `src/core/` | Links, file names, requests, conversion, settings, and the runs of Images and Firecrawl. No window. |
| `src/app/` | The state of the window, its loop and tasks, its sentences, and what it asks of Windows |
| `src/ui/` | Drawing: the screen, colours and dithered bars, the box for links, scrolling, the icon |
| `src/x/` | The run of the X tool: signing, requests, history and downloads. `src/x/sim/` is a made-up X for its tests. |
| `vendor/firecrawl-blood/` | Firecrawl, with [the list of changes](vendor/firecrawl-blood/README.md) |
| `src/assets/` | The icon of the program, made by `src/tools/icon.py` from `src/ui/icon.blood` |

Tests are beside the file that they test, in `*_tests.blood`. See also
[the notes](docs/wiki/notes/index.md).

## Credits

| Source | What came from it |
| --- | --- |
| [Firecrawl](https://github.com/firecrawl/firecrawl-blood) | The tool with its name. See the licence below. |
| [gallery-dl](https://github.com/mikf/gallery-dl) by Mike Fährmann | What to save from X, and how X's lists behave, was learned from it. It is GPL-2.0-only, and none of its code is here. |
| [XClientTransaction](https://github.com/iSarabjitDhiman/XClientTransaction) by Sarabjit Dhiman | The way to sign requests to X, rewritten in Blood. MIT licence, see [the notice](src/x/NOTICE.md). |

This project has no connection to X Corp.

## Licence of Firecrawl

`vendor/firecrawl-blood/` has the licence [AGPL-3.0](vendor/firecrawl-blood/LICENSE), and `utils.exe` contains it. If
you give the program to other people, the terms of AGPL-3.0 apply to the whole program. You must then offer them its
source code too.
