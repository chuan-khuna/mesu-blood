# Reliable downloads from YouTube

No program is reliable here for long on its own. yt-dlp changed its default clients eight times in 16 months. So the aim is: work
nearly always, repair itself when it can, and say clearly when it cannot. All numbers are from
[the trials](../raw/blood-youtube-trials-2027-01-01.md).

## 1. Do each download right

| Rule | Why |
| --- | --- |
| Talk through [WinHTTP](hirudin.md) | YouTube refuses Blood's own TLS |
| Load in pieces of 10 MiB with `Range` | 10 MB in 0.6 s. Without `Range` 3 MB in 8 s |
| Ask for the last 1,000 bytes first | about one visitor id in eight was limited to the first 11 to 15 MB. This shows it before the download |
| After a 403, take a new address **and a new visitor id** | with the same id, three new addresses failed too |
| Go on only if the size is the same | otherwise it is another file |
| Ask for the address just before the download | [addresses end](link-expiry.md) |
| At most a few tries, with pauses | many requests make YouTube ask for a login |

With these rules 12 of 12 public videos were ready to load, up to 1 GB. [Hirudin](hirudin.md) follows all of them, and [every public
video that it was given](../raw/hirudin-checks-2027-01-01.md) arrived.

## 2. Keep what changes outside the program

The client is built in, and the table `[youtube.client]` in `settings.toml` replaces it. When YouTube closes the client, this
[repairs the app](hirudin.md#when-youtube-changes) without a new build. It can hold one client and no order of several.

## 3. Have a second way that fails for other reasons

`visionos` needs no JavaScript. `tv_samsung` does, and it worked on the same day. The other clients gave at most one format. The goal
is a rewrite, so `yt-dlp.exe` and deno are no way out, and the second way is **a JavaScript interpreter in Blood**. It is not written yet.

It is a limited job ([measured](../raw/youtube-player-js-2027-01-01.md)): the player has 2.7 MB and about 15,000 functions, but only
221 of them run, in 1,470 calls, and none is async or a generator.

- The parser must read all of the language, because the whole file goes through it. Keep the bodies of functions unread until a call.
- A simple interpreter that walks the tree is enough for so few calls. It needs no speed tricks.
- The solver's search for the function works on the tree. Port it from yt-dlp (public domain). Turning the tree back into text is not
  needed.
- Keep the answer for each player and each `n`. A player stays the same for hours or days.
- The code comes from outside. The interpreter gets no disk, no network and a limit of steps, which `needs` in Blood can guarantee.

## 4. Notice it early and say it clearly

- When an answer lacks something, the run itself asks for one known free film, Big Buck Bunny. If this fails, YouTube changed. If it
  works, the video is the problem. So no test button is needed.
- Separate messages (`Trouble`): refused with YouTube's own sentence, taken for a robot, live, changed, no connection, full disk.
- A problem that the next video would have too stops the list and keeps it. Any other one goes to the failed videos, and the list goes on.
- The message names what is missing. There is no log file, and no message holds an address, because that has a signature.

## What stays out

Videos with an age limit or for members need a login. Live streams and DRM are refused. `visionos` has no videos "made for kids".

See [YouTube](youtube.md) for how it works, and [Containers and merging](containers-and-merging.md) for the join.
