## Agent skills

### Issue tracker

Issues and specs are local markdown files under `.scratch/<feature-slug>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

## Project docs

### Wiki

`docs/wiki/` is an LLM-maintained wiki (pattern:
https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). You write and maintain
it; the human sources material and asks questions.

- `docs/wiki/raw/`: raw sources (articles, papers, data, images). Immutable. Read, never edit.
- `docs/wiki/notes/`: distilled notes, one topic per file, `<slug>.md` (or `.html`).
  Interlink them.
- `docs/wiki/notes/index.md`: catalog of every note as one bullet,
  `- [Title](slug.md) — one-line summary`, grouped by category.
- `docs/wiki/logs/yyyy-mm-dd.md`: one append-only log per day.

Operations:

- **Ingest**: read the new source in `raw/`, write or update the relevant notes (one source
  may touch many), update `index.md`, append a log entry.
- **Query**: read `index.md` first, then the relevant notes, and answer with citations. File
  good answers back as new notes.
- **Lint**: when asked, check for contradictions, stale claims, orphan notes, missing
  cross-references and concepts without a note. Fix them and log the pass.

Rules:

- Read the index before working on an area, and open the notes relevant to it.
- When you add, rename or remove a note, update `index.md` in the same change.
- Keep notes in step with the code they describe: if a change makes a note wrong, fix it in
  the same change.
- After every wiki action, append one line to today's log, creating the file if it is
  missing. Format: `- hh:mm - <summary of the wiki action, about 50 words>`

### HTML documents

When you write a note or other document in `docs/` as HTML, follow the page contract at the
top of `docs/shared/doc.js`. Linking `globals.css` and `doc.js` gives the page its themes,
Shiki highlighting, Pele diagrams, table of contents and glossary cards.

- Shared code: link `docs/shared/` files by relative path; add new shared CSS/JS there.
- Colour: write every colour in `oklch()`; derive with `color-mix(in oklch, …)`.
- Glossary: define each term once, in `<dl class="glossary">` or a table marked
  `data-glossary`, with id `term-<slug>`. Link its first use in each `h2` section with
  `<a class="term" href="#term-<slug>">`, only for terms that have an entry.
- Technical manuals (setup guides, runbooks, how-to, API guides): ASD-STE100 at about 60%.
  Numbered steps, one action each, starting with a verb; condition before action; active
  voice; 20 words or fewer; warnings before their step; the glossary term every time.
  Explanations may read naturally. Thai text follows the same principles.

### Records

Discussion records live at docs/records/yyyy-mm-dd-<slug>.md, dated the day the discussion
took place. Each record captures one discussion: what was discussed, what was decided, and
any open questions.

## Tools

### Python

Use `uv` for everything Python: `uv run <script>`, `uv add <pkg>`, `uv sync`. Run it
instead of calling `python`, `pip` or `venv` directly. Lint and format with ruff
(`uvx ruff check`, `uvx ruff format`), configured by `ruff.toml` at the project root.

### Node

Use `bun` as the package manager (`bun install`, `bun add`, `bun run`). Fall back to `npm`
only when bun can't do the job.

When you set up a Node project or add a package manager config, set a minimum release age
of 7 days for both tools, so freshly published (possibly compromised) versions are never
installed:

- `bunfig.toml`:
  ```toml
  [install]
  minimumReleaseAge = 604800 # 7 days, in seconds
  ```
- `.npmrc` (needs npm >= 11.10):
  ```ini
  min-release-age=7
  ```
