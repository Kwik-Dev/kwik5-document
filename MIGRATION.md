# Where this came from

The manual was written inside the application repository, as `document/src/` with its Hugo
site in `document/hugo/`. It moved here (as a copy — the original stays where it was, frozen)
so that the documentation can be open sourced, versioned and published on its own.

| | |
| --- | --- |
| source repo | `kwik-visual-code`, path `document/` |
| source commit | `08e6a4d1ac24f5d67070a77b17ecf694c0b7872f` — "update exporter doc" |
| migrated | 2026-11-22 |
| `git log --follow` / blame | still works in the source repo; this copy starts a new history |

What changed in the move:

- `document/src/` → `content/`; `document/hugo/{layouts,static,archetypes}` → the same paths here.
- The theme went from a vendored copy (Relearn 9.1.0, 198 files, 30 MB) to a Hugo module pinned
  to the 9.1.0 commit `aa16cb1` in `go.mod`.
- `config_prod.toml` + `hugo.toml` (which disagreed, and of which only one was used, because
  `--config` replaces the default) collapsed into one `hugo.toml`.
- `locale` went from `ja-jp` to `en-us`: the document is English, with 17 Japanese pages that
  still need their own place in a real bilingual build.
- Dropped: `document/docs/` (the build output), `document/seminar/` (teaching material and
  its binaries), `content/_index.md.txt` (a stray), `content/.agentic-tools-mcp/` (an empty AI-tool
  state file), and `content/ai/cms.html` (a saved HTML page that Hugo 0.166 refuses to parse at all).
- Not copied: `document/hugo/.crush/`, `.hugo_build.lock`.

Parity check at the time of the move: the new tree builds 314 HTML files and 2210 non-page
files under the old `baseURL`, byte-identical in path set to the old build except the search
index and lunr language assets (`*.jp` → `*.en`), which is the language change working as
intended.
