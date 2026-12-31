# Notes

## The app

- [Architecture](architecture.md) - how the parts fit together, why there is no C, what Windows does with AVIF, drawing during a resize, the button in the title strip, the list of the tools, the icons, the name, the shared list of files, the dithered bars, and pitfalls in Blood 0.0.27
- [Firecrawl](firecrawl.md) - why its source is in `vendor/`, how the app calls it without a command line, what the licence means, how a run stops and goes on, which files belong to it, and what is left out
- [X likes](x-likes.md) - how the X likes downloader became the third tool, where its engine is, which files it keeps, what to do when X changes, and what was never checked

## How X works

- [X web API client](x-web-api.md) - the session, headers, signature, endpoints, limits and errors of X, as gallery-dl uses them
- [Timelines and media](x-timelines-and-media.md) - how a page of likes becomes a list of files, and which posts are left out
