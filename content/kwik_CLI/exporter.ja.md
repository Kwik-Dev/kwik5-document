---
title: "Photoshop exporter"
chapter: true
weight: 23
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik exporter` (SPEC.md §28), with the mailbox in
> `lua/lib/exporter.lua` and the host bindings in `host/exporter.go`.

**Kwik Exporter is a Photoshop UXP plugin.** UXP gives a plugin a WebSocket
*client*, `fetch` and `XHR` — and **no way to listen**: hosting an HTTP server
would need a C++ hybrid plugin. So the panel can only ever be a client, and the CLI
must initiate.

Making the panel an HTTP client of the CLI would cost a `network.domains` grant for
loopback, a port, a token, a discovery file, and it would inherit UXP's
version-dependent localhost behavior. **A directory costs none of that.**

The panel already holds `localFileSystem: "fullAccess"`, so the CLI **writes a
command file** and the panel **answers with a result file** — a mailbox.

> This is the same move as [`kwik interact`]({{% relref "/kwik_CLI/interact" %}})
> (where the Simulator hosts the endpoint), with the roles chosen by what each side
> is *physically able* to do.
>
> The wire contract is `PROTOCOL.md` in the **`kwik5-exporter`** repo — the plugin
> owns it, because the panel is the side with the hard constraint.

## Two layers, one verb catalog

| Layer | Between | Carrier |
|---|---|---|
| **Mailbox** (the transport) | CLI ⇄ panel | `<root>/.kwik/exporter/{outbox,inbox}/<id>.json` and `plugin.json` |
| **HTTP API** (optional) | user / agent / tool ⇄ CLI | `kwik exporter serve` on loopback |

Both speak the same verbs, the same command/result envelope and the same error codes,
so a verb means one thing whichever way it arrives.

### The mailbox

`kwik exporter …` writes `outbox/cmd-<hex>.json`; the panel polls (~250 ms–1 s),
runs the verb, writes `inbox/cmd-<hex>.result.json` and **deletes the command**.
Writes are temp-file + rename, so a partial file is never observed.

The panel also rewrites a `plugin.json` **heartbeat** on every poll:

> **"The extension is available" means that heartbeat is under 30 s old** — the panel
> does not exist until it is opened (`loadEvent: "use"`).

There is no daemon: any invocation can write a command and wait for its result
itself. A blocking command **removes its own command file on timeout**, so a late
panel cannot replay an export the user was already told had failed.

**Photoshop is optional.** The panel is the only thing that must be running, and the
CLI never requires Photoshop to be up — it reports it. `kwik exporter launch` starts
it, reusing the Simulator's resolution shape.

## Commands

```text
kwik exporter status [--json]
kwik exporter verbs  [--json]
kwik exporter ping   [--wait <s>]
kwik exporter run <verb> [--arg k=v ...] [--wait <s>] [--dry-run] [--json]
kwik exporter export <page>... [--images] [--code] [--thumbnails] [--all] [--wait <s>]
kwik exporter publish [--images] [--code] [--thumbnails] [--wait <s>]
kwik exporter code [--skip-scenes] [--wait <s>]
kwik exporter images [--selection-only] [--wait <s>]
kwik exporter result <id> [--json]
kwik exporter launch [--path <Photoshop.app>]      (a one-off: not remembered)
kwik exporter serve [--port <n>] [--json]
```

### Panel menus, by the name the panel gives them

```text
kwik exporter open <folder>            (Photoshop Files ▸ Open; a History entry is one)
kwik exporter history                  (the History tab)
kwik exporter project open <root>      (Settings ▸ Select Folder)
kwik exporter project show [root|book]
kwik exporter project new <dest> [--orientation <o>] [--book <b>] [--with-sample]
kwik exporter book select <path>       (Solar2D Project ▸ Select Book)
kwik exporter book new <name>          (Settings ▸ New Book)
```

These are **not new capability** — each is a thin alias onto a verb. Someone who
knows the panel should not have to learn verb names before the CLI is usable, and
someone who knows the verbs should not care that these exist. `open` covers a
History entry as well, because an entry *is* a psd folder path.

### `config` — `kwik.json`, the file that breaks the chicken-and-egg

Everything else here needs the panel **loaded and polling**. On a fresh Photoshop
that is circular: the panel opens on whatever folder its own picker last held, and
a script cannot click a picker. So the panel reads **`kwik.json`**, in its own UXP
data folder, at startup (and watches it every 2 s), and `config write` puts it there
before Photoshop is ever started:

```text
kwik exporter config                        the folders the panel will open
kwik exporter config write [--book <b>] [--psd <path>] [--root <path>]
kwik exporter config clear                  forget them
                       [--data-dir <PluginData> | --storage <UXP/PluginsStorage>] [--json]
```

```bash
$K exporter config write           # this project → every panel folder found
# start Photoshop, open Window ▸ Extensions ▸ Kwik Exporter
```

The file (schema owner: `kwik5-exporter/src/exporter/protocol.ts`, `parseConfig`)
is

```json
{ "version": 1, "updatedAt": "…", "root": "…", "psdFolder": "…", "book": "…", "bookFolder": "…" }
```

**`root` is the only required field** — the panel derives the two folders from it —
and a path must be **absolute**, because UXP would resolve a relative one against
Photoshop's working directory. `config write` records what the project can answer
(`--book`, then the manifest, then `env.book` in `main.lua`, then the only book on
disk) and leaves a folder empty rather than guessing it.

> Not to be confused with `kwikconfig.json`, the **per-psd-folder** file the panel
> itself maintains (the psd list, the ignored psds, the output path). `kwik.json`
> says *which* folders to open; `kwikconfig.json` is what lives inside one.

The folder cannot be computed, only found: UXP stores plugin data at

```text
<PluginsStorage>/<HOST>/<app version>/<channel>/<plugin id>/PluginData
# macOS    ~/Library/Application Support/Adobe/UXP/PluginsStorage
# Windows  %APPDATA%\Adobe\UXP\PluginsStorage
# WSL      the Windows one, above, seen through /mnt/c
```

keyed by Photoshop version and install channel (`External` = Creative Cloud,
`Developer` = UDT, `Internal` = Adobe's own). A machine can carry several, so the
CLI searches and writes **every one that exists** — whichever Photoshop the user
starts, the panel sees the file. `--storage` replaces the search root (an unusual
install; also how the specs stay off the real tree), `--data-dir` names the
`PluginData` folder outright. A tree with no version at all is **exit 12** with the
hint to open the panel once, because guessing a version would only hide that.

### On Windows, the panel is on the other side of WSL

Photoshop is a Windows program, so on Windows the CLI is too — the Linux build
inside WSL drives the Windows Photoshop (this page assumes that; the environment
spec is [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}})). Three things
resolve across the boundary rather than inside the distro:

| | How |
|---|---|
| which Photoshop | the Windows installs under `/mnt/c/Program Files/Adobe/Adobe Photoshop */Photoshop.exe`, newest first |
| whether it is running | Windows' `tasklist`, because `pgrep` cannot see it and *did* match a WSL command line that merely mentioned Photoshop |
| where the panel data is | `%APPDATA%` asked from `cmd.exe`, then converted with `wslpath`. Neither the variable nor the profile name is available inside the distro |

The mailbox itself needs none of this: it is a directory in the project, and
`/mnt/c` projects are one tree to both sides. `kwik exporter launch` starts the
Windows Photoshop through interop (from the drive root, so it does not inherit a
UNC working directory it cannot use).

Two properties, because they are the difference between a handshake and a foot-gun:

- **an explicit write wins where it can derive a value, and narrowing is refused**
  — a field the project cannot answer keeps whatever the panel recorded, and a key
  an outside writer added is carried through (the panel preserves unknown keys, so
  the CLI must too);
- **`--storage` / `--data-dir` replace the search rather than extending it**, so a
  mistyped path cannot make the command write into the user's real Photoshop
  storage.

**`run` is the general door:** any verb in the catalog with `--arg k=v`, so a new
panel capability needs no CLI release. The named subcommands are the ones worth
typing — `export` / `publish` / `code` / `images` are `export.selections`,
`export.code` and `export.images` with their arguments filled in.

`run` checks the catalog's own **required** arguments before writing anything, so a
missing `--arg` is a usage error here rather than a plugin rejection later.

### `--wait`

- **`--wait 0` is fire-and-forget**: the command is written with a real horizon and
  the CLI returns at once, so the panel does not have to be open yet.
  `kwik exporter result <id>` reads the answer later.
- Every other value **blocks**.
- A supplied-but-invalid `--wait` is a usage error rather than a silent fallback to
  the default.

### `export`, `publish`, `code`, `images`

```bash
$K exporter export page1 page2 --images --code
$K exporter export --all --thumbnails
$K exporter publish --images --code --thumbnails
$K exporter code --skip-scenes
$K exporter images --selection-only
```

`export` needs page names **or** `--all`, and at least one of
`--images` / `--code` / `--thumbnails`: the CLI does not guess what a Publish click
meant, because the panel's own popup does not default either.

`--all` is how a client reaches psd files it was never told about — the panel
publishes every selection it holds.

`--thumbnails` is the third export target alongside images and code: it asks the
panel to save each page PSD as a **full-page PNG** under
`Solar2D/App/<book>/assets/thumbnails/<psd name>.png` — the images the runtime
navigation strip reads. The file name is the PSD's, so the PSD must be named after the
scene in `App/<book>/index.lua`; nothing renames it. See
[Navigation thumbnails]({{% relref "/essentials/navigation_thumbnails" %}}).

It does **not** touch the previews in the panel's own Photoshop Files list (see
[PSD thumbnails](#psd-thumbnails-in-the-panel) below) — those come from the PSD's
embedded thumbnail or from `psd_thumbnails.py`, and are never written to
`assets/thumbnails/`.

### PSD thumbnails in the panel

Every row in the **Photoshop Files** list carries a preview, so a book reads as a
strip of pages rather than a list of file names. Two sources, in this order:

1. **the preview Photoshop embeds in the `.psd`** — free for any file Photoshop
   itself saved (resource id 1036 / 1057, parsed in `psdThumbnail.ts`);
2. **a preview *next to* the page** — what a pipeline-generated PSD has:
   `kwik script run psd_thumbnails` writes `<page>/thumbnail.png`, and the plate under
   `<page>/art/` (`bg-large.png`, then `bg.png`) is the last resort. PSDs written
   by `create_layered_psd.py` carry only an ICC profile, so without this every row
   in a generated book would be a placeholder.

Two engineering notes worth knowing when a preview does not appear:

- a `.psd` is 20 MB+ and UXP's `File.read` has **no offset/length option**, so the
  whole file is read even though the thumbnail sits in the first few kilobytes.
  Loading is therefore **sequential and cached by `(path, size, mtime)`** — ten
  rows cost ten reads once, not ten reads per render. Files over 128 MB are not
  read at all (the sibling previews are, since they are small);
- the URL is `URL.createObjectURL` on the in-memory bytes, so no temp file is
  written and nothing needs cleaning up.

The cache is keyed by mtime, so after a publish the panel bumps a version tick and
re-reads only what actually changed on disk — which is why `--thumbnails` is a
separate target rather than something `--images` implies.

### `status`

`status` reports the **three independent prerequisites separately**:

- Photoshop up
- panel polling
- mailbox depth

Collapsing them into one boolean is what makes "it did not work" unhelpful. `--json`
is the machine-readable form of the same document.

### `serve`

`serve` runs the HTTP API for tools and agents. Its events (`listen`, `request`,
`enqueue`, `answered`, `stopped`) are printed by Lua, since the Go host owns the
server but Lua owns the CLI's output; `--json` emits them as **NDJSON**.

## Verbs

`kwik exporter verbs` lists the catalog. The verbs are grouped by area:

| Area | Verbs |
|---|---|
| **liveness** | `ping` |
| **project** | `project.status`, `project.open`, `project.new`, `project.show` |
| **book** | `book.new`, `book.select` |
| **psd** | `psd.scan` |
| **history** | `history.list`, `history.clear` |
| **export** | `export.selections`, `export.code`, `export.images`, `export.scenesIndex` |
| **layers** | `validate.layers` |
| **groups** | `groups.list`, `groups.unmerge`, `groups.cancel` |
| **tools** | `safeArea.create` |
| **simulator** | `simulator.load` |

Each verb declares its `args` (with `type`, `required` and `advisory`), the `data` a
result may carry, the **panel control** it corresponds to, and a summary. The catalog
is handed to the HTTP layer verbatim, so `GET /exporter/verbs` and the CLI describe the
same thing.

## Exit codes

SPEC §13, **extended**:

| Outcome | Exit |
|---|---|
| `status:"done"` | 0 |
| the panel rejected or failed the verb | 3 |
| the panel is not polling, or did not answer in `--wait` | **12** |
| Photoshop not found | **11** |
| a protocol mismatch between panel and CLI | 12, with the update hint |
| `config write` outside a kwik project | 9 |
| no panel data folder to write `kwik.json` into | 12 |

`require_panel` refuses **before** writing a command, so a refusal never leaves work
in the mailbox for a panel that turns up later. It checks the **protocol first**: a
mismatch is reported as a mismatch rather than as a vague "not connected".

## Host primitives

| Lua | Behavior |
|---|---|
| `kwik.exporter.paths(root)` | the mailbox layout, so the two sides cannot drift |
| `kwik.exporter.heartbeat(root)` | `plugin.json` plus derived `fresh` / `age_s`; `nil, err` when absent |
| `kwik.exporter.queue(root)` | `{outbox, inbox, stale, ids}` counts for `status` |
| `kwik.exporter.run(root, verb, args, timeout_s)` | write, wait, consume; a timeout is a **result**, not an error |
| `kwik.exporter.take_result(root, id)` | read-and-reap a result for a fire-and-forget command |
| `kwik.exporter.sweep(root)` | drop past-deadline commands and long-unread results |
| `kwik.exporter.serve_start` / `serve_wait` / `serve_stop` | the HTTP API; `serve_wait` drains events, so the HTTP goroutine never calls into Lua |
| `kwik.photoshop_candidates()` | platform defaults, newest first |
| `kwik.app_running(name)` | `pgrep` / `tasklist` |

## Getting the panel

The panel itself is the **`.ccx`** — `kwik new` downloads it into `UXP/` for you to
double-click, and `kwik update --exporter` refreshes it. See
[Creating a project]({{% relref "/kwik_CLI/new" %}}).

For what the panel *is*, and the workflow it drives, see
[Kwik Exporter]({{% relref "/kwik_exporter/" %}}).

## Testing without Photoshop

A test **plays the panel with plain file I/O**, which is exactly what the contract
specifies — so a passing test means the CLI speaks the documented protocol rather
than speaking to one stub.

## Next

- [Kwik Exporter]({{% relref "/kwik_exporter/" %}}) — the plugin the panel runs
- [Creating a project]({{% relref "/kwik_CLI/new" %}}) — where the `.ccx` comes from
- [Commands]({{% relref "/kwik_CLI/commands" %}}) — the full command surface
