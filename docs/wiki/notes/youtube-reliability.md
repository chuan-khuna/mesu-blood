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

With these rules 12 of 12 public videos were ready to load, up to 1 GB.

## 2. Keep what changes outside the program

Client name, version, number, user agent and order belong in a small file, not in the code. When YouTube closes a client, a new line
repairs the app without a new build. Check the file as strictly as a link, because it decides what the app sends.

## 3. Have a second way that fails for other reasons

`visionos` needs no JavaScript. `tv_samsung` does, and it worked on the same day. The other clients gave at most one format. The goal
is a rewrite, so `yt-dlp.exe` and deno are no way out, and the second way is **a JavaScript interpreter in Blood**.

It is a limited job ([measured](../raw/youtube-player-js-2027-01-01.md)): the player has 2.7 MB and about 15,000 functions, but only
221 of them run, in 1,470 calls, and none is async or a generator.

- The parser must read all of the language, because the whole file goes through it. Keep the bodies of functions unread until a call.
- A simple interpreter that walks the tree is enough for so few calls. It needs no speed tricks.
- The solver's search for the function works on the tree. Port it from yt-dlp (public domain). Turning the tree back into text is not
  needed.
- Keep the answer for each player and each `n`. A player stays the same for hours or days.
- The code comes from outside. The interpreter gets no disk, no network and a limit of steps, which `needs` in Blood can guarantee.

## 4. Notice it early and say it clearly

- A test button asks for one known free film, Big Buck Bunny. If this fails, YouTube changed. If it works, the video is the problem.
- Separate messages: needs an age check, live, removed, "YouTube changed", no connection. Only the last two are worth another try.
- Write the client, the step and the HTTP status to a log. Never the address, because it holds a signature.

## What stays out

Videos with an age limit or for members need a login. Live streams and DRM are refused. `visionos` has no videos "made for kids".

See [YouTube](youtube.md) for how it works, and [Containers and merging](containers-and-merging.md) for the join.
