---
title: "The CI workflows"
weight: 20
translation: pending
translation_note: English body; Japanese pending
---


Nine workflow files in five repositories. Most are one job; the plugin's and `plugin_movie`'s are a
matrix of them. Two rules shape all of them: a repository runs the build it can prove on the runner it
can prove it on, and a workflow publishes only what its own repository built.

The fork is the one repository in this chapter that is not tabulated. `guaardvark` runs upstream's
workflows plus its own (`ci.yml`, `cla.yml`, `codeql.yml`, `inbound-guard.yml`, `release.yml`), and none
of them publishes anything `kwik install` resolves — nothing downstream depends on them, and they are
documented where the project keeps its documentation, not here.

| workflow | repository | trigger | runner | result |
|---|---|---|---|---|
| `ci.yml` | `kwik5-CLI` | every push, every PR | `macos-latest` | build + vet + both suites |
| `release.yml` | `kwik5-CLI` | `v*` tag, dispatch | `macos-latest` | GoReleaser archives |
| `versions.yml` | `kwik5-CLI` | `repository_dispatch`, daily 04:17, dispatch | `ubuntu-latest` | the update feed, committed |
| `release.yaml` | `kwik5-plugin` | `[0-9]*` tag, dispatch | **`windows-latest`** | `kwik5-plugin.tgz` |
| `kwik-base-proj.yaml` | `kwik5-plugin` | push to `main`, dispatch | `ubuntu-latest` | a commit into the template |
| `kwik-exporter.yaml` | `kwik5-exporter` | `v[0-9]*` tag, dispatch | `ubuntu-latest` | `.ccx` + `version.txt` |
| `release.yaml` | `kwik5-project-template` | push to `main`, dispatch | `ubuntu-latest` | tag + `version.txt` |
| `docs.yml` | `kwik5-document` | every PR, push to `main`, dispatch | `ubuntu-latest` | a built manual, as an artifact |
| `build.yml` | `plugin_movie` | push to `main`, `v*` tag, PR, dispatch | macOS ×2, Ubuntu, Windows | one zip for four platforms |

`kwik5-guides`, `kwik5-sample-books`, `kwikTheCat`, `biscuit-comes-home`, `Solar2D-Graphics-Extensions`
and `kwik5-plugin_build` have no workflow of their own: the site is built by the deploy lane, the books build
nothing CI could assert, the extension is still Xcode-and-Rust work in progress, and the packer is
consumed at a pinned commit inside `kwik5-plugin`'s release job. `plugin_movie` is the exception outside
the release set: a four-platform native build is exactly what CI is good at.

```mermaid
flowchart LR
  plugin[kwik5-plugin<br>release.yaml] --> tgz[kwik5-plugin.tgz]
  exporter[kwik5-exporter<br>kwik-exporter.yaml] --> ccx["*.ccx + version.txt"]
  template[kwik5-project-template<br>release.yaml] --> snack[tag + version.txt]
  cli[kwik5-CLI<br>release.yml] --> bins[kwik_*.tar.gz]

  tgz --> feed["kwik5-CLI/versions.json<br>versions.yml"]
  ccx --> feed
  snack --> feed

  exporter -. reads base-proj .-> template
  pluginbuild[kwik5-plugin_build<br>pinned commit] -. packs .-> plugin
  feed -. one GET .-> user[["kwik run / doctor"]]
```

## `kwik5-CLI`

**`ci.yml`** — `push` and `pull_request`, `macos-latest`, `permissions: contents: read`. Six steps:
checkout, `setup-go` (version read from `go.mod`, module cache on), `go build -o kwik ./cmd/kwik`,
`go vet ./...`, `go test ./...`, `./kwik test`.

The build step is not a formality: `go build` also compiles the `//go:embed all:lua` tree, so a Lua
file with a syntax error fails there before any test pretends to pass. `./kwik test` is the second
suite — the lunatest specs in `test/specs` and `test/internal`, whose reference-gated cases skip
because `~/GitHub/kwik5-sample-books` does not exist on the runner.

**`release.yml`** — a `v*` tag, or `workflow_dispatch` for a snapshot. `fetch-depth: 0`, because
GoReleaser reads the history for its changelog. Runs `go test ./...` first, then
`goreleaser-action@v6` (`~> v2`): on a tag `release --clean`, on a dispatch
`release --snapshot --clean`. `.goreleaser.yaml` builds one static binary (`CGO_ENABLED=0`) for
darwin and linux on amd64 and arm64, archived as `kwik_<version>_<os>_<arch>.tar.gz` — the exact name
`install.sh` asks for.

**`versions.yml`** — the update feed (`versions.json`). It is a *notification* channel, not an install
source: one GET with an ETag instead of four API calls, which is what keeps `kwik run` offline and fast.
Three triggers, one job, `concurrency: version-feed` without cancellation:

- `repository_dispatch` (`event_type: release`) carries `{channel, tag, protocol?}` and applies exactly
  that release. A producing repository needs a `VERSIONS_TOKEN` with write access here.
- `schedule` (daily, `17 4 * * *`) and `workflow_dispatch` run `tools/update_versions.py --query`,
  refreshing whichever channels the job's token can read and reporting — not nulling — the rest.
- It commits `versions.json` only if it changed, `git push origin HEAD:$GITHUB_REF_NAME`.

## `kwik5-plugin`

**`release.yaml`** — tag `[0-9]*` or a dispatch naming an existing tag. Windows, deliberately:

- the tooling is checked out from `kwik5-plugin_build` at a **pinned commit**
  (`TOOLING_REF: 3dcadd1…`), so changing the packer is a commit in this repository, not a side effect;
- the source is staged with `git archive HEAD | tar -x -C tooling/lua/plugin`, so `.git/` and untracked
  scratch can never reach the artifact;
- `version.txt` is stamped with the tag (the committed value is `0.0.0-dev`) and given a
  `requires.cli=` floor if it has none;
- `bin/luac.exe` is copied over `bin/luac`, because the committed `luac` is Mach-O x86_64 — unusable on
  Linux and Rosetta-dependent on arm64 macOS, while the same directory already ships the PE32 one;
- `bash build.sh --no-upload` produces `kwik5-plugin.tgz`. The `.zip` half of `build.sh` needs an
  Info-ZIP `zip` Windows lacks; `build.sh` has no `set -e`, so the tarball is still built.

Then three cheap assertions that a release is a release: the file exists, the `version.txt` inside it
equals the tag being published, and `kwik.lua` + `metadata.lua` are entries. `gh release upload
--clobber` when the tag exists, `gh release create` otherwise — a tag whose assets were lost is repaired
with a dispatch, not retagged. The last step dispatches to the version feed and is
`continue-on-error: true`: a release must never fail because a notification could not be sent.

**`kwik-base-proj.yaml`** — push to `main` or a dispatch. It clones `kwik5-project-template` on
`develop`, copies `resources/template` over
`UXP/kwik-exporter/kwik/base-proj/Solar2D/lua_modules/kwiksher/resources/template`, and commits with
`API_TOKEN_GITHUB`. This is the **legacy** path: today the exporter materialises `base-proj` itself from
a template checkout at build time, so this workflow is a second writer into a generated directory. Two
things to know before touching it — it pins `branch: develop` while the rest of the chain moves on
`main`, and its clone action and push action name the repository differently (`kwiksher` and
`Kwik-Dev`).

## `kwik5-exporter`

**`kwik-exporter.yaml`** — tag `v[0-9]*`, or a dispatch with `tag` (must already exist) and
`template_ref` (default `develop`). `concurrency: release-exporter-${{ github.ref_name }}`, 30-minute timeout.

1. checkout this repository, and checkout `Kwik-Dev/kwik5-project-template` at `TEMPLATE_REF` into
   `kwik5-project-template/` — as a **build input only**. Because the template is public, the job's own
   token reads it; no PAT, no write access.
2. Node `20.x` and bun `1.2.x`; `bun install --frozen-lockfile`, then `bunx patch-package`.
3. `copy_photoshop.sh` + `copy_solar2d.sh` with `KWIK5_TEMPLATE_DIR`,
   `KWIK5_TEMPLATE_SOLAR2D` and `KWIK5_TEMPLATE_RESOURCE_DIR` pointed at that checkout. Running `prod`
   directly would skip the prebuild guard, so this step is what makes `base-proj` exist.
4. `bun run test:exporter`, then `bun run prod`.
5. assemble a fresh `stage/com.kwiksher.kwik5` from `dist/` and `plugin/`, then **verify the payload**:
   `main.js`, `manifest.json`, `icons`, `kwik/base-proj/Solar2D/main.lua`, the resource template and
   `kwik/base-proj/Photoshop/book` must all be present. A panel that installs and then fails the first
   `kwik new` is the failure this prevents.
6. read the version from `plugin/manifest.json` and the protocol from `PROTOCOL.md`'s first heading
   (`# Kwik Exporter protocol — vN`); either missing fails the run.
7. `zip -r -X` the staged directory into `com.kwiksher.kwik5.exporter_PS.ccx` — a zip whose root is the
   plugin folder, which is the shape Photoshop installs and `<repo>/releases/latest/download/…` serves.
8. write `version.txt` (`version=`, `protocol=`, `requires.cli=>=0.1.0`), publish or upload both assets.

The `.ccx` keeps its name and layout because `kwik update` fetches it by name. Nothing is pushed into
another repository any more — that push was the `develop`-vs-`main` race that let a released `.ccx` lag
the panel it was built from.

## `kwik5-project-template`

**`release.yaml`** — push to `main` or a dispatch. Ten-minute job, `contents: write`. It computes
`CURRENT_DATETIME=YYYYMMDD-HHMM` in `Asia/Tokyo`, writes `version.txt` (`version=` that snapshot,
`requires.cli=>=0.1.0`), creates and pushes the annotated tag, then `softprops/action-gh-release`
attaches `version.txt` and a body that states the source archive is the artifact. It packages nothing it
did not build: the `.ccx` and the tarball belong to the repositories that build them.

`requires.plugin` is deliberately absent — plugin releases are date snapshots today, so a `>=` between
two of them would compare strings and mean nothing.

## `kwik5-document`

**`docs.yml`** — every pull request, every push to `main`, and a dispatch. The manual is **not deployed
from here**: its consumer is `Kwik-Dev/kwik5-siteground`, whose `deploy/site.sh` builds this tree from
the commit `deploy/reference.lock` pins and serves it at `/cloud-sandbox/reference/`. A mistake here is
invisible until somebody publishes, which is the whole reason for a build job.

`fetch-depth: 1` (the theme module cache is what costs time, not history), Hugo `0.166.0` **extended**
via `peaceiris/actions-hugo`, then four gates:

1. `hugo --minify --baseURL https://kwiksher.com/cloud-sandbox/reference/ --destination "$RUNNER_TEMP/site"`
   — the *published* baseURL, so a path bug shows up here rather than on the site.
2. `python3 scripts/check-docs.py` — tables that render as pipes, and internal links that resolve to
   nothing.
3. the build is not empty: more than 50 pages, an `index.html`, and a `searchindex*.js` (without it,
   search is dead on arrival).
4. `actions/upload-artifact` of the built site, seven days, so a reviewer can open the rendered page.

## `plugin_movie`

**`build.yml`** — push to `main`, any `v*` tag, every pull request, and a dispatch.
`concurrency: ${{ github.workflow }}-${{ github.ref }}` with `cancel-in-progress: true`, because a native
build is expensive and a superseded one is worth nothing.

| job | runner | proves |
|---|---|---|
| `macos` | `macos-latest` | `plugin_movie.dylib` is universal — `lipo -archs` must list both `arm64` and `x86_64` — and exports `luaopen_plugin_movie` |
| `ios` | `macos-latest` | `BuiltPlugin/iphone/libplugin_movie.a` (device) and `iphone-sim`, both present |
| `android` | `ubuntu-latest` | `libplugin.movie.so` for four ABIs, plus `android.tgz` |
| `windows` | `windows-latest` | `plugin_movie.dll`, or a MSVC compile check when the Corona import libs are absent |
| `package` | `ubuntu-latest` | one `plugin.movie-<version>.zip`; published only on a `v*` tag or a dispatch |

Three details are the whole point of it:

- **The Corona SDK is provisioned, not assumed.** `ci/corona-native.sh` builds a `CORONA_ROOT`-shaped
  tree from a pinned Solar2D commit — headers, Lua 5.1, and `lua2c` stubs that copy the committed
  `shared/generated/plugin_movie.c`. Nothing redistributable is needed and nothing is installed globally.
- **The Android NDK is found, then pinned.** It uses the runner's preinstalled NDK if there is one, and
  otherwise downloads r27c from `dl.google.com` — no third-party action in the dependency chain.
- **The symbol check is why the macOS job is worth having.** `nm -g` is captured into a variable before
  `grep`, because `nm | grep -q` under `set -o pipefail` fails on SIGPIPE when `grep` exits early.

The Windows job is a compile check unless a `CORONA_WIN_SDK_URL` secret points at a zip of the Corona
Windows import libs; the packaged artifact then carries `win32/BUILD-MODE.txt` saying which it was, and
the package job warns instead of shipping a DLL that is not there.

## `kwik5-guides` and the site deploy

The site has no workflow in its own repository. `kwik5-siteground`'s `site.yml` checks it out at the
commit `deploy/guides.lock` pins and calls `deploy/site.sh cloud --build-only` and
`deploy/site.sh cloud-sandbox --build-only --no-reference` on every push and PR, with no credentials;
publishing is a `workflow_dispatch` only. The pin is the point — unpinned, the site would republish
whenever `kwik5-guides` moved.

## Where the chain still breaks

Two leftovers are visible in the workflows above, and both are worth checking before trusting a green
run:

- **A generated directory has two writers.** `kwik5-plugin`'s `kwik-base-proj.yaml` still commits
  `resources/template` into the template's `develop`, while the exporter builds `base-proj` from its own
  checkout. One of the two is redundant; the exporter's is the one the release consumes.
- **`copy_solar2d.sh` still copies files that no longer exist.** It copies `update_kwik.sh`,
  `update_kwik.bat` and `Scripts/*.reg` from the template, which shipped none of them once every
  executable moved into the CLI. With `set -e`, a template checkout without them aborts the script — and
  everything after it, including the resource template. If the exporter release job stops at
  “Materialise plugin/kwik/base-proj”, that is the line to look at.
