# A spike in Blood: from a link to the first bytes

Run on 2027-01-01 with Blood 0.0.27 on Windows 11, without a login. A throwaway package of 406 lines outside this project:
links, two extractors, the plan, and a way to the network through Windows. Its 3 tests pass. It adds to
[the first probes](media-downloader-probes-2027-01-01.md).

## Twitch, through Blood's own `http` and TLS

`https://clips.twitch.tv/FaintLightGullWholeWheat`: one POST to `gql.twitch.tv` gave the title and one format, 1080p mp4. A
`Range` request for the first 65,536 bytes answered 206, of 16,299,328.

## YouTube refuses Blood's TLS

The same player request (client `visionos`, video `aqz-KE-bpKQ`) in different ways:

| Sent by | Answer |
| --- | --- |
| curl 8.19.0 (Schannel), with or without cookies | OK, 32 formats |
| Python with OpenSSL, the same header lines in the same order as Blood, `Connection` excepted | OK |
| WinHTTP of Windows, from PowerShell | OK |
| **Blood `http` with `tls.Unaudited`, the same body**, 4 times | `LOGIN_REQUIRED`, "Sign in to confirm you're not a bot" |
| WinHTTP of Windows, from Blood | OK, 32 formats |

Body and headers were the same, so the TLS connection makes the difference. Which part of it was not examined.

The request also needs the visitor id. The page `/watch?v=<id>` holds it as `VISITOR_DATA`, and it goes into the body and into
`X-Goog-Visitor-Id`. No cookies are needed. Whether the request works without the id, but through Windows, was not tried.

With WinHTTP from Blood, the plan was to join 299 (h264, 1080p, 282,209,171 bytes) and 140 (m4a, 10,271,496 bytes). The first
65,536 bytes of both arrived with 206. Blood's own `http` got a 302 for these addresses, and the spike did not follow it.

## TLS 1.2

WinHTTP also reached `https://api.streamable.com` with HTTP 200. This host refuses TLS 1.3.

## WinHTTP in Blood

It needs `ffi: Ffi { symbols: ["WinHttp*"], windows: Link { libs: ["winhttp"] } }` in `package.blood` and no C.

```blood
pub shareable extern service WinHttp {
    fn open(@ptr agent: [u16], access: u32, proxy: u64, bypass: u64, flags: u32) -> u64 = "WinHttpOpen"
    fn connect(session: u64, @ptr host: [u16], port: u16, reserved: u32) -> u64 = "WinHttpConnect"
    fn new_request(connection: u64, @ptr verb: [u16], @ptr path: [u16], version: u64, referrer: u64, accept: u64, flags: u32) -> u64 = "WinHttpOpenRequest"
    fn send(request: u64, @ptr headers: [u16], headers_len: u32, @ptr body: [u8], body_len: u32, total: u32, context: u64) -> i32 = "WinHttpSendRequest"
    fn receive(request: u64, reserved: u64) -> i32 = "WinHttpReceiveResponse"
    fn number(request: u64, what: u32, name: u64, mut value: u32, mut len: u32, index: u64) -> i32 = "WinHttpQueryHeaders"
    fn read(request: u64, @ptr mut out: [u8], len: u32, mut got: u32) -> i32 = "WinHttpReadData"
    fn close(handle: u64) -> i32 = "WinHttpCloseHandle"
}

pub struct Answer { status: u32, body: Vec<u8> }

priv const SECURE: u32 = 0x0080_0000u32
priv const STATUS_AS_NUMBER: u32 = 0x2000_0013u32

/// One request to a server with https. 0 as the status means that it did not work.
priv fn windows_ask(verb: str, url: str, headers: Vec<(str, str)>, body: str, most: u64) -> Answer needs { WinHttp } {
    let rest: str = url[8..].clone()
    let slash = rest.find("/") ?? rest.len()
    let host: str = rest[..slash].clone()
    let path: str = rest[slash..].clone()
    let lines = ""
    for (name, value) in headers { lines.push("$name: $value\r\n") }
    let nothing = Answer { status: 0, body: [] }
    let session = WinHttp.open(std.sys.utf8_to_utf16_nul(""), 4, 0, 0, 0)
    defer { let _ = WinHttp.close(session) }
    let connection = WinHttp.connect(session, std.sys.utf8_to_utf16_nul(host), 443, 0)
    defer { let _ = WinHttp.close(connection) }
    let request = WinHttp.new_request(connection, std.sys.utf8_to_utf16_nul(verb), std.sys.utf8_to_utf16_nul(path), 0, 0, 0, SECURE)
    defer { let _ = WinHttp.close(request) }
    let data = std.bytes.of_str(body)
    let len = body.len().to_u32()
    if WinHttp.send(request, std.sys.utf8_to_utf16_nul(lines), 0xffff_ffffu32, data, len, len, 0) == 0 || WinHttp.receive(request, 0) == 0 { return nothing }
    let status: u32 = 0
    let size: u32 = 4
    let _ = WinHttp.number(request, STATUS_AS_NUMBER, 0, mut status, mut size, 0)
    let out: Vec<u8> = []
    let chunk: Vec<u8> = Vec.filled(65536, 0u8)
    while out.len() < most {
        let got: u32 = 0
        if WinHttp.read(request, mut chunk, 65536, mut got) == 0 || got == 0 { break }
        for i in 0..got.to_u64() { out.push(chunk[i]) }
    }
    Answer { status, body: out }
}
```
