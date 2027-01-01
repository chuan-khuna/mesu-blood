# YouTube

The hardest site. Most of the difficulty is not video but proving to be a real player.

- **Clients.** The same API answers differently to a web page, a phone or a television. Each client has its own formats and
  demands. Choosing the client is most of the work.
- **JavaScript challenges.** For many clients the address holds values (`n`, `sig`) that code in YouTube's player must
  change. This code changes often. yt-dlp parses it, finds the function by its shape, and runs it in deno, node, bun or quickjs.
- **PO tokens.** A proof from a real browser or device. Neither project makes it itself.
- **SABR.** A streaming protocol of YouTube's own. Formats that have only this are skipped.

## The way without JavaScript

yt-dlp falls back to one client without JavaScript, `visionos`. **On 2027-01-01 it worked**: for one public video it listed
formats up to 2160p60, and two complete files arrived without a token, login or JavaScript. A spike
in Blood listed 32 formats and read the first bytes of 1080p video and its sound. It takes the page for the visitor id, one POST request, JSON, two
downloads in chunks and [a join](containers-and-merging.md).

**Blood's own TLS does not work here.** YouTube asks it to sign in. The same request [through WinHTTP](hirudin.md) works.

It is also fragile. Its sibling `android_vr` worked until 2026-08-17 and has answered 403 to everything since. `visionos` has
no videos that are "made for kids", and nothing that needs a login.

[Hirudin](hirudin.md) uses this way. How to live with it: [reliable downloads from YouTube](youtube-reliability.md).

## Ways when it stops

| Way | Price |
| --- | --- |
| take the next client from yt-dlp | none, if there is one. It is a table of names and versions |
| start deno or node with the public solver | out: the app would start another program |
| QuickJS as C code | breaks the rule that [the project has no C](architecture.md) |
| **a JavaScript interpreter in Blood** | a part of its own, but [limited](youtube-reliability.md): 221 functions run. The choice for a rewrite |
| start `yt-dlp.exe` for YouTube | out: the goal is to replace it |

Keep client names and versions as data in one place. Tell the person "YouTube changed" and not "download failed". Sources:
[yt-dlp](../raw/yt-dlp-source-2027-01-01.md), [probes](../raw/media-downloader-probes-2027-01-01.md), [spike](../raw/blood-spike-2027-01-01.md).
