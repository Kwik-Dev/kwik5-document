---
title: "Asset library"
chapter: true
weight: 15
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik asset list|show|check|link|unlink|sync|html`
> (SPEC.md §23, §23.12), plus the `--asset` shortcut on `layer add` / `layer set`.

`kwik asset` gives the CLI the console equivalent of the editor's **asset
editor**, and makes the `audio`, `video`, `particles`, `sprite`, `web` and `sync`
classes point at a real file in `<book>/assets/` **and** record that use in
`<book>/assets/model.lua`.

**The gap this closes.** Today `kwik layer add --class video` renders a class file
whose `properties.url` is the plugin default's placeholder, and nothing tells the
runtime which video file it plays; nor does anything write `assets/model.lua`. A
user has to edit the class file and `model.lua` by hand after every `layer add`.

```text
kwik asset [list] [<book>] [<folder>]           list the files under <book>/assets
        [--page <p>]                            only images/<page>/ (or the page's audio)
        [--linked] [--orphans]                  annotate with / filter by model.lua links
        [--json] [--project <path>]

kwik asset show [<book>] [<folder>]             print model.lua: entries, paths, links
kwik asset check [<book>]                       report broken links and inconsistencies (exit 3)
kwik asset link <asset> [<layer>] --class <c>   set an asset on a layer (or a page, for audio)
kwik asset unlink <asset> [<layer>] --class <c> drop a link (and, with <layer>, the class reference)
kwik asset sync [<book>]                        reconcile model.lua with the code and the files
kwik asset html [<book>]                        write <book>/DESIGN-BOOK-ASSET.html
        [--out <path>]                          output path (default <book>/DESIGN-BOOK-ASSET.html)
        [--no-durations] [--json] [--project <path>]
```

Aliases: `ls` → `list`, `use` → `link`, `doctor` → `check`, `page`/`report` → `html`.
`--folder <name>` is the long form of the `<folder>` positional.

## `model.lua` is the asset model

The file is `Solar2D/App/<book>/assets/model.lua`. `path` is the folder under
`assets/` — the file is `assets/<path>/<name>` — and `links` is the page/layer map:

```lua
local M = {
  audios = {}, sprites = {},
  videos = {
    { name = "kwikplanet.mp4",  path = "videos",         links = {} },
    { name = "logo_393645.mp4", path = "videos/myvideo", links = {} },
  },
}
return M
```

```lua
links = { { page = "video", layers = { "rect_0" } } }
```

**One asset per layer per class**, per page. `link` enforces it by removing the
layer from every other entry of the same section.

## Which class names which asset

The property differs per class:

| Class | Property ← asset | Example |
|---|---|---|
| `video` | `properties.url` | `videos/kwikplanet.mp4` |
| `video_png` | `properties.url` — the **folder** key, no extension | `url = "videos/my_png_seq"` |
| `particles` | `properties.filename` (the **emitter**, not the texture) | `particles/air_stars.json` |
| `sprite` | `properties.filename` **and** `properties.sheetInfo` | `sprites/uma.png` / `sprites/uma.lua` |
| `web` | `properties.url` (with `isLocal`), subpaths kept | `pages/app/index.html` |
| `audio` | `properties.filename` **and** `properties.folder` | `Crickets.wav` + `short` |
| `sync` | `audioProps.filename` **and** `textProps.sentenceDir` | `sync/alphabet.mp3` / `sync/alphabet` |

A real video link is a layer plus one class file:

```lua
-- App/replacement/components/video/layers/rect_0_video.lua
properties = {
  target   = "rect_0",
  url      = "videos/kwikplanet.mp4",   -- <path>/<name> under assets/
  isLocal  = "true", autoPlay = "true", loop = "true", rewind = "true",
},
```

## `list`, `show` and `check`

- **`list`** is the console asset table. It scans `<book>/assets/` the way the
  editor does, and prints one section per folder — `audios` split into
  short/long/sync, `images` grouped by page, and a `videos/<dir>/` that holds no
  file of its own listed as a **folder asset** (a `video_png` sequence).
  `--linked` also prints each file's links as `<page>/<layer>`; `--orphans` prints
  only the files with none. It reads no Lua, so it works on a book with no
  `model.lua`. Every run re-scans — there is no cache.
- **`show`** reads `model.lua` as Lua and prints each section's entries with
  `name`, `path`, whether the file/folder is there, and its links. It never writes.
- **`check`** is the read-only health report. It writes nothing and exits 3 when
  anything is found:

  | Finding | Test |
  |---|---|
  | `broken` | an entry's file/folder is not under `assets/` |
  | `dangling` | a link names a page (or layer) the project does not have |
  | `unlinked` | a class file names a key with no `model.lua` entry |
  | `stale` | an entry/link nothing in the code references |
  | `duplicate` | two entries with the same key, or a layer in two entries of one section |
  | `bad-entry` | empty `name`, empty page, `@2x`/`@4x` as the only file, a `video_png` entry that is not a folder, a `web` entry not under `assets/www/` |

## `link` — choose a file, set it on a layer

`kwik asset link <asset> <layer> --class video --book <book> --pages <pages>` is
the console version of the editor's flow — select a layer, open the asset table,
choose a file, save:

1. resolve the asset and the pages;
2. require the layer in each page's scene (exit 3 otherwise);
3. write `components/<page>/layers/<layer>_<class>.lua`:
   - **generated** from the plugin's defaults plus the class template, exactly like
     `layer add --class`, with the asset property filled in and any `key=value`
     applied; or
   - **edited in place** when the file exists — `layer set`'s textual rule, so
     comments, ordering and every other key survive a re-link;
4. add `<class>` to the layer's `class={ … }` in the scene, unless `--no-attach`;
5. update `<book>/assets/model.lua`: find-or-create the entry in the class's
   section, set its `path`, and add `<page>/<layer>` to its `links` — removing
   `<layer>` from any **other** entry of that section on that page first.

**Asset resolution** tries, in order: an absolute path under the project; a path
relative to the book's `assets/` (`videos/kwikplanet.mp4`); a bare filename
searched across every folder. A bare name matching more than one file is **exit 3
listing the candidates**; a name matching nothing is exit 3 naming the folders
searched — unless `--copy` is given, in which case the file is copied into
`<book>/assets/<folder>/`.

### `--class audio` has no layer

```bash
$K asset link Thunder.wav --class audio --type short --page page1
```

This writes `components/<page>/audios/short/Thunder.lua`, the paired
`models/<page>/audios/short/Thunder.json`, and appends `Thunder` to the scene's
`components.audios.short`. In `model.lua`, `audios` gets the entry with a
`{ page = "page1" }` link (no `layers`).

`--type` defaults to `short`; `long` and `sync` are the other subclasses.
`--page` is **required** (there is no layer to infer it from), and passing
`<layer>` is exit 1.

Audio is page-level, not layer-level. The `sync` **class** is the exception — it
has a layer form and a `syncs` model section, and takes `<layer>`, not
`--class audio --type sync`.

`--copy` is the one place the CLI writes pixels or audio, and only when asked; it
never overwrites an existing file without `--force`.

## `unlink` and `sync`

- **`unlink <asset>`** removes the page/layer link from the entry, and with an
  explicit `<layer>` and `--class` also clears the class file's asset property —
  leaving the class attached and its other properties alone. It is the inverse of
  `link`, not `layer remove`. **The media file itself is never deleted**: it may be
  shared by several pages and books.
- **`sync`** makes `model.lua` trustworthy after a hand edit, an export or a
  merge. It reads every page's scene and each layer's class files, extracts the
  asset each class names, plus each page's `components.audios[<type>]` list, and
  compares that against `model.lua`:

  | Report | Meaning | Action |
  |---|---|---|
  | `linked` | named in both | none |
  | `missing` | a class names an asset `model.lua` does not have | add the entry and link |
  | `broken` | an entry names a file that is not under `assets/` | report; exit 3, or `--prune` drops it |
  | `stale` | an entry or link nothing in the code references | report; `--prune` drops it |

  Without `--prune`, `sync` adds only and prints what it would drop. It never
  reorders entries or invents a section: the file is merged textually, and a
  `model.lua` that cannot be parsed is exit 3 with the line to fix.

## `html` — the whole `assets/` tree as one page

`kwik asset html [<book>]` writes `<book>/DESIGN-BOOK-ASSET.html`: every file under
`<book>/assets/`, grouped the way a reviewer reads it, carrying the three facts
`ls` cannot show — **pixel size** (a sheet that is not 1280×960 is a build defect),
**unique colors** (a PNG with one color is a failed render, not art) and
**duration** (`ffprobe`; a 0.2 s ambience is not a 20 s loop).

```bash
$K asset html --book biscuit_design
# /…/Solar2D/App/biscuit_design/DESIGN-BOOK-ASSET.html
# 104 files · 32.7 MB · 79 images, 1 video, 9 audio, 15 sidecars
# 13 page folders hold no images
```

The sections are fixed, in this order:

| Section | What it shows |
|---|---|
| **Summary** | files, total size, and the counts by kind |
| **Spritesheets** | each sheet with `width × height`, bytes and color count — the one row a wrong-size sheet fails on |
| **Video** | a player per file with the `ffprobe` duration, then `design_seq/` PNG frames counted separately |
| **Audio** | a table of duration / size / player, one row per file |
| **Thumbnails**, **Shared images** | the `thumbnails/` and `images/shared/` folders, since neither belongs to a page |
| **Page images** | one block per page folder, plus a warning naming every page folder that holds **no** images at all (normal for a shape-only or text-only page) |
| **Sidecars** | every `.lua` / `.json` / `.yaml` / `.md5` / … file with its size |

A PNG with a single color gets a **red border** — almost always a failed render.
Paths in the page are relative (`assets/…`), so it opens straight from the file
system with no server; images are `loading="lazy"` and nothing is base64-embedded,
because the tree is tens of megabytes and an embedded copy would be stale after the
next build.

Flags:

- `--out <path>` — write somewhere other than `<book>/DESIGN-BOOK-ASSET.html`.
- `--no-durations` — skip the `ffprobe` pass, and the page says durations are
  omitted. The same happens automatically when `ffprobe` is not on `PATH` (the
  command warns about it).
- `--json` — print the report instead of the summary line: `book`, `out`, `files`,
  `bytes`, `counts{image,video,audio,sidecar,other}`, `pages`, `empty_pages`,
  `ffprobe`. The HTML is still written — `--json` changes what is printed, not what
  is produced.

The page is built by `lib.asset_html.build()`, which does no printing, so the editor
can call the same function later. Two host primitives were added for it and are
usable on their own: `kwik.image.info(path)` (width, height, format, color count —
Go's decoders, because Lua 5.1 cannot decode a multi-megapixel PNG) and
`kwik.fs.stat(path)` (bytes / is-dir / mtime, so a report can size a tree without
reading it). Probing an external tool is `lib.shell.which(name)`, **not**
`shell.available`: the latter runs `<name> --version`, which `ffmpeg` and `ffprobe`
reject, so it reports a false negative.

**Exit codes:** 3 for a book with no `assets/`, an unknown book, or an output path
that cannot be written; 9 when the directory is not a project.

## The editor is not a co-writer

The editor's `renderAssets` re-renders `assets/model.lua` whole from a template
that carries **only `videos`**, and only when a `video`/`sprite`/`particles`/`audio`
class is published. So unless the editor is told to leave the file alone, a CLI or
hand edit can be lost, and non-`videos` sections are not preserved.

**The agreed fix is editor-side**: a setting (`env.props.assetModelWrite = false`)
makes the editor stop writing `model.lua` entirely, and `link`/`sync` are then
stable. Until that flag ships, `kwik asset` warns when a Simulator for the book is
reachable with the write enabled, and `check` flags a `model.lua` written in the
editor's old shape as `bad-entry` rather than silently repairing it.

`sync` is the repair, `check` the report, and both say so.

## Rules

- **One asset per layer per class**, per page. `link` enforces it; `sync` reports
  a violation rather than picking a winner.
- **Assets are never deleted.** `kwik asset` has no `remove` verb: a file under
  `assets/` may be shared or expensive to regenerate, and `unlink` already stops
  referencing it.
- **The editor's old shapes are reported, not silently rewritten** — `name = ""`,
  a `path` stripped of its kind folder, a link with an empty `layers` list.
- `--dry-run` prints every file it would write and every entry it would add or
  drop, and writes nothing. `link`/`unlink`/`sync` are **all-or-nothing** across
  the selected pages and `model.lua` — if `model.lua` cannot be updated, no class
  file is written.
- **Exit codes:** 9 not a project; 3 conflicts (unknown class, missing layer,
  missing or ambiguous asset, unparseable `model.lua`, a `broken` entry under
  `sync`); 1 usage (`--class` missing, `<layer>` given to an audio link).

## The `--asset` shortcut

The common case is not a separate ritual — `--asset` on `layer add` / `layer set`:

```bash
$K layer add rect_0 --class video --asset kwikplanet.mp4  --book MyBook --pages video
$K layer set rect_0 --class video --asset logo_393645.mp4 --book MyBook --pages video
```

- `layer add … --class video --asset <file>` renders the class file **with** the
  asset property and writes the `model.lua` link in one pass. It needs `--class`
  and is exit 1 without one.
- `layer set … --class video --asset <file>` is the re-point: it edits the
  existing class file's property and moves the link — "choose a different video
  for this layer" in the editor. Other `key=value` pairs may accompany it.
- `--asset` is not accepted with `--image` (whose pixels are resolved by
  `assets/images/<page>/`) or for a shape; a `--class` that names no asset warns
  and ignores it.

## Next

- [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}) — classes, templates and dummy assets
- [Layer properties]({{% relref "/kwik_CLI/props" %}}) — where a class's properties live
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes
