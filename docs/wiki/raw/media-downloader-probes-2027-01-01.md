# Probes for a media downloader

What was run on 2027-01-01, on Windows 11, without a login and without cookies.

## Which sites speak TLS 1.3

One HEAD request to `/` of each host with curl 8.19.0 (Schannel) and `--tlsv1.3`. Any HTTP status counts as an answer. This
says nothing about whether the site accepts real requests, and it was not done with Blood's own TLS.

28 of 29 answered: www.youtube.com, redirector.googlevideo.com, www.reddit.com, v.redd.it, public.api.bsky.app,
video.cdn.bsky.app, graphql.api.dailymotion.com, api.vimeo.com, gql.twitch.tv, www.tiktok.com, www.instagram.com,
i.instagram.com, web.facebook.com, www.pinterest.com, v1.pinimg.com, api-v2.soundcloud.com, soundcloud.com,
www.bilibili.com, api.bilibili.tv, rutube.ru, api.vk.com, ok.ru, www.loom.com, www.newgrounds.com, www.tumblr.com,
api-http2.tumblr.com, www.snapchat.com, api.x.com.

**api.streamable.com did not.** It and streamable.com accept TLS 1.2 (HTTP 400) and refuse TLS 1.3.
cdn-cf-east.streamable.com accepts both.

## YouTube without JavaScript

`yt-dlp` 2026.12.12 through `uvx`, with `--ignore-config --no-cache-dir --no-js-runtimes`, on one video: Big Buck Bunny of
the Blender Foundation, `aqz-KE-bpKQ`.

- It used only the client `visionos` and listed formats up to 3840x2160: h264 up to 1080p60, vp9 and av1 up to 2160p60.
- **No format had both video and sound.** The HLS formats were separate too.
- Above 1080p there is av1 in mp4 (400, 401) and vp9 in webm (308, 315).
- Format 140 (m4a, 10,271,496 bytes) and format 160 (mp4, 4,541,422 bytes) arrived completely, without a 403.
- With deno, `tv_samsung` gave nothing more, because the solver script was not installed. The list was the same.
- An installed yt-dlp of 2025-12-08 listed formats too, through a client named android sdkless, which the current default
  list no longer has. Whether its links still work was not tried.

One video on one day from one address. Other videos, countries and addresses can differ.

## Joining video and sound without ffmpeg

Formats 160 and 140 are fragmented MP4: `ftyp`, `moov`, `sidx`, then pairs of `moof` and `mdat` (123 and 64 pairs). The script
below copies both tracks into one `moov`, gives the sound the track number 2, sorts the pairs by time and numbers them again.
It decodes nothing.

- Result: 14,810,371 bytes, in 0.1 seconds.
- ffprobe shows h264 with 634.567 s and aac with 634.625 s.
- ffmpeg decodes the whole file without an error.
- The SHA-256 of both streams is the same as in the two source files (`-c copy -f streamhash`).
- Not checked: other players, seeking, whether picture and sound match by eye and ear, files from other sites, WebM.

```python
"""Throwaway: joins one video-only and one audio-only fragmented MP4 without ffmpeg."""
import struct, sys
def boxes(b, at=0, end=None):
    end = len(b) if end is None else end
    while at < end:
        n, k = struct.unpack_from('>I4s', b, at); h = 8
        if n == 1: n = struct.unpack_from('>Q', b, at + 8)[0]; h = 16
        if n == 0: n = end - at
        yield k.decode('latin1'), at, at + h, at + n
        at += n
def box(k, body): return struct.pack('>I4s', len(body) + 8, k.encode()) + body
def find(b, path, at=0, end=None):
    for k, s, c, e in boxes(b, at, end):
        if k == path[0]: return (s, c, e) if len(path) == 1 else find(b, path[1:], c, e)
def u32(b, at): return struct.unpack_from('>I', b, at)[0]
class Track:
    def __init__(t, path, number):
        b = t.b = bytearray(open(path, 'rb').read()); t.number = number
        t.moov = find(b, ['moov']); mvhd = find(b, ['moov', 'mvhd']); t.mvhd = bytes(b[mvhd[0]:mvhd[2]])
        v = b[mvhd[1]]; t.movie_scale = u32(b, mvhd[1] + (20 if v else 12))
        tk = find(b, ['moov', 'trak', 'tkhd']); struct.pack_into('>I', b, tk[1] + (20 if b[tk[1]] else 12), number)
        md = find(b, ['moov', 'trak', 'mdia', 'mdhd']); t.scale = u32(b, md[1] + (20 if b[md[1]] else 12))
        tr = find(b, ['moov', 'trak']); t.trak = bytes(b[tr[0]:tr[2]])
        t.edts = find(b, ['moov', 'trak', 'edts'])
        tx = find(b, ['moov', 'mvex', 'trex']); struct.pack_into('>I', b, tx[1] + 4, number); t.trex = bytes(b[tx[0]:tx[2]])
        t.parts = []; top = list(boxes(b))
        for i, (k, s, c, e) in enumerate(top):
            if k != 'moof': continue
            assert top[i + 1][0] == 'mdat'
            tf = find(b, ['traf', 'tfhd'], c, e); flags = u32(b, tf[1]) & 0xffffff
            assert not flags & 1, 'absolute offsets'
            struct.pack_into('>I', b, tf[1] + 4, number)
            td = find(b, ['traf', 'tfdt'], c, e)
            when = struct.unpack_from('>Q' if b[td[1]] else '>I', b, td[1] + 4)[0]
            t.parts.append((when / t.scale, number, s, find(b, ['mfhd'], c, e)[1] + 4, top[i + 1][3]))
        t.kinds = [k for k, *_ in top if k not in ('moof', 'mdat')]
v, a = Track(sys.argv[1], 1), Track(sys.argv[2], 2)
print('top boxes', v.kinds, a.kinds, 'movie scales', v.movie_scale, a.movie_scale, 'edts', bool(v.edts), bool(a.edts), 'fragments', len(v.parts), len(a.parts))
ft = find(v.b, ['ftyp'])
with open(sys.argv[3], 'wb') as out:
    out.write(v.b[ft[0]:ft[2]] + box('moov', v.mvhd + v.trak + a.trak + box('mvex', v.trex + a.trex)))
    for i, (_, number, s, seq, e) in enumerate(sorted(v.parts + a.parts)):
        b = (v, a)[number - 1].b; struct.pack_into('>I', b, seq, i + 1); out.write(b[s:e])
```
