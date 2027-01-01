# Architecture

How the app fits together, and why. It is one window with four tools: Images, [Firecrawl](firecrawl.md),
[X likes](x-likes.md) and [YouTube](hirudin.md). The last three have notes of their own.

## Parts

One Blood package, `mesu`, with one namespace. The folders only sort the files, so a move between them needs no
change in the code. Firecrawl is a package in `vendor/`, the engine of the X tool is one in `src/x/`, and that of the
YouTube tool is one in `src/hirudin/`, which uses [four packages of smear](sound-to-mp3.md) in `vendor/`.

- `core/run.blood` does a whole run of the image tool. Commands come in on one channel and events go out on another, so it knows
  nothing about the window.
- `core/pictures.blood` makes thumbnails and converts. `avif.blood` and `profile.blood` read the few parts of image
  files that no package reads, and `windows.blood` names the functions of Windows.
- `app/state.blood` holds all that is on screen. `update` changes it, `ui/view.blood` only reads it. Work for other
  threads leaves the state as an `Ask`. `State.tool` says which tool is on the screen. The others go on working.
- `app/gallery.blood` holds the files of a run: those that arrive, the saved and the failed ones. Images, X likes and
  YouTube each have one, and `ui/gallery_view.blood` draws both.
- `app/window.blood` owns the loop. Each tool has a task for its runs, one task asks YouTube about a pasted link, one does chores
  (dialogs, disk), and two make thumbnails.

## Decisions

- **The project has no C.** What only Windows can do, Blood calls through an `extern service`: plain functions,
  with a handle or a pointer as a number. Blood's own `ui` package still has C inside, because a window needs it.
- **Downloads use Blood's `http`**, except those of YouTube, which [refuses it](browser-impersonation.md). It knows only TLS 1.3, and its TLS code (`tls.Unaudited`) is not audited. On
  2026-12-31 the image servers of X, Reddit, Instagram, Pinterest, Flickr, Amazon, Unsplash, Wikimedia and GitHub
  all answered. A server with only TLS 1.2 fails.
- **Blood's `image` reads and writes pictures, and Windows reads the rest**, above all AVIF. AVIF needs the AV1
  extension. Very small AVIF pictures (8 by 6) fail there too.
- **A conversion that fails keeps the original file**, and the window says so. Animations count as failed.
- **The delay between images counts from the start and from the end of every other image.** So it is a real pause
  with one image at a time, and images still start apart with ten. Retries do not wait for it.
- **Retries wait 1, 2, 4 .. 30 seconds**, or from another first wait that the person chose, less up to half at random, so that images that failed together do not
  come back together. `Retry-After` is added in front. Above 60 seconds the image fails and says how long the
  server asks to wait. Only what may work later is tried again: no answer, a lost connection, and HTTP 408, 425,
  429, 500, 502, 503, 504 and from 520 on. `http.Client.Retry` is not used, because it can neither report the
  wait to the window nor end it when the person clicks Stop.
- **A folder name that Windows would refuse stops Start**, and the window says why. A changed name would surprise the
  person. The run checks the name again, so none leads out of `downloads`. The name is not in the settings file, or a
  later start of the program would quietly go on in an old folder.
- **The bytes decide the format**, not the link or the content type. Only known image endings are ever written.
- **The box for links is our own editor** (`ui/sheet.blood`). `v.field` in Blood's `ui` flattens line breaks, and
  `v.editor` does not process typing on Windows.
- **Text files and generated links go into the box**, so the box is the only source of links.
- **The link generator uses the same editor for its example** (`draw_editor`), because `v.field` neither tells the
  program what is selected nor shows it without the focus. The messages of the editor go to the example while the
  generator is open. `core/series.blood` makes the links and knows nothing about the window.
- **A tool that is not on the screen gives its pictures back.** Windows takes at most 256 pictures for the whole window, and
  two galleries together can need more. `Gallery.set_open` frees them and asks for them again later.
- **`ui.desktop` is not used.** Its functions belong to the window's thread, and a dialog there stops the drawing.

## AVIF and Windows

- Windows drops transparency without a word. The file keeps it as a second picture. `avif_of_opacity` makes a copy
  of the file that names this second picture as the one to show, and Windows then decodes it as grey.
- Windows reports one frame for an animation. The brand `avis` at byte 8 tells it apart.

## Drawing while the window is resized

While a person drags the edge of a window, Windows keeps the program inside its own loop. Blood's `ui` can still
draw then, but only a view that did not ask for the size of the window. `View.width`, `View.height` and `View.list`
ask for it. With one of them, the new part of the window stays empty until the person lets go.

`draw_rows` in `ui/view.blood` therefore scrolls without `View.list`: a row of fixed height aligns the built rows to
its end, so they begin above it. A test asserts `!Scene.reads_viewport(..)`.

## The strip at the top

Windows moves the window by the top 36 points, so a control there gets no clicks. `Desk.free_title` tells `ui` which
place belongs to the settings button, again after each change of the width.

## The list of the tools

The person chooses a tool in a list at the left (`draw_nav` in `ui/view.blood`), as they asked on 2026-12-31. Each tool
has its icon over its name. A new tool is one more line in `TOOLS` and one more drawing in `ui/tool_icons.blood`. The list is `NAV_W` wide, and the rest of the window belongs to the open tool, so its widths
come from `State.tool_w` and not from the width of the window. A dialog lies over both.

## Icons

All icons are 16 rows of 16 square pixels, written as text. `ui/icon.blood` has the one of the program, Scalpel, and
`tools/icon.py` makes the file for Windows from it. Run that tool again after a change of the drawing. The icons of the
tools are in a file of their own, because `icon.py` takes every row that it finds in `icon.blood`. The other proposals
are in [the first record of the icons](../../records/icons.html) and in [the record for Mesu](../../records/mesu-icons.html).

## Name

The app was called Utils until 2026-12-31. Mesu (メス) is Japanese for a scalpel, from Dutch *mes*, because the app is
written in Blood. Its colours stayed blue and cyan, as the person asked.

## Dithered bars

`ui/look.blood` draws them on a canvas, which takes at most 256 lines. A dot row is one dashed line: the period is
four dots and the dash is one. The 4 by 4 matrix of Bayer decides which rows and columns light up. A dot is 2 points,
rounded to whole pixels, so that the pattern stays sharp at any scale.

## Pitfalls in Blood 0.0.27

- `http` reports a connection that ends in the middle of a body as `ResponseError.Malformed`, not as a lost
  connection, and `ClientError.is_retryable` says no to it.
- `std.text.ascii_lower_str` can return a view of its argument. Clone a slice before the call.
- `.clone()` on a `view str` gives another view. `.to_owned()` gives a copy.
- A `priv layer` is visible only in its own file. A script that two test files share must be `pub`.
- Only `main` and `test` bodies may provide layers. Helpers name the services in `needs`.
- A package that is a direct dependency has its `caps` on its `Dep`, and may not have a `Grant` too.
