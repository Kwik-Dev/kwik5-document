---
title: "Open-source repositories"
chapter: true
weight: 7
translation: pending
translation_note: English body; Japanese pending
---

Kwik 5 is fourteen repositories under [`Kwik-Dev`](https://github.com/Kwik-Dev), all MIT, all public.
Thirteen of them are written here; the fourteenth, `guaardvark`, is a fork of somebody else's project
and is credited as one wherever it is named. Everything a customer runs is in them; the paid product —
GPU time and the credit ledger — is **Kwik Cloud**, which is not one of them. Nothing here needs an
account, or `kwiksher.com`: see [Running it all locally]({{% relref "/oss/local" %}}).

Not all thirteen are the same kind of repository, and the difference decides what a change to them can
break:

| | repositories |
|---|---|
| **release channels** — publish an artifact the CLI installs | `kwik5-CLI`, `kwik5-plugin`, `kwik5-exporter`, `kwik5-project-template` |
| **build tooling** — consumed at a pinned commit, publishes nothing | `kwik5-plugin_build` |
| **sample books** — content, and the pipeline that makes it | `kwik5-sample-books`, `kwik5-sample-bookstore`, `kwikTheCat`, `biscuit-comes-home` |
| **native Solar2D plugins** — third-party extensions, not Kwik components | `Solar2D-Graphics-Extensions`, `plugin_movie` |
| **a fork** — upstream's project, our branch on top of it | `guaardvark` |
| **the sites** — built by the deploy lane, publish nothing themselves | `kwik5-document`, `kwik5-guides` |

## The fourteen

| repository | what it owns | publishes | tag |
|---|---|---|---|
| `kwik5-CLI` | the `kwik` command: Go host + the Lua that is every subcommand | `kwik_<version>_<os>_<arch>.tar.gz` | `v0.1.0` |
| `kwik5-plugin` | the Solar2D runtime and editor (`kwik.lua`, `kwik/`, `resources/template`) | `kwik5-plugin.tgz` | `YYYYMMDD-HHMM` |
| `kwik5-plugin_build` | the packer: `build.sh`, the committed `luac`, the archive layout | nothing | — |
| `kwik5-exporter` | the Photoshop UXP panel (`src/`, `plugin/manifest.json`) | `com.kwiksher.kwik5.exporter_PS.ccx` + `version.txt` | `v0.1.0` |
| `kwik5-project-template` | the project skeleton `kwik new` clones | `version.txt` + GitHub's source archive | `YYYYMMDD-HHMM` |
| `kwik5-sample-books` | the reference sample book: `Photoshop/book`, `Solar2D/App/book`, the scripts around them | nothing | — |
| `kwik5-sample-bookstore` | the store sample: `Photoshop/bookTOC`, `App/bookTOC`/`bookFree`/`bookOne`, `BookServer/`, and the gated shop that serves it — `cloudflare/` (a Worker over a private R2 bucket) and `cloudflare/entitlement/` (the service that verifies a store transaction and mints the token the Worker checks) | nothing: the Worker and the service are deployed by hand, not resolved by `kwik install` | — |
| `kwikTheCat` | a published 12-page picture book — Photoshop book + `Solar2D/App/kwikTheCat`, with `dev`/`prod` variants of `main.lua`, `config.lua` and `build.settings` | nothing | — |
| `biscuit-comes-home` | a book *generated from text*: one Fountain screenplay drives the PSD and the Lua, with `Scripts/build_book.sh` and its gates | nothing | — |
| `Solar2D-Graphics-Extensions` | `plugin.gfxe`: SVG 1.1/2.0, animated WEBP, QOI, PNG and JPEG decoding for Solar2D | nothing | — |
| `plugin_movie` | `plugin.movie`: Ogg Theora video rendered to a `CoronaExternalTexture`, with synced audio — a fork of `ANSH3LL/plugin_movie`, plus the CI that builds it for four platforms | `plugin.movie-<version>.zip` on a `v*` tag | `v0.1` |
| `guaardvark` | the local generation stack — upstream's AI workstation (ComfyUI, LLMs, audio, upscaling) — plus the fork's `cloud-plus` branch, which is what `kwik script run render_*` talks to | nothing: `install.sh` is fetched from the branch, and the tags are upstream's | `v3.3.0` (upstream's) |
| `kwik5-document` | this manual (Hugo, Relearn) | nothing | — |
| `kwik5-guides` | the landing page and the `/guides` manual (Hugo, no theme) | nothing | — |

The bookstore sample is walked through in this chapter rather than in *Advanced*: the store's model and
assets, its server, the paid-book gate and the store-verified purchase — [Bookstore]({{% relref
"/oss/bookstore" %}}).

**One row is not our project.** `guaardvark` is Albenze, Inc.'s MIT-licensed AI workstation
([upstream](https://github.com/guaardvark/guaardvark)); what is ours is the `cloud-plus` branch — the
cloud chat providers upstream removed, the Runpod LoRA trainer, the Film Crew upgrades — and the
responsibility for it. Upstream keeps the credit for everything beneath the fork, and this chapter says
so rather than absorbing the project into a list of Kwik repositories. It is here because it is part of
what a customer runs, not because it is a Kwik component: no release channel resolves it, and
`install.sh` is fetched from the branch rather than from a tag.

Its documentation is not copied here either — it lives in the repositories and is current there — so
the page at the end of this chapter is a pointer plus the fork's own delta, not a second manual for a
project this repository does not own.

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
tag name. Nothing else is a channel: the books, the two native plugins, the packer and the two sites
publish no artifact that `kwik install` resolves — `plugin_movie`'s `plugin.movie-<version>.zip` is a
Solar2D plugin bundle, installed the way Solar2D installs plugins, not by `kwik` — and
`kwik5-sample-books`' ten date tags are the retired `base-proj` bucket, not a live channel.

## Stage tags

Every repository in the release set also carries a `20261128-stage` tag, published as a **pre-release**
on purpose: `kwik install` and `kwik update` skip pre-releases when they resolve "the latest", so a stage
tag can never be mistaken for the stable channel, while the stage lane pins it by tag — an operator's
explicit choice.

## Branches

Eleven of the twelve default to **`main`** — the branch a reader lands on, and the one releases are
tagged from. `Solar2D-Graphics-Extensions` keeps its long-standing `dev_apple` (with `master` beside it), which
is where the extension's working code has always lived.

`guaardvark` is the one repository whose default is not `main`, and it is the fork that explains why:
there `main` is a fast-forward-only mirror of upstream, so the default is `cloud-plus`, the branch that
carries everything of ours.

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

The two native plugins and the two book repositories outside the release set — `plugin_movie`,
`Solar2D-Graphics-Extensions`, `kwikTheCat`, `biscuit-comes-home` — carry `LICENSE` and `README.md` only.
`plugin_movie` adds a `protect main` ruleset (it has a release workflow worth protecting); the other three
have none. None of them is a channel, so nothing downstream trusts them.

The fork is outside that accounting: its licence, security policy and code of conduct are upstream's,
and the tag and ruleset machinery described above is not ours to speak for there.

## In this chapter

- [Building a repository by hand]({{% relref "/oss/build" %}}) — what each tree needs, in the order the dependencies run.
- [Running it all locally]({{% relref "/oss/local" %}}) — no account, no `kwiksher.com`: the CLI against a
  local endpoint, and the book pipeline against a local Guaardvark.
- [The toolchain `kwik setup` asks about]({{% relref "/oss/toolchain" %}}) — the four external tools, what a probe
  actually checks, and why ComfyUI is not one of them.
- [The CI workflows]({{% relref "/oss/ci" %}}) — every workflow that builds a Kwik artifact, its trigger, its
  runner, and what it refuses to let through.
- [Cutting a release]({{% relref "/oss/release" %}}) — the tag shapes, the order, and the version feed.
- [Guaardvark]({{% relref "/oss/guaardvark" %}}) — the fork in this chapter: who wrote it, what
  `cloud-plus` adds, and why its documentation stays in its own repositories.
