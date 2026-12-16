---
title: "Running it all locally"
weight: 15
translation: pending
translation_note: English body; Japanese pending
---

Kwik 5 works without a kwiksher.com account, and without Kwik Cloud. The hosted half — the Worker on
Cloudflare, the Runpod GPUs behind `kwik cloud render`, the credit ledger and the Polar licence check —
is **not in any of these repositories**, and cannot be: it is the paid product. What is in them is
everything a book needs, and it all runs against localhost.

There is one rule. Anything that can reach a vendor should default to loopback, and where it cannot,
there is a flag or an environment variable that points it somewhere else.

## What actually leaves the machine

| what | where it goes | how to point it elsewhere |
|---|---|---|
| `install.sh` — the `kwik` binary | GitHub Releases, `Kwik-Dev/kwik5-CLI` | `KWIK_REPO=owner/repo`, `KWIK_VERSION`, `KWIK_INSTALL_DIR` |
| `kwik new` — the project skeleton | `git clone https://github.com/Kwik-Dev/kwik5-project-template.git` @ `develop` | `--template <path-or-url>`, `--branch <ref>` |
| `kwik install` / `kwik update` — modules and the panel | GitHub Releases: `kwik5-plugin.tgz`, then the `.ccx` | `--plugin <file.tgz>`, `--tag <tag>`, `--frozen` |
| `kwik cloud …`, the TUI's cloud pane | the Worker, `https://kwik5-cloud-api.kwiksher.workers.dev` | `KWIK_CLOUD_URL`, `kwik cloud login --endpoint <url>` |
| `kwik script run render_*`, `upscale_plates` | Guaardvark, `http://localhost:5055` | `GUAARDVARK_URL`, `GUAARDVARK_SERVER`, `GUAARDVARK_CLI`, `GUAARDVARK_VIDEO_DIR` |
| the panel, the Simulator, a running book | nothing — the CLI drives the panel through files in `.kwik/exporter/` | — |
| this manual, the site | `hugo` | `--baseURL`; `hugo.toml` already defaults to `http://localhost:1313/` |

A release build of the manual is the one place `kwiksher.com` is meant to appear: `hugo --baseURL
https://kwiksher.com/cloud-sandbox/reference/`. A fork passes its own.

## A full local build, no accounts

The three repositories clone as siblings, because the packer's `lua/plugin` is a symlink
(`ln -s ../../kwik5-plugin ./plugin`) and the exporter's copy scripts look for the template there.

```bash
git clone https://github.com/Kwik-Dev/kwik5-CLI
git clone https://github.com/Kwik-Dev/kwik5-plugin
git clone https://github.com/Kwik-Dev/kwik5-plugin_build
git clone https://github.com/Kwik-Dev/kwik5-project-template

# 1. the CLI, from source
cd kwik5-CLI && make check && go build -o kwik ./cmd/kwik

# 2. the plugin tarball, locally — no upload, no PAT
cd ../kwik5-plugin_build && ./build.sh --no-upload     # → kwik5-plugin.tgz

# 3. a project from your own checkout of the skeleton
cd .. && kwik5-CLI/kwik new mybook --template ./kwik5-project-template --no-exporter

# 4. the plugin you just built, into that project
cd mybook && ../kwik5-CLI/kwik install --plugin ../kwik5-plugin_build/kwik5-plugin.tgz

kwik5-CLI/kwik run .          # Solar2D Simulator
```

Four things to know about that sequence:

- **`--plugin` installs the plugin tree alone.** A local tarball has no release behind it, so the
  third-party `lua_modules` and the Simulator skins are both skipped (`lib/install.lua` sets
  `modules, skins = false, false` for that path). If a book needs a module, copy it into
  `Solar2D/lua_modules/` yourself; if the editor needs a skin, `kwik` carries all eight (a `_mac` and a
  `_win` variant of each) in `share/scripts/`, and `kwik install` writes these four into the Simulator's
  `Skins/` directory:

  | source (`share/scripts/`) | destination (`Skins/`) |
  |---|---|
  | `kwikEditorLandscape_mac.lua` | `kwikEditorLandscape.lua` |
  | `kwikEditorLandscape2x_mac.lua` | `kwikEditorLandscape2x.lua` |
  | `kwikEditorPortrait_mac.lua` | `kwikEditorPortrait.lua` |
  | `kwikEditorPortrait2x_mac.lua` | `kwikEditorPortrait2x.lua` |

- **`--template` takes a path.** `git clone` accepts a local directory as happily as a URL, and
  `--branch` pins the ref it clones.
- **The panel is optional offline.** `--no-exporter` skips the ~25 MB `.ccx` download. Build it yourself
  with `./copy_photoshop.sh && ./copy_solar2d.sh && bun run prod`, then load `dist/` in the UXP
  Developer Tool or package it there — `kwik update --exporter` is only the convenience path.
- **Nothing here needs a key.** `kwik cloud` is the only command that asks for one, and it is not in
  that sequence.

## The Kwik Cloud endpoint

`kwik cloud login` stores a key and an endpoint in `cloud.json`, mode `0600`:

```text
$KWIK_HOME/cloud.json                       # when KWIK_HOME is set
~/Library/Application Support/kwik/cloud.json   # macOS
$XDG_CONFIG_HOME/kwik/cloud.json            # elsewhere (default ~/.config/kwik/cloud.json)
```

The endpoint resolves in this order: `KWIK_CLOUD_URL`, then the stored `endpoint`, then the hardcoded
Worker hostname in `lua/lib/cloud.lua`. So pointing a machine at a local server is one environment
variable:

```bash
export KWIK_CLOUD_URL=http://127.0.0.1:8080
kwik cloud login --endpoint http://127.0.0.1:8080     # also persists it
kwik cloud status                                     # endpoint, key fingerprint, balance
```

A server that satisfies the contract is enough — the CLI sends `authorization: Bearer <key>` and reads
JSON:

| request | answer |
|---|---|
| `GET /v1/credits` | `{ credits_available, credit_usd, top_up_url, tools[] }` |
| `POST /v1/jobs` | `202 { job_id, state, credits_estimated, credits_available }` or `402 { error="insufficient_credits", estimated_cost, top_up_url }` |
| `GET /v1/jobs/<id>` | `{ job_id, state, credits_charged, output_url }` |

`top_up_url` comes from the server, not from the CLI, so a local one decides where a user is sent —
nothing is hardcoded to `kwiksher.com/credits`. The status-code mapping (ok / unauthorized / refused /
offline / failed, and exit codes 0–8) lives in `lua/lib/cloud.lua` and `lua/commands/cloud.lua`.

What no local server replaces: **the GPUs.** `kwik cloud render` queues work on the production Worker,
which spends credits on Runpod. The self-hosted equivalent is the next section.

## Guaardvark, locally

[Guaardvark](https://github.com/Kwik-Dev/guaardvark) is the local generation box: ComfyUI, LLMs, audio and
the art pipeline behind `biscuit-comes-home`. It is a separate project with its own install, and it is
what the CLI's script set talks to when you ask for a render. Its own page is
[Guaardvark]({{% relref "/oss/guaardvark" %}}) — the fork, its branch, and where the documentation lives.

```bash
# in a guaardvark checkout
./start.sh          # first run installs; UI → http://localhost:5173
```

| what | where |
|---|---|
| API | `http://localhost:5000`, and **`5055` on macOS** (`start.sh` writes `FLASK_PORT=5055`) |
| health | `/api/health` |
| Web UI | `http://localhost:5173` |
| MCP (agents) | `python -m backend.mcp http` → `127.0.0.1:8788/mcp`, loopback by default |
| auth | `X-API-Key` header; `GUAARDVARK_API_KEY` in clients |

Its own client resolves the server from `GUAARDVARK_SERVER` / `LLX_SERVER`, then
`~/.guaardvark/runtime.json` (written by `start.sh`), then `FLASK_PORT` in the repo `.env`, then
`~/.guaardvark/cli.json`. The console script is named `guaardvark`.

The CLI's embedded scripts do **not** share one variable name, which is the trap to know about:

| script | variable | default |
|---|---|---|
| `share/scripts/render_pages.py` | `GUAARDVARK_SERVER` | `http://127.0.0.1:5055` |
| `share/scripts/render_local.py` | `GUAARDVARK_URL` | `http://localhost:5055` |
| `share/scripts/upscale_plates.py` | `GUAARDVARK_CLI` | the `guaardvark` binary on `PATH` |
| `share/scripts/render_local.py` | `GUAARDVARK_VIDEO_DIR` | a developer path — **set this** |

So on anything that is not a Mac with Guaardvark on 5055, set the whole set explicitly:

```bash
export GUAARDVARK_SERVER=http://127.0.0.1:5000      # render_pages.py
export GUAARDVARK_URL=http://127.0.0.1:5000         # render_local.py
export GUAARDVARK_CLI=/path/to/venv/bin/guaardvark  # upscale_plates.py
export GUAARDVARK_VIDEO_DIR=$HOME/guaardvark/data/uploads/Videos
export GUAARDVARK_API_KEY=…                         # if the server requires one

kwik script run render_pages p1 --dry-run          # positional pages; also --all, --force
kwik script run render_local --page p1 --list      # what is pending
```

Both `render_pages.py` and `render_local.py` also take a `--server <url>`, which wins over the
environment variable for that one run.

`GUAARDVARK_VIDEO_DIR` is the one with no sane default: it points at the directory the server writes
finished videos into, and the CLI reads them from the filesystem rather than downloading them. Leave it
unset and `render_local` looks in a path from the developer's machine that does not exist on yours.

A book that needs no generation — the whole of `kwik new`, `kwik run`, the editor, pages, layers,
commands, assets, `psd`, `icon`, `ogv`, `record` — never calls Guaardvark at all.

## For a fork: the hardcoded coordinates

A handful of strings are not configurable by design, because there is exactly one of each. They are the
complete list a fork has to edit:

| file | what |
|---|---|
| `kwik5-CLI/lua/lib/release.lua` | `M.OWNER = "Kwik-Dev"` — the account every release channel lives under; `M.API` if you mirror GitHub itself |
| `kwik5-CLI/lua/lib/cloud.lua` | `M.DEFAULT_ENDPOINT` — the one line that moves the cloud host |
| `kwik5-document/hugo.toml` | `baseURL` (localhost already) and `params.editURL`, which points "edit this page" at `Kwik-Dev/kwik5-document` |
| `kwik5-guides/guides/` | its own `baseURL`, passed on the command line by the deploy lane |

`KWIK_TEST_RELEASE_API` also replaces `api.github.com` for release lookups, but it is a **test seam** —
unset by default, mentioned nowhere in help or the README, and a fork should change `M.API` instead of
depending on it.
