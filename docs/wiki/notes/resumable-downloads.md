# Downloads that go on after a break

1. Write to `name.part`. The real name appears only when the file is complete.
2. To go on, send `Range: bytes=N-` and check that `Content-Range` starts at N. If the answer is the whole file, start again.
3. Ask for bytes as they are: `Accept-Encoding: identity`.
4. Compare the length at the end. Too few bytes is an error, and nothing at all is one too.
5. HTTP 416 means that the part is as long as the file, or longer. Decide which.
6. Repeat after lost connections and 5xx. Do not repeat after a clear no, such as 404.

**Mesu has this already**, in `src/x/download.blood`, and it goes one step further: it loads the last 1,024 bytes again and
compares them, because the end of a file can hold zeros after a power failure.

What the two projects add:

- **Chunks.** cobalt reads YouTube and VK in ranges of 8 MB, and yt-dlp reads YouTube in ranges of 10 MiB.
- **Slow is a kind of error.** yt-dlp extracts again when the speed stays below a limit for 3 seconds.
- **403 in the middle** usually means that [the link ended](link-expiry.md).
- **A calm display.** Measure the speed over the last 3 seconds, smooth it, and show the time left only after the first second.

[Fragments](fragment-downloads.md) go on differently. `src/x/` may become the shared code for both tools.
