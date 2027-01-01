# Blood 0.0.27: what it has for a media downloader

Checked on 2027-01-01 with `blood guide`, `blood map --sig`, `blood show --docs`, `blood pkg search` and the sources in the
package cache. Nothing was compiled.

## It has

| Need | Where |
| --- | --- |
| HTTP/1.1 and HTTP/2 client, streamed bodies, redirects, cookies | `http` |
| TLS 1.3, unaudited | `tls`, `tls.io` |
| TLS 1.2 client | `vendor/firecrawl-blood/pkg/tls12` (six AEAD suites), in this project |
| Regex with named groups | `regex`. Lookahead and lookbehind only in its PCRE engine, `compile_pcre` |
| JSON; gzip, deflate, zstd; brotli | `std.json`, `std.compress`, `brotli` |
| XML in chunks (for DASH), HTML | `xml`, `html` |
| SHA-1, SHA-2, HMAC, AES-GCM | `std.crypto` |
| SQLite (browser cookies, archive) | `bsqlite` |
| Start a program with pipes, a time limit and a stop | `std.sys.spawn_io`, `std.sys.Command.timeout_ns`, `IoChild.abort`. On Windows only `.exe` and `.com` |
| Tasks, limits, channels, cancelling | `std.tasks`: `scope(max_concurrency = N)`, `par_map`, `CancelToken`, `std.sync.Channel` |
| Functions of Windows | `extern service`, as in `src/core/windows.blood` |
| C code | `Ffi` with `c_sources` or `archives` |
| Lua 5.1 | `lua` |

## It does not have

- **A JavaScript engine.** `blood pkg search` for javascript and ecmascript finds nothing.
- **A reader or writer for MP4, WebM or MKV.** Nothing for mp4, mpeg.
- **Codecs for H.264, AAC, Opus or MP3.** Only `flac` and `ffv1`.
- **HLS or DASH.** Nothing for hls or dash.
- **AES-CBC.** The public functions of `std.crypto` have only AES-GCM. `bcrypt.dll` of Windows has it.
- **The TLS fingerprint of a browser.** `tls.ClientConfig` sets ALPN, signature schemes and groups (`types.blood:957`). The
  cipher suites and the rest of the first message are fixed (`handshake.blood:431`).

## Already in Mesu

- `src/x/download.blood`: `.part` file, `Range`, a check of `Content-Range`, a comparison of the last 1,024 bytes, retries,
  and a check of the length. Its `Front` service tells it to go on, pause or stop.
- `src/x/` shows how an engine package stays apart from the window, with a simulated site for its tests in `src/x/sim/`.
- About 13,037 lines of Blood in the app.
