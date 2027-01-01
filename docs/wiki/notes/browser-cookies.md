# Logins through cookies

Private posts, age limits and some whole sites need a login. Neither project wants the password. They use the cookies of a
browser where the person is logged in.

- **A `cookies.txt` file** that the person exports. Simple, works with every browser. Mesu's [X tool](x-likes.md) works with a cookie file already.
- **Reading the browser's own file.** Firefox has a plain SQLite file, which `bsqlite` can read. Chrome encrypts its cookies with
  AES-GCM and a key that Windows protects (DPAPI). Newer versions of Chrome protect them further, and the source of yt-dlp shows
  no way around that.

Rules for Mesu:

- Start without logins. cobalt takes only public content, and that covers most wishes.
- Later: the file first, then Firefox. Leave Chrome out.
- Send cookies only to the site that they belong to, never to its media servers unless they ask for it.
- A cookie file is a live login. It never goes into git, a log or an error message.
- **A login can be blocked** for fast or unusual requests. Say so before the first use.
