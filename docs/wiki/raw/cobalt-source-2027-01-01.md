# cobalt: what its source says

Findings from reading the source. Nothing was run.

- Source: https://github.com/imputnet/cobalt, commit `a636575b09de1fc55d9b8cd98cac88f5f2f16b42` (2026-04-06), api 11.7.1
- Read on: 2027-01-01
- Licence: `api/` AGPL-3.0. `web/` CC BY-NC-SA 4.0, and its branding is excluded.
- Not read: `services/twitter.js`, `instagram.js`, `tiktok.js`, `docs/api.md`, `core/api.js`
- Paths are under `api/src/` unless they begin with `web/`.

## Size and sites

21 services in `processing/services/`, 3,603 lines together. The largest are `youtube.js` (642), `instagram.js` (541)
and `twitter.js` (370). The smallest is `streamable.js` (22).

bilibili, bluesky, dailymotion, facebook, instagram, loom, newgrounds, ok, pinterest, reddit, rutube, snapchat,
soundcloud, streamable, tiktok, tumblr, twitch (clips), twitter, vimeo, vk, youtube.

The README promises: paste the link, get the file, move on. Only free and public content. Nothing is cached; it
"works like a fancy proxy".

## The way of a request

`processing/schema.js` → `url.js` → `match.js` → one service → `match-action.js` → `request.js`

- `schema.js`: a strict request with defaults: `videoQuality` 1080, `audioFormat` mp3, `audioBitrate` 128,
  `downloadMode` auto | audio | mute, `filenameStyle` basic, `youtubeVideoCodec` h264, `localProcessing`
  disabled | preferred | forced.
- `url.js:9` `aliasURL` rewrites other hosts and short forms to one canonical link: `youtu.be/x`, `/shorts/x` and
  `/live/x` become `/watch?v=x`; `x.com`, `vxtwitter.com` and `fixvx.com` become `twitter.com`; also `v.redd.it`,
  `dai.ly`, `b23.tv`.
- `url.js:119` `cleanURL` drops the query except one allowed parameter, and credentials, port and fragment.
- `url.js:169` `getHostIfValid` checks the registrable domain, its ending and an allowlist of subdomains.
- `url.js:192` `extract` matches patterns that are data: `service-config.js` holds strings such as `video/:id`, and
  `service-patterns.js` holds a check of the length of each part.
- `url.js:235` `resolveRedirectingURL` resolves a short link with HEAD, then GET, without following it. The target must
  belong to the same service.

## What a service returns

One small object: `urls` (one link, or video and audio), `filenameAttributes` or `filename` and `audioFilename`,
`fileMetadata`, `isHLS`, `isPhoto`, `isGif`, `picker`, `bestAudio`, `subtitles`, `cover`, `headers`, `originalRequest`.
Or `{ error: "code" }`. Codes seen: `fetch.fail`, `fetch.empty`, `fetch.rate`, `content.too_long`,
`content.video.private`, `.age`, `.region`, `.live`, `.unavailable`, `link.unsupported`, `youtube.login`, `youtube.drm`,
`youtube.decipher`. The UI turns codes into text.

## The decision

`match-action.js:11` takes that object and the wishes of the person. It knows no site's API.

- It picks one action: photo, gif, hls, muteVideo, picker, video, audio (`:69` to `:198`).
- It picks one kind of work: proxy, remux, merge, mute, audio, gif.
- It picks one kind of answer: redirect (the browser loads the file itself), tunnel, local-processing, picker, error.

What a normal video of each site needs there (`:132` to `:196`):

| Work | Sites |
| --- | --- |
| none, one finished file | facebook, instagram, loom, newgrounds, ok, pinterest, snapchat, streamable, tiktok, tumblr, twitch, twitter, vk |
| joining | bilibili, reddit (if it has sound), youtube |
| joining, or none | rutube, vimeo |

Loom, TikTok and VK are remuxed if subtitles go in. Some videos of Twitter are remuxed too.

## Streams

- `stream/manage.js:21` `createStream`: the description of a tunnel is stored encrypted, for 90 seconds unless set
  otherwise (`core/env.js:90`). Key, IV, expiry and HMAC are only in the link.
- `manage.js:139` `createInternalStream`: ffmpeg reads from `127.0.0.1`, never from the site. Headers, chunks and
  renewal therefore live in one place.
- `stream/internal.js:6`, `:10`: YouTube and VK are read in ranges of 8 MB.
- `internal.js:28`: HTTP 403 after at least three chunks runs the service again with `originalRequest`, puts the new link
  in place and goes on at the same byte. `manage.js:218` calls it `transplantTunnel`.
- `internal-hls.js:13` rewrites every address in a playlist to an internal tunnel. `:101` estimates the size of an HLS
  file from 5 random segments: average bitrate times duration.
- Estimates are raised by 10 % and sent as `Estimated-Content-Length`.

`stream/ffmpeg.js`:

| Work | Arguments |
| --- | --- |
| remux | `-c:v copy -c:a copy` |
| merge | the same with `-map 0:v -map 1:a` |
| mp4 | `-movflags faststart+frag_keyframe+empty_moov`, so the output can be streamed |
| HLS | audio to AAC with `aac_adtstoasc`; WebM from YouTube to Opus |
| audio | `-vn -b:a Nk`, or `-c:a copy`; m4a with `-f ipod` |
| gif | `palettegen` and `paletteuse` |

It ends ffmpeg with SIGTERM and, 5 seconds later, with SIGKILL. Only allowlisted metadata is written.

## YouTube

`services/youtube.js`, on top of the library youtubei.js:

- The usual client is IOS (`:194`). Clients without a cipher: IOS, ANDROID, YTSTUDIO_ANDROID, YTMUSIC_ANDROID (`:60`).
- WEB_EMBEDDED serves what IOS does not, above all more than 1080p (`:206` to `:226`). It needs a PO token and visitor
  data, which an outside session server makes (`helpers/youtube-session.js`).
- The player's JavaScript runs in `isolated-vm` with a limit of 5 seconds (`:19`). The player is renewed every 15
  minutes (`:25`).
- Codecs: h264 → mp4 with mp4a; vp9 and av1 → webm with opus. If one is missing: av1 ↔ vp9, then h264.
- Quality is the shorter side, so vertical videos count correctly.
- It refuses DRM, live streams and videos that are too long. Another id in the answer means a stub video.

## How other services get the data

| Way | Service |
| --- | --- |
| open JSON API | bluesky, streamable, reddit (`/comments/<id>.json`) |
| GraphQL | twitch (stored query and signed token), dailymotion (client token, kept until it expires) |
| JSON inside the page | bilibili (`window.__playinfo__`) |
| regex on the page | pinterest |
| renewed bearer token | vimeo, on error 8003 |
| guessed address, checked with HEAD | reddit audio: `_audio.mp4`, `_AUDIO_128.mp4` (`reddit.js:115` to `:128`) |

`misc/randomize-ciphers.js:20` shuffles the first 8 TLS ciphers.

## File names

`processing/create-filename.js`: styles classic, basic, pretty, nerdy. Characters that Windows forbids become their
full-width twins (`:3`). Control characters are removed (`:17`).

## The web UI (`web/src/`)

- One input. The paste button takes the first link of the clipboard and starts at once. A switch has auto, audio and
  mute. Enter starts, Esc clears. The button shows thinking, checking, done or error.
- A dialog lets the person pick from a post with several files.
- `lib/types/queue.ts:17` to `:31`: an item is waiting, running (with results so far), done (with the file) or error
  (with a code).
- `lib/task-manager/scheduler.ts`: an item has a pipeline of workers with `dependsOn`. One item runs at a time. Its
  fetches run together, then one remux or encode.
- Intermediate files are deleted after success and after an error.
- Progress is the mean over the steps of the pipeline. Each step also has its own bar.
- Retry sends the original request again under the same id.
- `lib/task-manager/workers/fetch.ts`: three more attempts, writes to disk, and compares `Content-Length` with what
  arrived. An empty answer is an error.
- libav.js remuxes inside the browser.
