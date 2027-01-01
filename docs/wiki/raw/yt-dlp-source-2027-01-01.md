# yt-dlp: what its source says

Findings from reading the source. What was run is in [the probes](media-downloader-probes-2027-01-01.md).

- Source: https://github.com/yt-dlp/yt-dlp, commit `526601c4a3910b18638c9def33cb677dfa901317` (2026-12-26), after
  release 2026.12.12
- Read on: 2027-01-01
- Licence: Unlicense (public domain). The released `.exe` is GPLv3+ as a whole, and the JavaScript solver contains
  meriyah (ISC) and astring (MIT) (`README.md:141` to `:149`).
- Paths are under `yt_dlp/`.

## Size and upkeep

About 248,000 lines of Python. `YoutubeDL.py` has 4,584, `extractor/common.py` 4,202, `extractor/youtube/_video.py` 4,760.

Counted in `extractor/` with a script (files that contain the pattern):

| What | Files |
| --- | --- |
| all | 972 files, 2,040 extractor classes, 197,064 lines |
| a JSON API (`_download_json`) | 555 |
| HLS | 481 |
| another extractor gets the link (`url_result`) | 334 |
| JSON inside a page (`_search_json`, Next.js, Nuxt) | 197 |
| DASH | 111 |
| marked as broken | 103 |
| login | 85 |
| DRM is detected | 48 |
| browser impersonation | 32 |
| AES | 8 |
| its own JavaScript interpreter | 3 |

The median file has 116 lines. 595 files have at most 150, and 21 have more than 1,000.

Commits linked under "Extractor changes" in `Changelog.md`:

| Year | Releases | Extractor commits | Of these YouTube |
| --- | --- | --- | --- |
| 2023 | 14 | 461 | 45 |
| 2024 | 22 | 530 | 56 |
| 2025 | 26 | 519 | 101 |
| 2026 | 15 | 291 | 77 |

## Extractors

- A class with a regex `_VALID_URL` and a method `_real_extract` that returns an info dict. The contract is the
  docstring of `extractor/common.py`, from about line 105. Extractors never download.
- Info dict: `id`, `title`, `formats`, and optional metadata, subtitles and chapters.
- A format: `url`, `ext`, `format_id`, `width`, `height`, `fps`, `tbr`, `vbr`, `abr`, `vcodec`, `acodec`, `protocol`,
  `fragments`, `http_headers`, `preference`, `quality`, `has_drm`, `filesize`. A codec `'none'` means that the stream is
  absent. A missing codec means unknown.
- `_type`: video, playlist, multi_video, url, url_transparent (the outer metadata wins over the resolved one).
- `_TESTS` are in each class.
- `YoutubeDL.py:1705` `extract_info`: the first class whose regex fits wins. YouTube is first, Generic is last. The
  archive of finished ids is asked before the extraction (`:1743`). `:1938` resolves references and stops loops.
- Helpers in `common.py`: `_search_regex`, `_search_json`, `_og_search_*`, `_json_ld`, parsers for m3u8 (`:2226`) and mpd.
- A playlist with `#EXT-X-TARGETDURATION` is a media playlist. Without it, it is a master playlist (`:2250`).

`extractor/generic.py:762` is the last resort. It reads 512 bytes (`:893`) and then tries: a media Content-Type,
`#EXTM3U` (`:896`), anything that is not HTML as a file (`:904`), XML (RSS, SMIL, XSPF, MPD, ISM, F4M), the embeds of all
extractors (`:977`), JW Player, video.js, HTML5 media, og tags.

## Choice of a format

- `utils/_utils.py:5319` `FormatSorter`. Order: hidden, aud_or_vid, hasvid, ie_pref, lang, quality, res, fps, hdr:12,
  vcodec, channels, acodec, size, br, asr, proto, ext, hasaud, source, id. `res` is the shorter side.
- Video codecs, best first: av1, vp9.2, vp9, h265, h264, vp8. Audio: flac and alac, wav and aiff, opus, vorbis, aac, mp4a, mp3.
- `YoutubeDL.py:2371` is the selector: `/` falls back, `+` merges, `,` takes several, `[...]` filters. The default is
  `bestvideo*+bestaudio/best`, and without ffmpeg `best/bestvideo+bestaudio` (`:2347`).
- `_utils.py:3101` `get_compatible_ext`: mp4 if all codecs fit it (av1, hevc, avc1, mp4a), webm for av1, vp8, vp9, opus and
  vorbis, else mkv.

## Downloads

`downloader/__init__.py:40` `PROTOCOL_MAP` chooses by protocol.

`downloader/http.py`:

- It writes to `.part`, asks with `Accept-Encoding: identity`, and renames at the end (`:343`).
- To go on, it sends `Range` and checks where `Content-Range` starts (`:120`). If this is wrong, it starts again.
- HTTP 416 while all but at most 100 bytes are there counts as finished (`:149` to `:171`).
- Optional chunks have a random size of 95 to 100 %.
- A speed below the limit for 3 seconds counts as throttling, and the extraction runs again (`:315`).
- Fewer bytes than promised is an error (`:340`).

`downloader/fragment.py`:

- Each fragment is a file. They load together and are appended in order (`:147`, `:432`).
- A `.ytdl` file holds the number of the current fragment (`:95`). If it is damaged, the download starts again.
- AES-128-CBC with PKCS7. The IV is the given one or the sequence number. Keys are kept by address (`:342`).
- Missing fragments may be skipped. The size is estimated from the finished ones (`:262`).

`downloader/hls.py`: knows EXT-X-MAP (`:233`), KEY (`:265`), MEDIA-SEQUENCE (`:284`), BYTERANGE (`:286`) and DISCONTINUITY
(`:297`). It refuses DRM (`:32`). It gives live streams to ffmpeg.

Defaults (`options.py`): 10 retries, 10 for each fragment (`:1027`, `:1035`), 3 for file access, 3 for an extraction
(`:1908`), 1 fragment at a time (`:1015`).

`utils/progress.py`: the speed is measured over the last 3 seconds and smoothed by 0.7. The time left is smoothed by 0.9 and
hidden in the first second. A total that is too small grows with the bytes.

`utils/_utils.py:5218` `RetryManager` is the one loop for retries. `:637` `sanitize_filename` uses full-width twins, as
cobalt does.

## ffmpeg

`postprocessor/ffmpeg.py:820` `FFmpegMergerPP` uses `-c copy` and `-map`. AAC from HLS gets `aac_adtstoasc`. It writes to a
temporary file and renames. Other steps repair the aspect ratio, the m4a container of DASH, MPEG-TS inside mp4, timestamps
and a double moov.

## YouTube

- `extractor/youtube/_base.py` has a table of clients. Each has a version, a user agent, `REQUIRE_JS_PLAYER` and rules for
  PO tokens (GVS, player, subtitles).
- `_video.py:144`: the default clients are `tv_samsung` and `visionos`; without JavaScript only `visionos`; with a login
  `tv_downgraded` and `web`.
- `_base.py:313` `visionos`: clientName `VISIONOS`, number 101, `REQUIRE_JS_PLAYER: False`. Videos "made for kids" are not
  available with it (`:312`).
- `_base.py:230`: since 2026-08-17 every format of `android_vr` answers 403. HLS was limited in 2026-07. So a client that
  works can stop working on any day.
- The challenges `n` and `sig` are collected and solved together. A format without a solved `n`, without a needed PO token,
  or only for SABR is skipped. Chunks have 10 MiB.
- The solver `yt.solver.core.js` parses the player with meriyah, looks for shapes in the syntax tree and then runs the code.
  It runs in deno (≥ 2.3, the only one that is on by default), node (≥ 22), bun (≥ 1.2.11) or quickjs (≥ 2023-12-09) (`utils/_jsruntime.py:90` to `:153`).
- PO tokens come only from plugins.

## Looking like a browser, and logins

- `networking/impersonate.py` and `_curlcffi.py` use curl_cffi, which copies the TLS and HTTP/2 fingerprints of browsers. It
  is off unless an extractor or the person asks for it.
- `cookies.py` reads the SQLite file of Firefox, and the one of Chrome: AES-GCM with a key that DPAPI protects, or DPAPI
  alone. It also reads `cookies.txt`. A search found no code for the newer `v20` cookies of Chrome.
