# Hirudin: the engine of the YouTube tool

The beginning of a rewrite of yt-dlp in Blood, in `src/hirudin/` as the package `mesu.hirudin`. It saves public videos from YouTube
and starts no other program: no `yt-dlp.exe`, no deno, no ffmpeg. The window calls it **YouTube**. The person asked for YouTube first
and for no Twitch.

**The name.** Hirudin is what a leech makes so that blood does not clot. It keeps things flowing, and like Mesu, a scalpel, it comes
from medicine.

## Files

| File | What it does |
| --- | --- |
| `api.blood` | what the window and the engine tell each other: `Info`, `Wish`, `Job`, `Event`, `Ending`, `Trouble` |
| `link.blood` | any form of a link becomes a `Link`. Only an id gets into a request |
| `youtube.blood` | a `Link` becomes a `Post` with its formats |
| `plan.blood` | a `Post` becomes an `Info` to choose from, and with a `Wish` it becomes one or two files. Asks nobody |
| `web.blood` | one request with a short answer, tried again when the connection is lost |
| `download.blood` | visitors that work, `.part` files, pieces, a new address after a 403 |
| `mp4.blood` | the files of YouTube become [one ordinary MP4](containers-and-merging.md) |
| `sound.blood` | [an M4A file becomes an MP3](sound-to-mp3.md) |
| `names.blood` | [safe names](file-names.md) |
| `run.blood` | `look`: what a video has. `run`: all of it for one video |
| `windows_web.blood` | `http.Client` through WinHTTP |
| `sim/` | a made-up YouTube, and a builder of small fragmented films |

A run saves **one video**. The window keeps the list (`app/videos.blood`), so the engine needs no commands but a stop.

## The way of a video

1. `look` asks YouTube for the title, the length, the sizes and the sound, and loads nothing. The person chooses, and the `Wish` names one size
   exactly. For several links at once nobody looks, and the wish has a limit.
2. `find` asks YouTube as a new visitor, chooses the files, and reads the last 1,000 bytes of each. When that fails, the next visitor
   tries, up to four.
3. `load` takes each file in pieces of 10 MiB. Every whole piece is safely on the disk before the next begins, so a later run keeps the
   whole pieces and loads only the rest.
4. `build` writes the MP4 under another name, and then renames it. The `.part` files go last.
5. For MP3, `turn_into_mp3` puts the MP3 in the place of the M4A before it gets its name.

The name of a `.part` file has the id, the format and the size. So it can only ever continue the same file.

## Which picture

The person chooses. This is the one that the window offers first, and the one for a wish with a limit: up to 1080p it is H.264 when there is
any, also when AV1 would be larger. Above that YouTube has only AV1, and a wish for more takes it. The window says when a size is AV1. The reason: [AV1 did not play in two engines of Windows](../raw/hirudin-checks-2027-01-01.md), even with its extension.

## One door to the network

YouTube [refuses Blood's own TLS](browser-impersonation.md). `http.Client` is a service, so the layer `WindowsWeb` takes the place of
Blood's client, and nothing else notices. The tests put the made-up YouTube in the same place. The layer turns the cookies of WinHTTP off,
because one cookie would make every new visitor the same one. The other tools stay on Blood's `http`.

## When YouTube changes

The window says "YouTube probably changed" and names what is missing. Before it says so, the engine tries a known free film, Big Buck Bunny. If
that works, only the one video has a problem, and the window says that.

Most often YouTube has closed the client. Look into `yt_dlp/extractor/youtube/_base.py` of a new yt-dlp for a client that needs no
JavaScript player and no PO token. Put it into `settings.toml` and start Mesu again. What the table leaves out stays as it is built in:

```toml
[youtube.client]
name = "VISIONOS"
number = "101"            # INNERTUBE_CONTEXT_CLIENT_NAME
version = "1.02"
user_agent = "Mozilla/5.0 ..."

[youtube.client.device]   # replaces all of the built-in ones
osName = "visionOS"
```

When it works, change `Client.usual` in `api.blood` too.

## Order

The path is cobalt's, and the depth is yt-dlp's.

1. **Done on 2027-01-01**: YouTube through `visionos`, the tool in the window, and MP3.
2. **JavaScript**: the interpreter and the solver, for [the second way to YouTube](youtube-reliability.md). Until then, nothing helps when
   the last client without JavaScript closes.
3. **Shared tools for extractors**, from `extractor/common.py`: JSON in pages, og tags, JSON-LD, HLS, DASH, and the sorter of
   formats. Then playlists, subtitles, and the generic extractor for unknown links.
4. **Other sites in groups**, those with a JSON API first (555 of 972 files). Every extractor of yt-dlp has test links, and they become
   the tests here. `Link` then also names its site, and `youtube.blood` is one of several.

Left out until somebody needs them: logins, live streams, other codecs, and the 103 files that yt-dlp itself marks as broken.

## Not checked

[The checks](../raw/hirudin-checks-2027-01-01.md) are from one day and one network. Nobody tried a video longer than about 70 minutes, one
with several languages, one in HDR, or a proxy. The media apps of Windows themselves were not opened.

See [the overview](media-downloader-in-blood.md) for what is hard.
