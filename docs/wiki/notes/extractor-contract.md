# An extractor describes, it does not download

The most important idea in both projects. Everything that knows a site is behind one small result.

- **In**: the id of a [matched link](link-matching.md). **Out**: title, author and a list of formats, or an error.
- **A format** has an address, a protocol, a container, codecs, size, bitrate and the headers that the request needs.
- **Unknown and absent are different.** In yt-dlp a codec `none` means that there is no such stream, and a missing codec means
  that nobody knows. In Blood this is an enum: `Absent`, `Unknown`, `Known { name }`.
- **A link can lead to another extractor.** The result is then a reference, and the core resolves it. Guard against loops.
- **A post can hold many files.** The result is then a list, and the person picks.
- **Errors say what the person can do**: private, needs age, wrong country, live, deleted, wait, site changed. "Site changed" is
  for answers that the code does not understand, and it must not look like "deleted".

cobalt returns only what it will use. yt-dlp returns all formats and [chooses later](format-choice.md). The second is better for
a window, because the person can see the choices.

Since extractors only read, saved answers of the site are enough to test them. The rest of the program is then tested once,
without any site. See [finding the data](page-data.md) and [the decision](action-decision.md).
