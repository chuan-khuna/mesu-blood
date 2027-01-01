# cobalt

A web page where a person pastes a link and gets the file. Its server finds the media, and the browser joins it.
Details: [findings](../raw/cobalt-source-2027-01-01.md).

- **One promise**: paste, get the file, go on. There is one input, and good defaults replace questions.
- **Few sites, done well.** 21 services with 3,603 lines. YouTube and Instagram are a third of them.
- **The server keeps nothing.** It passes bytes on. Even the description of a download is encrypted, lasts 90 seconds, and
  only the link holds the key.
- **Each step knows little.** [Links](link-matching.md), services, [the decision](action-decision.md) and the streams
  are separate, so a new site is mostly one new file and its patterns.
- **Most sites are simple.** 13 of the 21 normally give one finished file. Only YouTube, Bilibili, Reddit and sometimes Vimeo and
  Rutube need [a join](containers-and-merging.md).
- **Errors are codes**, such as `content.video.private`. The window turns them into words.
- **The work moved to the person's device**: the browser loads the parts and remuxes them, and the server stays cheap.

For Mesu, the server half disappears. Tunnels, signatures and internal addresses exist because a browser may not read other
sites. A desktop program loads the file itself.

Take over: the path of a request, the small result of a service, the [queue](download-queue.md), the single input.
[Licences](downloader-licences.md) say what may be copied. See also [yt-dlp](yt-dlp.md) and the
answer for Mesu, [a media downloader in Blood](media-downloader-in-blood.md).
