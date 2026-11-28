---
title: "Building a repository by hand"
weight: 10
---


Not every repository produces a binary, and two of them produce nothing at all — their "build" is the
test that proves the tree still parses. The order below is the dependency order: the exporter reads a
`kwik5-project-template` checkout, and the plugin tarball is packed by `kwik5-plugin_build`.

## What each tree needs

| repository | toolchain | the command that proves it |
|---|---|---|
| `kwik5-CLI` | Go 1.26+, `git`, `curl` | `make check` |
| `kwik5-plugin` | nothing — Lua source | `./build.sh --no-upload` in `kwik5-plugin_build` |
| `kwik5-exporter` | bun, Node 20 (for webpack) | `bun run build && bun run test:exporter` |
| `kwik5-project-template` | nothing | `git clone` it and read the tree |
| `kwik5-document` | Hugo 0.166 **extended** | `hugo` + `python3 scripts/check-docs.py` |
| `kwik5-guides` | Hugo 0.166 **extended** | `cd guides && hugo` |
| `kwik5-sample-books` | nothing (`.psd` + generated Lua) | open a book in the Simulator |
| `kwik5-plugin_build` | bash, the committed `bin/luac` | `./build.sh --no-upload` |

Clone them side by side — the exporter's two copy scripts default to `~/GitHub/kwik5-project-template`,
and the packer defaults to `lua/plugin` beside its own checkout. Every path has an environment variable
or an argument that overrides it.

## `kwik5-CLI`

```bash
cd kwik5-CLI
go build -o kwik ./cmd/kwik     # also compiles the //go:embed all:lua tree

make check                      # the bar: build, gofmt, go test, then every spec
./kwik test                     # the same specs, with the reference-gated ones skipped
```

`make check` is four targets — `build`, `fmt-check` (`gofmt -l`, a dirty list is a failure), `go-test`,
`specs`. `specs` runs `./kwik test test/internal/`. Some specs need a sibling
`~/GitHub/kwik5-sample-books` checkout; they skip when it is absent, which is what happens in CI.

A released binary, without a toolchain:

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
```

## `kwik5-plugin` — through its packer

The plugin repository has no build of its own; it is Lua that a Simulator loads. The tarball is built
by `kwik5-plugin_build`, which expects the source at `lua/plugin` (a symlink to the plugin checkout
locally):

```bash
cd kwik5-plugin_build
ls -l lua/plugin                # → your kwik5-plugin checkout
./build.sh --no-upload
ls -l kwik5-plugin.tgz
```

`build.sh` copies `lua/plugin` and `metadata.json` into `build/plugins/2017.3032/lua/lua_51/`, compiles
every `.lua` with the committed `bin/luac -s`, and tars `kwik.lua metadata.lua kwik` — plus `resources/`
and `version.txt` when they exist. Three details are load-bearing:

- **`lua/plugin/**/template/` is skipped**, because `luac` cannot parse the lustache `{{ }}` syntax in
  it. A release that compiled those files would ship a broken template.
- **`bin/luac` is a Mach-O x86_64 binary.** On an arm64 Mac it runs under Rosetta; the same directory
  ships `bin/luac.exe`, which is why the release workflow runs on Windows.
- **`--no-upload` matters.** Without it the script POSTs the tarball onto the latest
  `kwik5-project-template` release with a personal token from `.env`. CI never uses that path; it
  uses `--no-upload` and publishes the tarball itself.

`version.txt` is the tarball's own identity — `version=` plus the `requires.cli=` floor. The committed
value is `0.0.0-dev`; the release workflow overwrites the line with the tag it publishes under.

## `kwik5-exporter`

`plugin/kwik/base-proj/` is **generated and gitignored** (about 67 MiB, 658 files). A fresh clone must
run the two copy scripts before anything else:

```bash
cd kwik5-exporter
bun install                 # postinstall runs patch-package — patches/react-uxp-spectrum+0.1.10.patch
./copy_photoshop.sh         # template Photoshop/{book,icon} → plugin/kwik/base-proj/Photoshop
./copy_solar2d.sh           # template Solar2D/* + the resource template → plugin/kwik/base-proj/Solar2D
bun run build               # prebuild checks base-proj exists, then webpack → dist/
bun run test:exporter       # the headless protocol tests
```

The copy scripts read a sibling checkout of `kwik5-project-template` (`~/GitHub/kwik5-project-template`
by default). Override with `KWIK5_TEMPLATE_DIR`, `KWIK5_TEMPLATE_SOLAR2D` or
`KWIK5_TEMPLATE_RESOURCE_DIR`. If `base-proj/` is missing, `bun run build` stops in
`scripts/check-base-proj.mjs` — running `webpack` directly would ship a bundle that installs fine and
then fails the first `kwik new`.

To try the panel, load `dist/manifest.json` with the Adobe UXP Developer Tool (**Add Plugin → Load**),
then **Plugins ▸ Kwik Exporter**. To see what a user gets, use UDT's **Package** action. There is no
packer in the repository, and the `com.kwiksher.kwik5.exporter_PS.ccx` sitting in the checkout root
predates `src/exporter/` — do not install that one.

## `kwik5-document` — this manual

```bash
hugo server                     # → http://localhost:1313/
hugo --minify                   # → public/
python3 scripts/check-docs.py   # tables that render as pipes, and links that go nowhere
```

The theme is a Hugo module pinned in `go.mod`, so `hugo` resolves it during the build; the first build
needs the network, later ones do not. Never rewrite URLs after the build — Relearn's search index, asset
fingerprints and previous/next navigation all derive from `baseURL`, which is passed on the command line:

```bash
hugo --minify --baseURL https://kwiksher.github.io/kwik5docs/
hugo --minify --baseURL https://kwiksher.com/cloud-sandbox/reference/
```

`scripts/check-docs.py` is the only linter. It reports (1) a markdown table whose delimiter row is
missing or the wrong width, and (2) an internal link that resolves to no file — resolving a directory
link to its `_index.md`. Known-broken links are recorded in `scripts/link-baseline.txt` rather than
ignored, so the check fails only on something new; fixing a link means deleting its line.

## `kwik5-guides` — the landing page and `/guides`

```bash
cd kwik5-guides/guides
hugo server                     # → http://localhost:1313/
hugo                            # → guides/public/
```

No theme, no Hugo module, no network at build time. `docs/guides/*.md` is mounted into the site, never
copied, so editing a page edits the site.

## The two that build nothing

- **`kwik5-project-template`** is a skeleton: `git clone` it and read it. Its release is a tag, a
  `version.txt` and GitHub's source archive.
- **`kwik5-sample-books`** is sample content — `.psd` books plus the `Solar2D/App` code generated from
  them. Its "build" is running a book in the Simulator, and the CLI's reference-gated specs.
