# X likes

The third tool of the app. It saves the photos and videos of liked posts. It was a program of its own, `twdl`, in the
sibling project `twitter-download`, and came into this app on 2026-12-31 because the person asked for it. See
[Architecture](architecture.md) for the window, [X web API client](x-web-api.md) for the requests, and
[Timelines and media](x-timelines-and-media.md) for how a page of likes becomes files.

## Decisions

- **The engine is a package of its own, `utils.x`, in `src/x/`.** It came over unchanged except for its name. It knows
  nothing about the window or the settings file, so its 76 tests still count.
- **The command line and terminal programs did not come along.** The person wants functions in the window.
- **The tool does not use the web client of the image tool.** That one follows redirects. Here a redirect means that the
  login has expired, so the tool must see it. `LikesEngine.Real` therefore takes `http.Client.Live`.
- **Only `x.com` gets cookies.** The file servers of X get none. The cookies are written only to the cookie file.
- **The files of a download folder keep their old names**, `.twdl-*`. So a folder that `twdl` filled goes on here.
- **The settings are in a table, `[x_likes]`**, with the names that `twdl` used. `query_ids` is only in the file.

## Parts

- `src/x/run.blood`: a whole run. Commands come in on one channel and events go out on another. After a run with failed
  files it waits for a retry, a stop, or the end of the command channel. So a new run can begin only after `RunReturned`.
- `core/likes.blood`: the choices and their table in the settings file.
- `app/likes.blood`: the state of the tool, inside `State`. `app/likes_words.blood` has its sentences.
- `ui/likes_view.blood` draws it. The saved and failed files are drawn by `ui/gallery_view.blood`, like those of Images.
- `src/x/sim/`: a made-up X with a signing page, an API and media. All logins in it are made up. A test of the loop
  clicks through the whole window with the real engine and this X.

## Files beside the media

| File | Holds |
| --- | --- |
| `.twdl-history.jsonl` | One JSON record for each item, saved, found or failed |
| `.twdl-position-<user>.json` | The page in progress for one user. It exists until a run reaches the end. |
| `.twdl.lock` | Nothing. A run locks it, so that a second run for the folder is refused. |

When a run goes on with a `.part` file, it asks for the last 1,024 bytes again and compares them. If they differ, it
starts the file again. This finds an end that a power failure damaged.

## When X changes

- A new query id: run `uv run src/x/tools/operations.py`, then the tests. Until then, `[x_likes.query_ids]` in the
  settings file can replace one.
- A new way to sign: `src/x/sign.blood`. `uv run src/x/tools/signatures.py` makes the expected values from two other
  programs.
- When no post on a page can be read, the run ends and names the missing field.

## What was checked

On 2026-12-31, in the real window: both dialogs, the stored choices, and a run with a made-up login. X's API refused that
login, so the signing page and the requests work from this program.

**Not checked: a real login**, X's real replies, and media from X's own servers. The TLS code that carries the login is
unaudited. Only the owner makes requests with a real login. Tests and agents do not.
