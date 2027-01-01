# Trials: whole YouTube downloads in Blood

Run on 2027-01-01 with the throwaway package of [the spike](blood-spike-2027-01-01.md), client `visionos`, through WinHTTP, without
a login, from one address. Blood 0.0.27, Windows 11.

## A whole video

`aqz-KE-bpKQ`, formats 135 (32,178,329 bytes) and 140 (10,271,496 bytes), in pieces of 10 MiB with `Range`.

- 135 took 2.0 s and 140 took 0.3 s. Joining in Blood took 12 ms.
- After 10 MiB the signature in the address was broken on purpose. The server answered 403. A new address for the same format went
  on at the same byte.
- The SHA-256 of both streams in the joined file equals that of the two files (ffmpeg `streamhash`). ffmpeg decodes all of it and
  can jump to 400 s. No other player was tried.

## Without `Range` the server is slow

Same address, curl: 10,000,000 bytes in 0.6 s with `Range`. 3,227,632 bytes in 8 s without.

## Some visitor ids are limited

14 videos with one visitor id: 11 gave formats and a plan, 3 did not (unavailable, age limit, ended live stream). For 6 of the 11
the last 1,000 bytes answered 403, and these were the larger files. With other visitor ids the same videos arrived completely.

Then 8 new visitor ids, one video (`lsguqyKfVQg`, 136, 27,371,766 bytes), asking for the last 1,000 bytes:

- 7 got 206. 1 got 403.
- The limited one could read at 1, 5, 9, 10 and 11 MB, but not at 15 MB.
- Three new addresses for the same visitor id got 403 too. The next visitor ids got 206.

yt-dlp 2026.12.12 with `visionos` met the same: 403 after 10,028,195 bytes of this video, and it gave up (with `--retries 0`). Why an id
is limited is not known.

Last, 12 videos, each with a new visitor id, and a check of the end of both files: 12 of 12 were good. No limited id came up in this
run, so the change to another id was not seen at work there.

## Clients on this day

yt-dlp 2026.12.12 with `yt-dlp-ejs` and deno, `aqz-KE-bpKQ`:

| Client | JavaScript | Formats with an address |
| --- | --- | --- |
| `visionos` | no | all up to 2160p |
| `tv_samsung` | yes | 38. A whole download of `lsguqyKfVQg` 136 worked |
| `web_embedded`, `mweb`, `android_vr` | yes, yes, no | 1 each |
| `web`, `ios` | yes, no | 0 |

## How often the clients change

Releases of yt-dlp whose changelog names a change of the default YouTube clients, from August 2025 to December 2026: 2025-08-22,
2025-09-26, 2025-10-22 (workaround), 2026-01-29, 2026-08-19, 2026-10-21, 2026-11-23, 2026-12-06. Eight in 16 months.

## The joiner in Blood

```blood
/// Puts a video-only and a sound-only fragmented MP4 into one file. It copies, and decodes nothing.
namespace mesu.hirudin

/// The file is not built as this code expects.
@derive(Eq, Show)
pub struct NotFragmented { pub lacks: str }

@derive(Copy)
priv struct Box4 { start: u64, body: u64, end: u64 }

/// One `moof` and its `mdat`.
@derive(Copy)
priv struct Part { micros: u64, number_at: u64, start: u64, end: u64 }

priv struct Strand { mvhd: Box4, trak: Box4, trex: Box4, parts: Vec<Part> }

priv fn be32(b: Vec<u8>, at: u64) -> u64 { ((b[at].to_u64() * 256 + b[at + 1].to_u64()) * 256 + b[at + 2].to_u64()) * 256 + b[at + 3].to_u64() }
priv fn be64(b: Vec<u8>, at: u64) -> u64 { be32(b, at) * 0x1_0000_0000 + be32(b, at + 4) }

priv fn put32(mut b: Vec<u8>, at: u64, value: u64) {
    b[at] = (value / 0x100_0000 % 256).to_u8()
    b[at + 1] = (value / 0x1_0000 % 256).to_u8()
    b[at + 2] = (value / 0x100 % 256).to_u8()
    b[at + 3] = (value % 256).to_u8()
}

priv fn is_kind(b: Vec<u8>, at: u64, kind: str) -> bool {
    for i in 0..4 { if b[at + 4 + i] != kind.byte(i) { return false } }
    true
}

/// The box that begins at `at`.
priv fn box_at(b: Vec<u8>, at: u64, limit: u64) -> Box4 fails { NotFragmented } {
    if at + 8 > limit { fail NotFragmented { lacks: "the head of a box" } }
    let short = be32(b, at)
    let head: u64 = if short == 1 { 16 } else { 8 }
    if at + head > limit { fail NotFragmented { lacks: "the head of a box" } }
    let len = if short == 1 { be64(b, at + 8) } else if short == 0 { limit - at } else { short }
    if len < head || len > limit - at { fail NotFragmented { lacks: "the end of a box" } }
    Box4 { start: at, body: at + head, end: at + len }
}

priv fn child(b: Vec<u8>, parent: Box4, kind: str) -> Box4 fails { NotFragmented } {
    let at = parent.body
    while at < parent.end {
        let found = box_at(b, at, parent.end)?
        if is_kind(b, at, kind) { return found }
        at = found.end
    }
    fail NotFragmented { lacks: kind.clone() }
}

/// Reads the plan of a file and gives its only track the number `number`.
priv fn read_track(mut b: Vec<u8>, number: u64) -> Strand fails { NotFragmented } {
    let all = Box4 { start: 0, body: 0, end: b.len() }
    let moov = child(b, all, "moov")?
    let mvhd = child(b, moov, "mvhd")?
    let trak = child(b, moov, "trak")?
    let tkhd = child(b, trak, "tkhd")?
    put32(mut b, tkhd.body + (if b[tkhd.body] == 1 { 20 } else { 12 }), number)
    let mdhd = child(b, child(b, trak, "mdia")?, "mdhd")?
    let scale = be32(b, mdhd.body + (if b[mdhd.body] == 1 { 20 } else { 12 }))
    if scale == 0 { fail NotFragmented { lacks: "a time scale" } }
    let trex = child(b, child(b, moov, "mvex")?, "trex")?
    put32(mut b, trex.body + 4, number)
    let parts: Vec<Part> = []
    let at = moov.end
    while at < b.len() {
        let moof = box_at(b, at, b.len())?
        at = moof.end
        if !is_kind(b, moof.start, "moof") { continue }
        let data = box_at(b, moof.end, b.len())?
        let traf = child(b, moof, "traf")?
        let tfhd = child(b, traf, "tfhd")?
        if b[tfhd.body + 3] % 2 == 1 { fail NotFragmented { lacks: "positions that are relative" } }
        put32(mut b, tfhd.body + 4, number)
        let tfdt = child(b, traf, "tfdt")?
        let when = if b[tfdt.body] == 1 { be64(b, tfdt.body + 4) } else { be32(b, tfdt.body + 4) }
        parts.push(Part { micros: when * 1_000_000 / scale, number_at: child(b, moof, "mfhd")?.body + 4, start: moof.start, end: data.end })
        at = data.end
    }
    if parts.is_empty() { fail NotFragmented { lacks: "moof" } }
    Strand { mvhd, trak, trex, parts }
}

priv fn head_of(len: u64, kind: str) -> Vec<u8> {
    let out: Vec<u8> = Vec.filled(8, 0u8)
    put32(mut out, 0, len)
    for i in 0..4 { out[4 + i] = kind.byte(i) }
    out
}

pub fn join(mut video: Vec<u8>, mut audio: Vec<u8>, path: str) needs { std.sys.Fs } fails { NotFragmented, std.sys.IoError } {
    let v = read_track(mut video, 1)?
    let a = read_track(mut audio, 2)?
    // The last field of `mvhd` is the next free track number.
    put32(mut video, v.mvhd.end - 4, 3)
    let ftyp = box_at(video, 0, video.len())?
    let mvex_len = 8 + (v.trex.end - v.trex.start) + (a.trex.end - a.trex.start)
    let moov_len = 8 + (v.mvhd.end - v.mvhd.start) + (v.trak.end - v.trak.start) + (a.trak.end - a.trak.start) + mvex_len
    let file = std.sys.Fs.open(path, .Truncate)?
    defer std.sys.Fs.close_quiet(file)
    std.sys.Fs.write_all(file, video[ftyp.start..ftyp.end])?
    std.sys.Fs.write_all(file, head_of(moov_len, "moov"))?
    std.sys.Fs.write_all(file, video[v.mvhd.start..v.mvhd.end])?
    std.sys.Fs.write_all(file, video[v.trak.start..v.trak.end])?
    std.sys.Fs.write_all(file, audio[a.trak.start..a.trak.end])?
    std.sys.Fs.write_all(file, head_of(mvex_len, "mvex"))?
    std.sys.Fs.write_all(file, video[v.trex.start..v.trex.end])?
    std.sys.Fs.write_all(file, audio[a.trex.start..a.trex.end])?
    let i: u64 = 0
    let j: u64 = 0
    while i < v.parts.len() || j < a.parts.len() {
        let is_video = j == a.parts.len() || (i < v.parts.len() && v.parts[i].micros <= a.parts[j].micros)
        if is_video {
            let p = v.parts[i]
            i += 1
            put32(mut video, p.number_at, i + j)
            std.sys.Fs.write_all(file, video[p.start..p.end])?
        } else {
            let p = a.parts[j]
            j += 1
            put32(mut audio, p.number_at, i + j)
            std.sys.Fs.write_all(file, audio[p.start..p.end])?
        }
    }
}
```
