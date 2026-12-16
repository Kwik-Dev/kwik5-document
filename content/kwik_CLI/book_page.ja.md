---
title: "Books and pages"
chapter: true
weight: 5
translation: pending
translation_note: English body; Japanese pending
---

`kwik book` and `kwik page` replace the old `create_book.command` and
`create_book_class.command` launchers, without the shell scripts and without their
platform divergence. They lay down **code only**: no PSDs, images, audio or
video. Assets are yours (or a coding agent's) to copy in.

```bash
$K book                            # list the project's books
$K book MyBook                     # …with its pages, flagging any mismatch with index.lua
$K book new MyBook page1 page2     # a book skeleton + two pages (default layer: bg)
$K page MyBook                     # list one book's pages
$K page add MyBook page3           # add a page to an existing book
$K page add MyBook page4 --layer layers/rect_0.lua --class particles
```

The domain has three nouns — **book**, **page**, **layer** — and one modifier: a
layer may have a **class**, which is a variant file `<layer>_<class>.lua` plus a
`class = { "…" }` entry in the generated scene.

The scripts collapse that into two flag-heavy commands with disjoint conventions.
The CLI separates the nouns, which makes `create_book` and `create_book_class`
*the same command*, with the layer/class flags optional:

```text
kwik book                          list the project's books
kwik book new <book> [<page>…]     create a book, optionally with its first pages

kwik page [<book>]                 list a book's pages
kwik page add [<book>] [<page>…]   add pages, optionally with a layer and classes
```

| Script | CLI |
|---|---|
| `create_book.command [dst] [book] [pages…]` | `kwik book new <book> <page>…` |
| `create_book_class.command --book --pages --src --class` | `kwik page add <book> <page>… --layer <file> --class <name>` |

**Why `kwik page add` and not `kwik book page add`.** The book is already selected
by `--book` (or resolved), so a `book` level in the command path would carry no
information `--book` does not — the project is the only real container. Flat nouns
also match the scripts, match how the project already thinks
(`App/<book>/<page>.lua`, `env.page`), and leave room for `kwik layer` later.

- Bare `kwik book` and bare `kwik page` **list**, mirroring `git branch` /
  `git remote`. Creation is always an explicit verb (`new`, `add`), so a typo
  cannot silently create directories; a mistyped `kwik page MyBook page1` is a
  usage error pointing at `kwik page add`. `kwik page list` is accepted as an
  explicit alias for the bare form.
- `book new` creates the book and its first pages; `page add` adds pages to a
  book, creating it if it does not exist.
- Listing exists for discoverability and for agents: it reports what is on disk
  and what `index.lua` names, so a caller never has to parse the Lua itself.
- Aliases: `book create` → `book new`.

## What gets created

`book new` creates the same book-level skeleton the Kwik editor's own
`create_book` does:

```text
assets/audios/{long,short,sync/{en,jp}}
assets/fonts
assets/images
assets/particles
assets/sprites
assets/thumbnails
assets/videos
assets/www
commands/
components/
models/
```

Each page gets:

```text
components/<page>/audios/{long,short,sync}
components/<page>/groups
components/<page>/layers
components/<page>/page
components/<page>/timers
components/<page>/variables
components/<page>/joints
assets/images/<page>/
commands/<page>/
models/<page>/
<page>.lua
components/<page>/layers/bg.lua      # the default layer
```

`index.lua` is always **merged**, never replaced: new pages are appended in order
and existing ones are left alone. A hand-written `index.lua` the parser cannot
read is refused (exit 3) rather than guessed at; `--force-index` regenerates it
destructively.

> Generated files are **byte-for-byte the scripts' output**, so a project
> scaffolded by the CLI is indistinguishable from one the editor scripts made.

## Pages list

`<pages>` accepts commas, whitespace, repeated `--pages`, and bare positionals:
`--pages a,b`, `--pages "a b"`, and `a b c` all mean the same list. Duplicates
are dropped and order preserved. With no pages at all, `page1` is used (script
parity).

**Book resolution** when no book is named: `--book` → `env.book` in
`Solar2D/main.lua` → the single directory under `Solar2D/App/` → exit 3 listing
the candidates.

There is no `--dst`: the project comes from the manifest like every other
command, and the CLI already knows `<project>/Solar2D`.

## Layers and classes

Two shapes for a page's `layers` entry:

- **no `--layer`** — the default layer: write the embedded `background` template
  (`kwik script which background`) to `components/<page>/layers/background.lua` and emit
  `layers = { { background={} } }` (`create_book` parity). `--no-layer` skips even
  that, for a bare skeleton.
- **`--layer <file.lua>`** — copy it to
  `components/<page>/layers/<layer>.lua`, where `<layer>` is the file's basename
  without `.lua`, and emit `layers = { { <layer> = {} } }` (no classes) or
  `layers = { { <layer> = { class = { "a", "b" } } } }` (with classes).

`--layer` is resolved as an absolute path, else against the project root, else
against `<project>/Solar2D` (the scripts' working directory). Whichever matched is
printed, so there is no ambiguity. `--src` is accepted as an alias for `--layer`.

`--class` is repeatable and comma-separated — the scripts support exactly one
class, so this is a strict superset. For each name `c`, the sibling
`<file-dir>/<layer>_c.lua` must exist; it is copied to
`components/<page>/layers/<layer>_c.lua`. A missing sibling is exit 3 naming the
exact expected path instead of a half-built page, and `--class` without `--layer`
is exit 1.

Substitutions inside class files: the scripts hardcode one project-specific
rewrite, which becomes a small explicit table:

- default: `emitter_gemini.lua` → `<page>.json` (parity with both scripts),
  applied only when that text is present, and named in the output;
- `--replace <from>=<to>` adds or overrides entries, and `{page}` in `<to>`
  expands to the page name — so the default is equivalent to
  `--replace emitter_gemini.lua={page}.json`;
- `--no-replace` disables substitution entirely, for layers that need none.

## Flags

```text
book new   <book> [<page>…]     page add   [<book>] [<page>…]
  --pages <a,b>   --layer <file.lua>   --src <file.lua>
  --class <a,b>   --no-layer           --replace <from>=<to>
  --no-replace    --force              --force-index
  --select        --dry-run            --json    --project <path>
```

- **`--select`** also points the Simulator at what was made by updating
  `env.book` (and `env.page`) in `Solar2D/main.lua`. It is opt-in because it
  edits a tracked file, and it is idempotent.
- **`--force`** overwrites an existing page's files. It never touches `index.lua`
  or `assets/model.lua`, and without it an existing page is reported and skipped.

## Known risks

A CLI edit to a scene's `class={ … }` list, or to `index.lua`, may be overwritten
by the next export or editor save. Everything the CLI writes here is something the
exporter or the Kwik editor also writes; the verified exception is
`<layer>_properties.lua`, which the exporter never touches.

## Adding more layers later

`page add` sets up a page and its first layers. To add a layer to a page that
already exists, use [`kwik layer add`]({{% relref "/kwik_CLI/layer_add" %}}), which
carries the same `--layer` / `--class` semantics and knows whether the new layer
is a shape or an image.

Similarly, `--command` records command **names** in the scene, and
[`kwik command`]({{% relref "/kwik_CLI/command_actions" %}}) adds, edits and
removes the code behind them afterwards.

## Next

- [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}})
- [Command actions]({{% relref "/kwik_CLI/command_actions" %}})
- [Running a project]({{% relref "/kwik_CLI/run" %}})
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}})
