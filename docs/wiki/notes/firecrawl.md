# Firecrawl

The second tool of the app. It is [firecrawl-blood](https://github.com/firecrawl/firecrawl-blood) 0.6.0 with a window.
See [Architecture](architecture.md) for the window itself.

## Decisions

- **The app calls Firecrawl's functions. It starts no other program.** The person asked for this on 2026-12-31. So
  every choice is a control in the window, and progress, failures and Stop need no text to be read back.
- **Its source is in `vendor/firecrawl-blood/`.** Blood refuses it as a Git dependency: the package names its own parts
  by path. `vendor/firecrawl-blood/README.md` lists each change and says how to take a newer version.
- **Nothing for the Cloud is in the code.** The tool is for this computer only. Without the code, no mistake can send a
  page there. Search, sign-in and pages that need a browser are therefore not offered.
- **The licence is AGPL-3.0.** The program contains Firecrawl, so the terms cover the whole program when it is given to
  other people.
- **TLS 1.2 is off at first**, like in Firecrawl. The TLS code of Blood knows only TLS 1.3. Firecrawl has its own code
  for 1.2, and the settings turn it on.

## Parts

- `core/pages.blood`: what a run is asked for (`PageJob`), and how a saved page is found and read.
- `core/scrape.blood`: a whole run. Events go out on one channel and a stop comes in on another, like in `run.blood`.
- `app/scraper.blood`: the state of the tool, inside `State`. `app/scraper_words.blood` has its sentences.
- `ui/scraper_view.blood` draws it. `ui/reader.blood` wraps the text of a page and builds only the rows in view.
- `PageEngine` in `app/window.blood`: the way to the web. `PageEngine.Real` makes the layers of Firecrawl new for each
  run, because the settings can change between runs. The tests put a scripted web in its place.

## A run

- **Stop cancels the task.** `race` ends the work when a stop comes, and waits for the network end with it. Our copy of
  `crawl.blood` checks for this, so that the crawl writes its journal before it ends.
- **Continue uses the folder of the crawl.** Firecrawl keeps a journal there. The pages that are there are reported
  again, so the list is complete. A test compares the files with those of a crawl that was never stopped.
- **A crawl gives a page its number late**, and the number in front of a file name can change. So the state keeps no
  path for the page of a crawl. `page_file` finds the file by the rest of its name and by the address at its top.
- **The title is in the lines at the top of a file**, not in the text. The reader hides these lines.
- A map saves nothing.

## Checked on the real web, 2026-12-31

- Scrape: `example.com` and `docs.firecrawl.dev/introduction` were saved, and a 404 was listed as failed.
- Crawl of `docs.firecrawl.dev`: about 200 pages in 3 seconds, stopped, went on, and stopped again.
- Map of the same site: 1490 links.
- PDF: `arxiv.org/pdf/1706.03762` and `bitcoin.org/bitcoin.pdf` became Markdown. `www.w3.org` answered 403.
- TLS 1.2: `tls-v1-2.badssl.com:1012` failed with the setting off and was saved with it on.
- An image download finished while a crawl was running, and closing the window ended that crawl at once.
