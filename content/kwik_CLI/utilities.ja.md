---
title: "Utilities"
chapter: true
weight: 18
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik install`, `kwik font` and `kwik psd` (SPEC.md §27),
> with the detail in `docs/UTILITIES.md`.

Three commands that replace three scripts which used to ship in the
`Kwik-Dev/kwik5-project-template`:

| Old script | Command |
|---|---|
| `update_kwik.sh` / `.bat` | **`kwik install`** — retired |
| `fetch_google_fonts.sh` | `kwik font` |
| `create_layered_psd.py` | `kwik psd` |
| `BookServer/compress_assets/main.lua` (a Solar2D app) | **`kwik bookserver pack`** |

The work is the bundled script `pack_assets.py`; `kwik bookserver pack` is the front door to it, so
the step reads as part of the store pipeline rather than as "run a script":

```bash
kwik bookserver pack bookFree bookOne            # no names: every app with an assets/ folder
kwik bookserver pack bookOne --server /tmp/shop --json
```

It walks `Solar2D/App/<book>/assets/` and writes `bookshop/<book>/assets.json`,
`bookshop/<book>/<assetDir>/<page>.zip` (each archive rooted at `<page>/`, which is where the runtime
expects it) and `bookshop/<book>/bg.png`, the online thumbnail — the tree the store fetches, with the
`date` and `size` per archive that tell an installed copy an update is available. The template's
Solar2D app did the same job by shelling out to a generated `.command`, so it needed the Simulator;
this needs `python3` and nothing else. There is no packer in a project any more — not in the samples,
and not in the template.

> **The `update_kwik` scripts are gone.** Module installation is now **native to the
> CLI**: `kwik install` resolves the release, verifies the asset's sha256, extracts
> to a temporary tree, swaps `lua_modules/kwiksher`, copies the release's other
> `lua_modules`, and installs the Simulator skins.
>
> There is **no script path**. Passing `--installer` is a **usage error**, not a
> silently ignored flag — an invocation that once selected a different installer
> must not look like it worked.

## `kwik install`

```text
kwik install [path] [--tag <tag>] [--plugin <file.tgz>] [--no-modules] [--no-skins]
                    [--yes] [--force] [--dry-run] [--json]
```

Installing writes into the project **and** into the machine-global Skins directory,
so the command **asks for approval first** and the default answer is **no**.

0. **Ask for approval.** The prompt names the release, the digest prefix, the target
   `lua_modules` and the skins directory. `--yes` accepts non-interactively;
   `--dry-run` never prompts; a stdin that cannot answer proceeds and says so.
1. **Resolve the release.** `--tag` pins it, otherwise the **newest release that
   publishes the plugin tarball** (walking the releases, not `latest`). None → **5**.
2. **Download** the asset to a temp file, verifying its digest as `sha256` → **4** on
   mismatch.
3. **Extract to a temporary tree**, then replace `Solar2D/lua_modules/kwiksher` — the
   only atomic step; a failed extraction leaves the old tree intact.
4. **Copy** the release's other `lua_modules` (everything except `kwiksher`), unless
   `--no-modules`.
5. **Install the skins** into the Simulator skins directory, unless `--no-skins`.
6. **Record** `plugin.tag`, `plugin.digest` and `plugin.installedAt` in the manifest.

```bash
$K install --dry-run           # show the plan, prompt nothing, write nothing
$K install --yes               # accept the prompt non-interactively
$K install --tag 20260601-1200 # pin a release
$K install --plugin ./kwik5-plugin.tgz
```

`--plugin <file.tgz>` installs a local tarball and skips the download, for offline or
development use. `--force` reinstalls even when the tag matches.

`kwik new` step 5 and `kwik update` do the same work in their own context: `new`
**does not prompt** (creating the project *is* the request), and `kwik update` gains
`--tag`, `--force` and `--no-skins` from this command.

> **One caveat:** the `lua_modules` copy is **additive** — a module removed upstream
> lingers, where the old shell script pruned it. Only the plugin-tree swap is atomic.

## `kwik font`

```text
kwik font [list] [--json]                       # the pinned catalog
kwik font fetch [--font <name>]… [--target <dir>] [--force] [--dry-run] [--json]
```

The catalog keeps the old script's **exact file names** — `Roboto-Regular.ttf`,
`Roboto-Bold.ttf`, `Roboto-Italic.ttf`, `Roboto-Medium.ttf`,
`NotoSansJP-{Regular,Bold,Medium}.ttf` — plus a URL and a `sha256` for each.
`--font` selects the file stem (`Roboto-Regular`) and is repeatable.

- `fetch` downloads with sha256 verification; a file already matching is reported as
  **`skipped`**, so a second run changes nothing.
- The default target is `Solar2D/App/<book>/assets/fonts` when a book resolves, else
  `Solar2D/fonts` (script parity, with a warning).
- **`list` works offline** and needs no project.

```bash
$K font                                              # the catalog
$K font fetch --font Roboto-Regular --font NotoSansJP-Regular
```

## `kwik psd`

```text
kwik psd [new] <config.yaml> [--out <scene.psd>] [--layers-dir <dir>]
                    [--size WxH] [--script <path>] [--dry-run] [--json]
kwik psd check <config.yaml> [--json]
```

- **`check` is native** — no Python. It reads the YAML scene spec, validates it,
  resolves the canvas from the project's `build.settings` orientation (default
  **1920 × 1280** landscape / **1280 × 1920** portrait — not the old script's
  1920 × 1080), and reports each layer's bounds, flagging out-of-bounds ones.
- **`new` runs the Python toolchain** (`psd-tools` / `Pillow` / `PyYAML`) on the
  **CLI-bundled** copy of the script; `--script <path>` overrides it. It writes
  `scene.psd` plus one PNG per layer.

**Wrapping, not reimplementing, is deliberate:** authoring a layered PSD needs a PSD
writer and a text rasterizer, which would expand the thin Go host. `kwik psd` wraps
`python3` the way `kwik record` wraps `ffmpeg`, and `doctor` checks the tool.

A missing interpreter or dependency is a **diagnosed** failure. A Python error is exit
8; a bad config is 1 or 3.

## `kwik icon`

```text
kwik icon [list]
kwik icon new <source.png> [--out <dir>] [--target …] [--fit …] [--padding %] [--dry-run] [--json]
kwik icon render <dir|psd>      # re-cut every image from the edited PSD
kwik icon check <dir>           # sizes + the iOS no-alpha rule (exit 3)
kwik icon install <dir>         # copy into Solar2D/ (Images.xcassets, AndroidResources/res, …)
```

SPEC.md §29 and `docs/ICONS.md` in `kwik5-CLI`. It turns one square artwork into the layered
`icon.psd`, every icon image for iOS / Android / launch / splash / desktop, and installs them.
`check` is native (no Python); `new`/`render` need `pillow`, `numpy` and `psd-tools`. The PSD's reserved layer names (`background`, `icon`,
`foreground`, `splash`) make it the source of truth, so `render` always agrees with Photoshop.
See [App Icon Launch/Splash image]({{% relref "/essentials/app_icon_launch_splash" %}}) for the
size tables it automates, and [Commands]({{% relref "/kwik_CLI/commands" %}}) for the flags.

## Errors and flags

§13's taxonomy, unchanged:

| Code | Meaning |
|---|---|
| 1 | usage (including the removed `--installer`) |
| 3 | conflict (target exists without `--force`) |
| 4 | network / API / **checksum mismatch** |
| 5 | no usable release asset |
| 8 | install / tool failure |
| 9 | not a project |

All three take `--dry-run` and `--json`; `--force` where they overwrite; `kwik install`
takes `--yes` for the approval prompt. Every external download is **pinned and
sha256-verified** — a mismatch is exit 4, never a silent file.

## The editor command

The repo also ships **`kwik editor`** (documented in `docs/EDITOR.md`), which drives
the editor controller: one `noun [verb]` command against the running Simulator, or
`--headless` for a JSONL session. It is implemented (`lua/commands/editor.lua`) but
sits outside the SPEC sections covered here.

## Next

- [Installing kwik]({{% relref "/kwik_CLI/install" %}}) — getting the binary itself
- [Creating a project]({{% relref "/kwik_CLI/new" %}}) — now calls `kwik install`
- [Running a project]({{% relref "/kwik_CLI/run" %}}) — `kwik update`
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes
