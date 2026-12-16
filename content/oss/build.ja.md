---
title: "Building a repository by hand"
weight: 10
translation: pending
translation_note: English body; Japanese pending
---


Only five of the twelve Kwik-authored repositories produce an artifact worth publishing. The rest are
built only to be run, checked or read — a book opens in the Simulator, a site is a `hugo` invocation,
and three repositories have nothing to compile at all. The order below is the dependency order: the
exporter reads a `kwik5-project-template` checkout, and the plugin tarball is packed by
`kwik5-plugin_build`.

`guaardvark` — the fork in this chapter — is not in the table: it is not built from here and publishes
nothing, and its own installer (`./start.sh`, or the GPU compose file) is what [`Running it all
locally`]({{% relref "/oss/local" %}}) drives.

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
| `kwikTheCat` | nothing (`.psd` + committed Lua) | open the book in the Simulator, or build it as an app |
| `biscuit-comes-home` | python3 + `uv`, `pyyaml` `pillow` `psd-tools` | `Scripts/build_book.sh --check` |
| `Solar2D-Graphics-Extensions` | Xcode, Rust (`resvg`), the Solar2D native build | `mac/build.sh` |
| `plugin_movie` | Xcode, MSVC, Android NDK, the Corona plugin headers | `ci/corona-native.sh` + `mac/build.sh` |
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

## The sample books

Three repositories, three different relationships between the source and the app. None of them has a
build that produces an artifact, and none of them is a release channel.

### `kwik5-sample-books` — the reference checkout

`Photoshop/book` (the `.psd`s) plus `Solar2D/App/book` and the shell scripts around them. It is what the
CLI's reference-gated specs read, so a spec that needs it skips when `~/GitHub/kwik5-sample-books` is
absent — which is the case in CI. Nothing is generated to run it: open `Solar2D/main.lua` in the
Simulator.

### `kwikTheCat` — a published book

A twelve-page picture book (a cat goes fishing; tapping the fish and the hook in time moves the story
on, and the last page is coloured by touch). `Photoshop/kwikTheCat` holds the layered book;
`Solar2D/App/kwikTheCat` is the code it exports to. The tree carries `dev` and `prod` variants of
`main.lua`, `config.lua` and `build.settings`; there is nothing to compile, so the build is
`kwik run` in the Simulator, and for a store build the Solar2D build of the `prod` variant.

### `biscuit-comes-home` — a book generated from text

The one repository whose build is a pipeline. A single Fountain screenplay is the only authored
source; it is expanded into per-page models and layer specs, and from there into both the Photoshop
document and the Solar2D Lua:

```text
Scripts/book.fountain
  → Photoshop/biscuit/<page>/page.model.md      prompts, subject_ids, provenance
  → Photoshop/biscuit/<page>/page.layers.yaml   the layer stack, in PSD pixels
  → page.psd + png/<layer>.png                  Photoshop track
  → Solar2D/App/biscuit/components/<page>/layers/*.lua   build artefact
  → Solar2D/App/biscuit/assets/images/          installed assets, md5-gated
```

```bash
uv venv .venv && uv pip install --python .venv/bin/python pyyaml pillow psd-tools

Scripts/build_book.sh            # rebuild everything from Scripts/book.fountain
Scripts/build_book.sh --check    # verify only; non-zero exit on any drift
```

Art generation needs a running Guaardvark on `http://127.0.0.1:5055` with the Cast subjects behind
the pages trained; everything after that is deterministic. `page.psd`, `png/`, the emitted Solar2D assets
and `.venv/` are all derived and not in git — `build_book.sh` regenerates them, which is what makes
`--check` a real gate rather than a diff against a stale tree. Four checks stand beside it:
`Scripts/asset_gate.py` (every installed layer image md5-matches its source),
`Scripts/overscan_check.py` (the bleed is a crop of a larger source, zero mirrored columns),
`Scripts/frame_proof.py` (layers inside the 1920×1280 frame) and `kwik asset check`.

## The two native Solar2D plugins

Neither is part of the Kwik panel or the plugin tarball. Both are ordinary Solar2D plugins: a book that
wants one declares it in `build.settings` and installs it the way Solar2D installs plugins.

### `Solar2D-Graphics-Extensions`

`plugin.gfxe` teaches the runtime to decode SVG 1.1/2.0 (via `resvg`), animated WEBP, QOI, PNG and JPEG,
and to use scalable images as textures and masks.

```bash
cd Solar2D-Graphics-Extensions/mac
./build.sh                 # Xcode project → plugin_gfxe.dylib
./build_resvg_mac.sh       # the Rust side (resvg); needs a Rust toolchain
./setup_directories.sh     # the layout the build expects
```

Three things to know before you start:

- **The default branch is `dev_apple`, not `main`.** `master` sits beside it; check out `dev_apple`.
- **A prebuilt `mac/plugin_gfxe.dylib` is committed**, so the macOS side can be exercised without
  building the C or the Rust at all.
- **macOS and iOS are the unfinished half.** The repository's own README asks for help building the
  plugin for macOS and iOS with `resvg`; `linux` is absent, and the Android and win32 trees are the ones
  that are complete. The API documentation and a runnable example project are in `Corona/`.

### `plugin_movie`

`plugin.movie` plays Ogg Theora files and renders them into a `CoronaExternalTexture`, so a video can fill
a `ShapeObject` or an `ImageRect`, with the audio kept in sync and the video loopable. It is a fork of
`ANSH3LL/plugin_movie` under the `Kwik-Dev` organisation, and the fork is what added CI to it.

The awkward dependency is the **Corona Native SDK**: building any Corona/Solar2D plugin normally needs the
tree the Simulator installs (`$HOME/Library/Application Support/Corona/Native`, or `%CORONA_ROOT%` on
Windows), and none of it is redistributable. `ci/corona-native.sh` provisions a `CORONA_ROOT`-shaped tree
from public sources instead — the plugin API and Lua 5.1 headers at a pinned Solar2D commit, plus `lua2c`
stubs that hand over the committed `shared/generated/plugin_movie.c`. Everything else the plugin links
against is vendored: `macosxlibs/`, `win32libs/`, `android/corona-libs/`, `android/jni/` (one directory per ABI),
`libraries/` (libogg, libvorbis, libtheora) and `shared/include/`.

```bash
ci/corona-native.sh "$PWD/.ci/corona-native"          # provision CORONA_ROOT (~15 files)

CORONA_ROOT="$PWD/.ci/corona-native" bash mac/build.sh "$PWD/dist/mac"
CORONA_ROOT="$PWD/.ci/corona-native" bash ios/build.sh "$PWD/dist/ios"

ANDROID_NDK_HOME="$HOME/Library/Android/sdk/ndk/27.0.12077973" \
CORONA_NATIVE="$PWD/.ci/corona-native" bash ci/build-android.sh "$PWD/dist/android"

pwsh ci/build-windows.ps1 -CoronaRoot "$PWD/.ci/corona-native" -OutDir "$PWD/dist/win32"
```

`dist/`, `.ci/` and `android/libs/` are gitignored. Two traps:

- **`shared/generated/plugin_movie.c` must be regenerated by hand** when `shared/plugin_movie.lua` changes.
  The committed C is what `lua2c` emits, but `lua2c` needs a 32-bit Lua from the Simulator install, so
  neither CI nor the stub provisioning can run it. Edit the Lua, regenerate on a machine with Corona or
  Solar2D installed, commit both — otherwise every build keeps shipping the old glue, silently.
- **A Windows DLL needs the Corona import libs.** `win32/Plugin.vcxproj` links
  `$(CORONA_ROOT)\Corona\win\lib\*.lib`, which only ship with the Simulator, so without them the build
  is a compile check (`msbuild /t:ClCompile`) of all three translation units and nothing is linked.

## Where nothing is compiled at all

**`kwik5-project-template`** is a skeleton: `git clone` it and read it. Its release is a tag, a
`version.txt` and GitHub's source archive — the `.ccx` and the tarball that a project needs come from the
two repositories that build them.
