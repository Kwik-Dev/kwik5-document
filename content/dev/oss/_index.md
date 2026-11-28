---
title: "Open-source repositories"
chapter: true
weight: 5
---


Kwik 5 is eight repositories under [`Kwik-Dev`](https://github.com/Kwik-Dev), all MIT, all public.
Everything a customer runs is in them; the paid product — GPU time and the credit ledger — is
**Kwik Cloud**, which is not one of them.

Each repository carries the same governance set: `LICENSE`, `README.md` (what it is, how to build and
test it), `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/` and
`.github/PULL_REQUEST_TEMPLATE.md`. Secret scanning, push protection and Dependabot are on for all
eight; two rulesets protect `main`, `develop` and every tag (`deletion` and `non_fast_forward`),
because the tags are what `kwik install` trusts.

## The eight

| repository | what it owns | publishes | tag |
|---|---|---|---|
| `kwik5-CLI` | the `kwik` command: Go host + the Lua that is every subcommand | `kwik_<version>_<os>_<arch>.tar.gz` | `v0.1.0` |
| `kwik5-plugin` | the Solar2D runtime and editor (`kwik.lua`, `kwik/`, `resources/template`) | `kwik5-plugin.tgz` | `YYYYMMDD-HHMM` |
| `kwik5-plugin_build` | the packer: `build.sh`, the committed `luac`, the archive layout | nothing — build tooling, consumed at a pinned commit | — |
| `kwik5-exporter` | the Photoshop UXP panel (`src/`, `plugin/manifest.json`) | `com.kwiksher.kwik5.exporter_PS.ccx` + `version.txt` | `v0.1.0` |
| `kwik5-project-template` | the project skeleton `kwik new` clones | `version.txt` + GitHub's source archive | `YYYYMMDD-HHMM` |
| `kwik5-sample-books` | sample books (Photoshop `.psd` + the matching `Solar2D/App` code) | nothing | — |
| `kwik5-document` | this manual (Hugo, Relearn) | nothing — built by the site deploy | — |
| `kwik5-guides` | the landing page and the `/guides` manual (Hugo, no theme) | nothing — built by the site deploy | — |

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
tag name.

## Branches

Every repository defaults to **`main`** — the branch a reader lands on and the one releases are tagged
from. `develop` is the integration line, and exists in every repository except `kwik5-plugin_build`
(build tooling, nothing deploys from it). The two branches carry the same commits only between cuts;
they are not mirrors.

## What is not in this set

| repository | why |
|---|---|
| `kwik5-siteground` | private: the deploy lane holds the SiteGround secrets and the beta gate |
| `kwik5-cloud` | private: the paid product's worker |
| `kwik5-copilot` | private: planning notes, not a component |
| `kwik-visual-code`, `kwik5docs` | still under `kwiksher`; no release channel resolves either |

## In this chapter

- [Building a repository by hand]({{% relref "/dev/oss/build" %}}) — what each tree needs, in the order the dependencies run.
- [The CI workflows]({{% relref "/dev/oss/ci" %}}) — every workflow, its trigger, its runner, and what it refuses to let
  through.
- [Cutting a release]({{% relref "/dev/oss/release" %}}) — the tag shapes, the order, and the version feed.
