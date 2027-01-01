# Hirudin: the design of the media downloader

A rewrite of yt-dlp in Blood, with a window. A proposal for the engine behind a fourth tool, in `src/hirudin/` as the package `mesu.hirudin`. Nothing of it is in the project
yet. A [spike](../raw/blood-spike-2027-01-01.md) compiled the types below and went from a link to the first bytes of a file, for
Twitch and YouTube. [Later trials](../raw/blood-youtube-trials-2027-01-01.md) loaded and joined a whole video.

**The name.** Hirudin is what a leech makes so that blood does not clot. It keeps things flowing, and like Mesu, a scalpel, it comes
from medicine. In the window the tool has a plain name, such as Media, as the others do.

## Files

| File | What it does | From cobalt |
| --- | --- | --- |
| `api.blood` | what the window and a run tell each other | `schema.js` |
| `link.blood` | text to `Link`. Patterns are data | `url.js`, `service-config.js`, `service-patterns.js` |
| `sites/<site>.blood` | `Link` to `Post`. One file for each site | `services/*.js` |
| `plan.blood` | `Post` and `Wish` to `Plan`. Asks nobody | `match-action.js` |
| `download.blood` | `.part`, `Range`, a new address after a 403 | `stream/internal.js` |
| `join.blood` | two fragmented MP4 files to one. The trials have a working version | `stream/ffmpeg.js` |
| `hls.blood` | playlists and their pieces | `stream/internal-hls.js` |
| `names.blood` | safe names for files | `create-filename.js` |
| `run.blood` | the queue: commands in, events out | `task-manager/` of the web page |
| `windows_web.blood` | `http.Client` through WinHTTP | none |
| `js/` | parser, interpreter and solver for YouTube. A package of its own | `isolated-vm` |
| `sim/` | made-up sites for the tests | none |

Left out: tunnels, encrypted stream descriptions, sessions, keys, limits for each visitor. Only a server needs them.

## The types that hold it together

```blood
pub struct Link { pub site: Site, pub id: str }

pub enum Track { Absent, Unknown, Codec { name: str } }

pub struct Format {
    pub id: str, pub address: str, pub carrier: Carrier, pub extension: str
    pub video: Track, pub audio: Track, pub quality: u64, pub bitrate: u64, pub bytes: Option<u64>
}

pub struct Post { pub title: str, pub author: str, pub formats: Vec<Format> }

pub enum Plan {
    Save { format: Format }
    Join { video: Format, audio: Format }
    Collect { format: Format }
}

pub fn Link.parse(text: str) -> Link fails { BadLink }
pub fn extract(link: Link) -> Post needs { http.Client } fails { Trouble }
pub fn plan(post: Post, wish: Wish) -> Plan fails { Trouble }
```

`plan` has no `needs`, so the compiler proves that the decision reaches no network. cobalt returns a loose object from a service,
and each of its sites needs a case in two large `switch` blocks. Here a new site is one file, its patterns and one line in
`extract`. A `Post` with several files, such as a gallery, needs one more level, which the spike does not have.

## One door to the network

YouTube [refuses Blood's own TLS](browser-impersonation.md), and Streamable has only TLS 1.2. Windows can do both. `http.Client` is a
service, so a layer over WinHTTP can take the place of Blood's client, and neither the extractors nor the downloads notice. The
tests put a made-up site in the same place, as `src/x/sim/` does. The spike called WinHTTP directly. The layer is still to be
written: streamed bodies, a stop in the middle, timeouts.

The other tools stay on Blood's `http`.

## Order

The path is cobalt's, and the depth is yt-dlp's: every format is listed, and sites come over one by one.

1. **Core**: `link`, `plan`, `windows_web`, `download`, `join`, with YouTube through `visionos` and clips of Twitch. Then the window.
2. **JavaScript**: the interpreter and the solver, for [the second way to YouTube](youtube-reliability.md).
3. **Shared tools for extractors**, from `extractor/common.py`: JSON in pages, og tags, JSON-LD, HLS, DASH, and the sorter of
   formats. Then playlists, subtitles, and the generic extractor for unknown links.
4. **Sites in groups**, those with a JSON API first (555 of 972 files). Every extractor of yt-dlp has test links, and they become the
   tests here.

Left out until somebody needs them: logins, live streams, other codecs, and the 103 files that yt-dlp itself marks as broken.

See [the overview](media-downloader-in-blood.md) for what is hard and for the open decisions.
