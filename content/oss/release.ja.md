---
title: "Cutting a release"
weight: 30
translation: pending
translation_note: English body; Japanese pending
---


Four channels, four independent versions. Each is published by the repository that builds it, from a
tag whose shape says what the tag is.

| channel | tag | who tags | artifact | version the artifact declares |
|---|---|---|---|---|
| CLI | `v0.1.0` | a human, on a commit | `kwik_<ver>_<os>_<arch>.tar.gz` | `kwik version` (Go build info) |
| plugin | `YYYYMMDD-HHMM` | a human, on a commit | `kwik5-plugin.tgz` | `version.txt` inside the tarball |
| exporter | `v0.1.0` | a human, on a commit | `*.ccx` + `version.txt` | `plugin/manifest.json`, and `version.txt` beside the asset |
| template | `YYYYMMDD-HHMM` | the workflow itself, on every push to `main` | `version.txt` + source archive | `version.txt` |

Only the template tags itself. The other three take a human's tag, because the tag is the moment
somebody decided this tree is a release.

The other eight public repositories publish no artifact that `kwik install` resolves. The deploy lane
pins the site and this manual by **commit** instead — `deploy/guides.lock` and `deploy/reference.lock`
in `Kwik-Dev/kwik5-siteground`.

Their tags, in four groups:

| repositories | tags |
|---|---|
| `kwik5-plugin_build`, `kwik5-sample-books`, `kwik5-document`, `kwik5-guides` | the stage tag below; `kwik5-sample-books` also has ten `2025…` tags from when it was a `base-proj` producer, the bucket that was retired |
| `plugin_movie` | `v0.1`, and two `archive/…` tags kept for history. Its `build.yml` publishes `plugin.movie-<version>.zip` on any `v*` tag, but `v0.1` predates that workflow, so the repository has no release yet |
| `kwikTheCat`, `biscuit-comes-home` | none |
| `Solar2D-Graphics-Extensions` | none — its branches (`dev_apple`, `master`) are the only refs |

## The order, and why

1. **`kwik5-plugin`** — `git tag 20261127-1200 && git push origin 20261127-1200`. The workflow builds the
   tarball, verifies it declares that tag, publishes it, then notifies the version feed.
2. **`kwik5-exporter`** — `git tag v0.1.0 && git push origin v0.1.0`. The workflow checks out
   `kwik5-project-template` at `template_ref` (default `develop`) and builds `base-proj` from it, so the
   panel's release records which template tree its scaffolding came from.
3. **`kwik5-CLI`** — `git tag v0.1.0 && git push origin v0.1.0`. GoReleaser runs the Go tests first and
   refuses a dirty tag.
4. **`kwik5-project-template`** — nothing to tag: a push to `main` is a release. If a skeleton change
   needs its own snapshot, dispatch the workflow.

`kwik install` reads `requires.cli` out of the tarball it downloaded and refuses with exit 3 rather than
half-installing an incompatible plugin, so the CLI's floor has to be honest, not aspirational.

## Repairing a release

Every workflow publishes with `gh release upload --clobber` when the tag already has a release, and
`gh release create` only when it does not. That makes a release re-runnable: if an asset is missing or
was attached to the wrong tag, run the workflow again with `workflow_dispatch` and name the tag. Nothing
is retagged, because a moved tag breaks every project that pinned it.

The exporter's dispatch takes two inputs — `tag` (required, must already exist) and `template_ref`
(optional) — which is also how a panel is built against a template branch other than `develop`.

## The stage tag

Each repository in the release set also carries one tag named `YYYYMMDD-stage` — `20261128-stage` for the
first one — published as a **pre-release**. The flag is the whole trick: `kwik install` and `kwik update`
skip pre-releases when they resolve "the latest", so a stage tag can never be mistaken for the stable
channel, while the stage lane can pin it **by tag**, which is an operator's explicit choice. The release
body lists the stage set: one commit per repository, and the artifact each one contributes.

A stage tag pins a lane; it does not ship anything. That is why `kwik5-document`, `kwik5-guides`,
`kwik5-sample-books` and `kwik5-plugin_build` have a stage tag with no assets at all.

## The version feed

`kwik5-CLI/versions.json` is the one place a client can learn what is current without four API calls:

```json
{
  "cli": "v0.1.0",
  "template": "20260518-1743",
  "plugin": null,
  "exporter": null,
  "min_cli": "0.1.0",
  "updated": "2026-11-27T05:18:59Z"
}
```

It is a **feed, not a source of pins**: what a project installs still comes from each repository's own
release, and the pins live in the project's `.kwik/project.json`. Two ways it updates — a
`repository_dispatch` from a producing workflow (`{channel, tag, protocol?}`), or the daily refresh that
queries whichever channels the job's token can read. A producing repository therefore needs a
`VERSIONS_TOKEN` secret with write access to `kwik5-CLI`; without it, the feed simply lags until the
scheduled refresh, and the release still succeeds.

A `null` channel means "not known yet", not "absent" — the CLI falls back to asking that repository
directly.

## Before you tag

- `make check` in `kwik5-CLI` — not `go test ./...`. The Makefile's fourth target runs the specs, which
  is where the embedded script set is covered.
- `bun run build && bun run test:exporter` in `kwik5-exporter`, after a fresh
  `./copy_photoshop.sh && ./copy_solar2d.sh`. A bundle built without `base-proj` installs and then fails
  the first `kwik new`.
- `hugo` and `python3 scripts/check-docs.py` in this repository: the manual is published from the commit
  `deploy/reference.lock` pins, so a broken table ships silently otherwise.
- `cd guides && hugo` for the site; the deploy lane builds it from the `deploy/guides.lock` pin, so
  bumping that pin is its own reviewed commit.
