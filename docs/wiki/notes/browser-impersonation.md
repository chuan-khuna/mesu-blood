# Looking like a browser

Some sites know a program by how it opens the connection, before the first request. A `User-Agent` does not help.

- **The fingerprint** is the order of ciphers, extensions and groups in the first TLS message, and the settings of HTTP/2.
  Browsers have known ones.
- **yt-dlp** copies them with curl_cffi. 32 of 972 extractor files mention it, so most sites do not need it. cobalt only
  shuffles its ciphers.
- **Blood cannot do it.** Its `tls` lets the caller set ALPN, signature schemes and groups, but not ciphers or extensions. On
  2027-01-01 YouTube answered "confirm you're not a bot" to Blood, and OK to the same request from OpenSSL and from Windows.

**The TLS of Windows is the way around this.** WinHTTP is plain functions, so Blood can call it without C, and many programs use
it, so it is not rare. It copies no browser. A site that insists on a real browser stays out of reach. Say so in the error, and
do not repeat the request.

**The version of TLS is a simpler problem.** Blood's `http` knows only 1.3. Of 29 hosts that cobalt's sites use, 28 answered
with it. Only the API of Streamable needs 1.2. WinHTTP has that, and so has `vendor/firecrawl-blood/pkg/tls12`. The 29 hosts were tested
with curl ([probes](../raw/media-downloader-probes-2027-01-01.md)). From Blood itself only Twitch and YouTube were tried
([spike](../raw/blood-spike-2027-01-01.md)).

Send the headers that the site's own player sends, above all `Referer` and `Origin`. This is enough more often than a fingerprint.
