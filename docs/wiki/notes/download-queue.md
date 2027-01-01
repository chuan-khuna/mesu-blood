# The window of a downloader

Ideas from [cobalt](cobalt.md), whose page has one input and little else.

- **One input.** Paste a link and it starts. In Mesu, several lines at once come for free, because the box of the image tool
  takes them.
- **Three choices stay visible**: video, only sound, video without sound. The rest is in the settings and has good defaults.
- **The state is shown where the person looks**: the input itself says checking, found or error.

An item in the queue has exactly one state, and each holds only what it needs:

| State | Holds |
| --- | --- |
| waiting | the request |
| running | the steps, and the progress of each |
| done | the file, its size, "show in folder" |
| failed | the reason, and whether another try can help |

- **An item is a small pipeline**: load video, load sound, join. Steps without a dependency run together. cobalt works on one item
  at a time, which keeps the order clear and the site calm.
- **Progress is the mean of the steps**, with a small bar for each. Without a known size, show the bytes and no percentage.
- **Try again keeps the place and the id**, and [asks the site again](link-expiry.md).
- **Clean up** parts after success. After a failure keep them if they can [go on](resumable-downloads.md).
- **A post with many files** opens a dialog with previews. All is the default.

## In Mesu

The person wants another order than cobalt's: paste a link, see what the video has, choose, and only then click **Download**. So the
link does not start anything but a look.

- **The field is one value, `VideoLook`**: nothing, asking, known, failed, or several. The look starts as soon as the link is complete. An answer
  for a link that is no longer in the field is dropped.
- **The choices are only those that the video has**, each with the size of its file. When a choice is impossible, the line says why, and
  **Download** is off.
- **Several links** get one choice for all, and nobody asks about each of them.
- **Download** moves the videos to the list and empties the field for the next link, also during a run.

`app/videos.blood` keeps the list, and [Hirudin](hirudin.md) saves one video at a time.

- **Stop** ends the run, puts its video back in front, and keeps the list. **Continue** goes on.
- **Retry** puts the failed videos behind the others.
- There is one bar for the whole video, counted in bytes, and no list of steps.
- The list is not in a file. After a new start of the program the person pastes the link again and makes the same choices, and the `.part` files go on.
