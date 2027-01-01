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
formats up to 2160p60, and two complete files arrived without a token, login or JavaScript. So YouTube is possible in Blood
today: one POST request, JSON, two downloads in chunks, [a join](containers-and-merging.md).

It is also fragile. Its sibling `android_vr` worked until 2026-08-17 and has answered 403 to everything since. `visionos` has
no videos that are "made for kids", and nothing that needs a login.

## Ways when it stops

| Way | Price |
| --- | --- |
| take the next client from yt-dlp | none, if there is one. It is a table of names and versions |
| start deno or node with the public solver | the app starts another program |
| QuickJS as C code | breaks the rule that [the project has no C](architecture.md) |
| a JavaScript interpreter in Blood | a large project of its own |
| start `yt-dlp.exe` for YouTube | another program, but others repair it |

Keep client names and versions as data in one place. Tell the person "YouTube changed" and not "download failed". Sources:
[yt-dlp](../raw/yt-dlp-source-2027-01-01.md), [probes](../raw/media-downloader-probes-2027-01-01.md).
