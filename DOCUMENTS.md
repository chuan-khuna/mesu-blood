# Use Mesu

How to use each tool of the program. To build and start it, read [the README](README.md#build).

- [The window](#the-window)
- [Save images](#save-images)
- [Read web pages](#read-web-pages)
- [Save your likes from X](#save-your-likes-from-x)
- [Save videos from YouTube](#save-videos-from-youtube)
- [The saved files](#the-saved-files)
- [Settings](#settings)
- [Keys](#keys)
- [If something goes wrong](#if-something-goes-wrong)

## The window

The list at the left has the tools: **Images**, **Firecrawl**, **X likes** and **YouTube**. Click one to open it.

- All tools can work at the same time. A small square marks a tool that is working.
- The settings button at the top shows the settings of the open tool.
- If you close the window during a run, the program stops the run first. Then the window closes.

The program keeps everything in its own folder:

```
mesu.exe
settings.toml      your choices
downloads\         images, one folder for each run
pages\             web pages, one folder for each run
likes\             photos and videos from X, until you choose another folder
videos\            videos from YouTube, until you choose another folder
```

## Save images

This tool saves the images behind a list of links.

1. Click **Images**.
2. Paste the links into the box, one on each line.
3. Choose what happens to WebP and AVIF files:
   - **KEEP** leaves them as they are.
   - **TO JPEG** makes smaller files. Transparent parts become white.
   - **TO PNG** loses nothing, but the files are larger.
4. If you want a name for the folder, type it beside **save to**. Without a name, it gets the date and time.
5. Click **Start**.

The images go into `downloads\yyyy-mm-dd-hhmm\`, or into `downloads\` and your name.

### Get links from text files

1. Click **Add text files**.
2. Choose one or more files. Their text goes into the box.

### Make links from one example

Use this when the links differ only in a number, such as `https://site.com/image-007.jpg`.

1. Click **Generate links**.
2. Paste one link.
3. Drag over the part that changes, or double-click it.
4. Type the first and the last number.
5. Choose the leading zeros. `001` gives `007`.
6. Look at the examples below, then click **Add links**. The button also shows how many links it adds.

One range can have at most 10,000 links.

### Good to know

- A red line in the box is not a link. The run skips it, and it skips repeated links.
- A file never replaces another one. A second `photo.jpg` becomes `photo-2.jpg`.
- A run with the name of an old folder adds its images to that folder.
- When a connection is lost or a server is busy, the program tries again. The bar shows the retry.
- **FAILED** tells why an image was not saved. Click **Retry failed images** there to try again.
- After **Stop**, images that are not complete are gone. **Start** downloads the whole list again.
- Animations are not converted. They stay as they came.

## Read web pages

This tool reads web pages and saves them as text. It is Firecrawl, and it works without an account.

1. Click **Firecrawl**.
2. Choose what to do:
   - **SCRAPE** reads the pages that you name.
   - **CRAWL** starts at one address and follows the links of the site.
   - **MAP** lists the links of a site and saves nothing.
3. Type the web address. For **SCRAPE**, you can type more than one, with spaces between them.
4. Change the options if you need to. **Hide options** and **Options** hide and show them.
5. Click **Start**.

The pages go into `pages\yyyy-mm-dd-hhmm\`, or into `pages\` and the name beside **save to**.

### Options

| Option | For | What it does |
| --- | --- | --- |
| save as | SCRAPE | **MARKDOWN** is plain text with headings and links. **HTML** has no scripts and styles. **RAW HTML** is the page as the site sent it. A crawl always saves Markdown. |
| at most | CRAWL, MAP | The run ends after this many pages or links |
| depth | CRAWL | How many links away from the address a page may be. Leave it empty for any depth. |
| where | CRAWL | **BELOW THE ADDRESS** stays under the path of the address. **WHOLE SITE** lets it leave that path. |
| only paths, but not | CRAWL | Regular expressions for the paths, with spaces between them, such as `^/docs/` or `[.]pdf$` |
| links that contain | MAP | Lists only links with this text |
| content | SCRAPE, CRAWL | **MAIN PART** leaves out menus, headers and footers. **WHOLE PAGE** keeps them. |

### After a run

- Click a page in the list to read it. **Copy text** copies the page, and **Copy links** copies all links.
- **Open folder** shows the saved files.
- After a map, click **Scrape this** beside a link to use it as the next address.
- After you stop a crawl, click **Continue** to go on with it. **Start** begins a new one.

### Good to know

- PDF and Office files become text too.
- No browser runs the scripts of a page. A page that is empty without its scripts gives little or no text.
- Search, sign-in and reading a page with a browser need Firecrawl's Cloud, so they are not in the program.

## Save your likes from X

This tool saves the photos and videos of the posts that you liked on X.

> **Warning:** The program sends your X login through the TLS code of Blood. Nobody has audited that code yet. A fault in
> it could expose your account. A spare account lowers the risk.

> **Warning:** X does not support programs like this one. It can limit or lock an account that makes many requests.

### Export your login

> **Warning:** The cookie file holds your X login. A person who has the file can use your account. Do not share it, and
> do not put it in a folder that other people can open.

1. Log in to https://x.com in your browser.
2. Export the cookies of x.com as a `cookies.txt` file in the Netscape format. A browser add-on can do this.
3. Save the file in a private folder.

The program sends the cookies only to `x.com`, and writes them only to that file.

### Download the likes

1. Click **X likes**.
2. Type your X id, such as `ada_l`. You can also paste the link to your likes.
3. Click **Choose cookie file**, and choose the file with your login.
4. If you want another folder for the files, click **Choose folder**.
5. Choose the kind of run:
   - **ALL** checks every like. Use it the first time.
   - **ONLY NEW** stops after 50 known files in a row. Use it later.
6. Click **Start**.

The program remembers the id, the cookie file and the folder. The next time, you only click **Start**.

### During and after a run

- **Pause** and **Continue** hold the run and go on with it.
- After **Stop**, the next run goes on where this one stopped, also in the middle of a video.
- When X limits requests, the window shows a countdown. The run goes on by itself.
- If files failed, open **FAILED** to read why, and click **Retry failed files**.

### Good to know

- The program skips what it already saved, even when you renamed or moved the file.
- The day of the post is under each file name.
- The files whose names begin with `.twdl` hold the history of the folder. Without them, a run cannot know what you moved.
- To go on with a folder of `twdl`, the older program for X likes, choose that folder. Its history counts here too.

## Save videos from YouTube

This tool saves public videos, with or without their sound, or only the sound.

> **Note:** The terms of YouTube do not allow downloads in general. Save only what you may keep.

1. Click **YouTube**.
2. Paste the link to a video. The program asks YouTube at once, and shows the title, the length and the choices.
3. Choose what to keep:
   - **VIDEO** saves an MP4 file with picture and sound.
   - **ONLY SOUND** saves a file with the sound.
   - **WITHOUT SOUND** saves an MP4 file that is silent.
4. Choose the size of the picture, or the format of the sound. The line **file** shows what you get, and about how large it is.
5. If you want another folder for the files, click **Choose folder**.
6. Click **Download**.

You can paste the next link at once. The videos load one after the other.

### Choose the sound

- **M4A** is the sound as YouTube has it. Nothing is lost, and almost every phone and program plays it.
- **MP3 128**, **MP3 192** and **MP3 320** are for a player that knows only MP3. The number is the size in kbit/s. The program makes the
  file on this computer. Each MP3 loses a little, and a larger number loses less. It cannot be better than M4A.

### Save several videos with one choice

1. Paste the links with a space between them. The program does not ask about each of them, so it shows no titles.
2. Choose what to keep. The size is the largest that you want. A video without that size gives the next smaller one.
3. Click **Download**.

### During and after a run

- After **Stop**, click **Continue** to go on. The program keeps what arrived.
- If you close the window, the list is gone, but not what arrived. Paste the same link the next time, and make the same choices.
  Then it goes on.
- **Clear list** removes the videos that wait.
- If a video failed, open **FAILED** to read why, and click **Retry failed videos**.
- When the connection or YouTube itself has a problem, the whole list stops. Click **Continue** to try again.

### Good to know

- The program remembers what you keep, the format of the sound and the folder. It offers the size from the [settings](#youtube) first.
- Up to 1080p most files are in H.264, which plays everywhere. Above that YouTube has only AV1, which not every player can show. The
  line **file** tells when a size is AV1.
- For some videos H.264 ends at 720p. Then the program offers 720p first, and you can choose 1080p in AV1.
- For a few seconds, an MP3 needs about 10 MB of the disk for each minute of sound.
- If YouTube did not answer, click **Find** to ask again.
- When the folder already has the video, the program does not load it again.
- A file whose name ends with `.part` belongs to a video that is not complete. If you no longer want that video, delete it.
- The tool does not save playlists, live videos, videos for members or videos with an age limit.

## The saved files

**Images**, **X likes** and **YouTube** show their files in the same way.

- Click a picture or a video to open the file. Click the folder beside its name to show the file in its folder.
- One page shows 100 files, the newest first. **Older** and **Newer** change the page.
- While you look through the list, new files do not move it. A button such as **12 new** then shows them.

## Settings

1. Open the tool.
2. Click the settings button at the top.
3. Change a setting. The program saves it at once, and it counts from the next run.
4. Press Esc to close the settings.

The program keeps the settings in `settings.toml`. You can also change that file with a text editor while the program is
closed. The file accepts more values than the window offers.

### Images

| Setting | What it does | Default | In the file |
| --- | --- | --- | --- |
| Images at the same time | From 1 to 10 | 5 | `images_at_once` |
| Delay between images | From 0 to 5 seconds | 0 | `seconds_between_images` |
| Retries for each image | From 0 to 10 | 3 | `retries` |
| Wait before a retry | From 0.5 to 10 seconds. Each next wait is twice as long. | 1 | `seconds_before_retry` |
| JPEG quality | From 1 to 100. More is a better picture and a larger file. | 92 | `jpeg_quality` |

### Firecrawl

These are in the table `[firecrawl]` of the file.

| Setting | What it does | Default | In the file |
| --- | --- | --- | --- |
| Pages at the same time | From 1 to 64 | 8 | `pages_at_once` |
| Delay between pages | From 0 to 5 seconds, in a crawl | 0 | `seconds_between_pages` |
| Seconds for each page | From 1 to 600. After that, the page fails. | 30 | `seconds_for_a_page` |
| Sites with TLS 1.2 | Also reads sites with this older kind of safe connection | Off | `tls_1_2` |

### X likes

These are in the table `[x_likes]` of the file.

| Setting | What it does | Default | In the file |
| --- | --- | --- | --- |
| Files at the same time | From 1 to 16 | 5 | `max_downloads` |
| New files in one run | The run ends after this many new files | No limit | `item_limit` |
| Name files by | The media id, or the tweet id with a number | Media id | `naming`: `"media-id"` or `"tweet-id"` |
| Save from liked retweets | Also saves their photos and videos | Off | `retweets` |
| Save from liked quotes | Also saves their photos and videos | Off | `quotes` |
| Save from liked replies | Also saves their photos and videos | Off | `replies` |

### YouTube

These are in the table `[youtube]` of the file.

| Setting | What it does | Default | In the file |
| --- | --- | --- | --- |
| Usual picture | The size that the program offers first, and the largest one for several links. The file takes any number from 144 to 4320. | 1080p | `quality` |

The program also keeps your last choices here: `output_dir`, `keep` (`everything`, `sound` or `picture`) and `sound` (`m4a`, `mp3-128`,
`mp3-192` or `mp3-320`).

The table `[youtube.client]` repairs the tool when YouTube closes the program that Mesu pretends to be.
[The note about the tool](docs/wiki/notes/hirudin.md#when-youtube-changes) tells how.

## Keys

| Key | What it does |
| --- | --- |
| Ctrl+Enter | Starts the run of **Images**, from the box with the links |
| Enter | Starts the run of **Firecrawl** or **X likes**, from the address or the id. In **YouTube** it is the same as **Download**. |
| Tab | Goes to the next control |
| Arrow keys, Home, End | Go through the saved files or pages |
| Page Up, Page Down | Scroll the list |
| Ctrl+Z, Ctrl+Y | Undo and redo in the box with the links |
| Esc | Closes the settings or **Generate links** |

## If something goes wrong

| What you see | What to do |
| --- | --- |
| A safe connection is not possible | The server is too old for TLS 1.3. **Images** cannot load from it. For **Firecrawl**, turn on **Sites with TLS 1.2**. |
| AVIF files are not converted | Install the AV1 extension from the Microsoft Store. Windows 11 normally has it. |
| Windows does not accept this folder name | Leave out `\ / : * ? " < > \|`, and a full stop at the start or the end |
| A page has little or no text | The page needs its scripts. This program cannot read it. |
| Not logged in to X | [Export your login](#export-your-login) again, and choose the new file |
| X has locked this account | Open x.com in your browser, and unlock the account |
| Waiting for X | Wait. The run goes on by itself. |
| Another run is using this folder | Stop the other program, or choose another folder |
| The run could not go on | X probably changed its site. [The note about the tool](docs/wiki/notes/x-likes.md#when-x-changes) tells how to update the program. |
| YouTube takes this computer for a robot | Wait an hour, then click **Continue**. Or use another network. |
| YouTube does not give this video to visitors | Read its sentence. The video can be private, removed, for members, or behind an age limit. |
| YouTube probably changed | [The note about the tool](docs/wiki/notes/hirudin.md#when-youtube-changes) tells how to repair the program. |
| Mesu cannot save this video, although others work | Nothing helps now. The message names what is missing. |
| A saved video does not play | If it has more than 1080p, your player does not know AV1. Use another player, or choose a size without the note about AV1 and save it again. |
| Mesu cannot make an MP3 file from the sound of this video | Choose **M4A** |
| The settings file has a mistake | Correct the line that the message names, and start the program again. Or delete `settings.toml` to go back to the defaults. |
