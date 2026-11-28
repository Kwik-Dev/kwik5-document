---
title: "Open-source repositories"
chapter: true
weight: 7
---

Kwik 5 is eleven repositories under [`Kwik-Dev`](https://github.com/Kwik-Dev), all MIT, all public.
Everything a customer runs is in them; the paid product — GPU time and the credit ledger — is
**Kwik Cloud**, which is not one of them.

Not all eleven are the same kind of repository, and the difference decides what a change to them can
break:

| | repositories |
|---|---|
| **release channels** — publish an artifact the CLI installs | `kwik5-CLI`, `kwik5-plugin`, `kwik5-exporter`, `kwik5-project-template` |
| **build tooling** — consumed at a pinned commit, publishes nothing | `kwik5-plugin_build` |
| **sample books** — content, and the pipeline that makes it | `kwik5-sample-books`, `kwikTheCat`, `biscuit-comes-home` |
| **the Solar2D extension** — a native plugin, not a Kwik component | `Solar2D-Graphics-Extensions` |
| **the sites** — built by the deploy lane, publish nothing themselves | `kwik5-document`, `kwik5-guides` |

## The eleven

| repository | what it owns | publishes | tag |
|---|---|---|---|
| `kwik5-CLI` | the `kwik` command: Go host + the Lua that is every subcommand | `kwik_<version>_<os>_<arch>.tar.gz` | `v0.1.0` |
| `kwik5-plugin` | the Solar2D runtime and editor (`kwik.lua`, `kwik/`, `resources/template`) | `kwik5-plugin.tgz` | `YYYYMMDD-HHMM` |
| `kwik5-plugin_build` | the packer: `build.sh`, the committed `luac`, the archive layout | nothing | — |
| `kwik5-exporter` | the Photoshop UXP panel (`src/`, `plugin/manifest.json`) | `com.kwiksher.kwik5.exporter_PS.ccx` + `version.txt` | `v0.1.0` |
| `kwik5-project-template` | the project skeleton `kwik new` clones | `version.txt` + GitHub's source archive | `YYYYMMDD-HHMM` |
| `kwik5-sample-books` | the reference sample book: `Photoshop/book`, `Solar2D/App/book`, the scripts around them | nothing | — |
| `kwikTheCat` | a published 12-page picture book — Photoshop book + `Solar2D/App/kwikTheCat`, with `dev`/`prod` variants of `main.lua`, `config.lua` and `build.settings` | nothing | — |
| `biscuit-comes-home` | a book *generated from text*: one Fountain screenplay drives the PSD and the Lua, with `Scripts/build_book.sh` and its gates | nothing | — |
| `Solar2D-Graphics-Extensions` | `plugin.gfxe`: SVG 1.1/2.0, animated WEBP, QOI, PNG and JPEG decoding for Solar2D | nothing | — |
| `kwik5-document` | this manual (Hugo, Relearn) | nothing | — |
| `kwik5-guides` | the landing page and the `/guides` manual (Hugo, no theme) | nothing | — |

## One producer per release channel

The layout that replaced a single release carrying three other repositories' artifacts: a repository
publishes only what it builds, and the CLI fetches each channel from the repository that made it.

| channel | released by | asset | what a reader does with it |
|---|---|---|---|
| CLI | `kwik5-CLI` | `kwik_<version>_<os>_<arch>.tar.gz` | `install.sh` unpacks it into `KWIK_INSTALL_DIR` |
| plugin | `kwik5-plugin` | `kwik5-plugin.tgz` | `kwik install` unpacks it into `Solar2D/lua_modules/` |
| exporter | `kwik5-exporter` | `com.kwiksher.kwik5.exporter_PS.ccx` | double-click; Photoshop installs it |
| template | `kwik5-project-template` | source archive + `version.txt` | `kwik new` clones the branch, a pinned build reads the tag |

Every artifact that is unpacked carries a `version.txt` (`version=`, `requires.cli=`) or a
`plugin/manifest.json` version, so the CLI can check what it downloaded instead of inferring it from a
tag name. Nothing else is a channel: the books, the extension, the packer and the two sites publish no
artifact that `kwik install` resolves, and `kwik5-sample-books`' ten date tags are the retired
`base-proj` bucket, not a live channel.

## Stage tags

Every repository in the release set also carries a `20261128-stage` tag, published as a **pre-release**
on purpose: `kwik install` and `kwik update` skip pre-releases when they resolve "the latest", so a stage
tag can never be mistaken for the stable channel, while the stage lane pins it by tag — an operator's
explicit choice.

## Branches

Ten of the eleven default to **`main`** — the branch a reader lands on, and the one releases are tagged
from. `Solar2D-Graphics-Extensions` keeps its long-standing `dev_apple` (with `master` beside it), which
is where the extension's working code has always lived.

`develop` is the integration line, and it exists where something deploys or resolves a ref: the four
channel repositories, `kwik5-sample-books`, `kwik5-document` and `kwik5-guides`. It does **not** exist
in `kwik5-plugin_build`, `kwikTheCat`, `biscuit-comes-home` or `Solar2D-Graphics-Extensions` — creating
one there would mean a second branch to keep equal for no reader's benefit.

## Governance, and what each repository actually has

The eight that went public together — the five channel/tooling repositories, `kwik5-sample-books`, this
manual and the site — carry the same set:

- `LICENSE` (MIT, holder **kwiksher**, each keeping its own year), `README.md`, `SECURITY.md`,
  `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md`;
- secret scanning and push protection, Dependabot alerts and automated security fixes;
- two rulesets over `refs/heads/main`, `refs/heads/develop` and `refs/tags/*` — `deletion` and
  `non_fast_forward` — because the tags are what `kwik install` trusts. Some also carry `protect main`
  or `protect shared branches`.

`kwikTheCat`, `biscuit-comes-home` and `Solar2D-Graphics-Extensions` carry `LICENSE` and `README.md`
only, and no ruleset. They publish nothing, so nothing downstream trusts them; expect their branches to
move freely.

## What is not in this set

| repository | why |
|---|---|
| `kwik5-siteground` | private: the deploy lane holds the SiteGround secrets and the beta gate |
| `kwik5-cloud` | private: the paid product's worker |
| `kwik5-copilot` | private: planning notes, not a component |
| `kwik-visual-code`, `kwik5docs` | still under `kwiksher`; no release channel resolves either |

## In this chapter

- [Building a repository by hand]({{% relref "/oss/build" %}}) — what each tree needs, in the order the dependencies run.
- [The CI workflows]({{% relref "/oss/ci" %}}) — every workflow, its trigger, its runner, and what it refuses to let
  through.
- [Cutting a release]({{% relref "/oss/release" %}}) — the tag shapes, the order, and the version feed.
