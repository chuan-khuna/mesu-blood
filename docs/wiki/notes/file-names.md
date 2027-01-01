# File names

- **Default: title, then quality.** `Title - Author (1080p, h264).mp4`. People search for titles, not for ids.
- **Replace forbidden characters with their full-width twins**: `?` becomes `？`, `:` becomes `：`. The name stays readable. Both
  projects do it.
- **Remove control characters.** Windows also refuses a dot or a space at the end, and names such as `CON` and `NUL`.
- **Cut long names** by whole characters, and keep the ending and the id.
- **An id at the end keeps names apart.** Two videos can have the same title.
- **The title comes from a stranger.** It must never leave the folder: no `/`, no `\`, no `..`, no drive letter.
- **The bytes decide the ending**, as [everywhere in Mesu](architecture.md), not the address and not the content type.

The `.part` file gets its name from the site, id and format, not from the title. Then a changed title still finds
[its unfinished part](resumable-downloads.md).

This differs from the image tool, which refuses a bad folder name and does not change it. There the person typed the name. Here a
site did, and nobody can correct it.
