---
title: "Configuration files"
weight: 23
translation: pending
translation_note: English body; Japanese pending
---

`kwik` has no interactive configuration and no `kwik config` command. Everything it remembers is in
files, and there are four of them — two that belong to a project, two that belong to the exporter.

| file | lives in | belongs to |
| --- | --- | --- |
| `.kwik/project.json` | the project | `kwik` — the manifest, and the only file that makes a directory a project |
| `cloud.json`, `jobs.json` | the support directory, outside every project | `kwik cloud` — the licence key, the endpoint, and the jobs this machine submitted |
| `kwikconfig.json` | a PSD folder | Kwik Exporter — which PSDs, and where the Solar2D project goes ([The exporter]({{% relref "/kwik_CLI/exporter" %}})) |
| `kwik.json` | the panel's own UXP data folder | Kwik Exporter — which project to open at startup |

## `.kwik/project.json`

The manifest. `kwik new` writes it, `kwik doctor` reads it, and every command that needs to know
"what is pinned here" goes through it — a directory without it is not a project, and `kwik` says so
with exit **9** rather than guessing.

A file `kwik new` wrote (version 0.1.0), verbatim apart from the paths:

```json
{
  "manifestVersion": 2,
  "project": "my-book",
  "cli": "0.1.0",
  "createdAt": "2026-12-04T03:48:50Z",
  "updatedAt": "2026-12-04T03:48:50Z",
  "template": {
    "repo": "Kwik-Dev/kwik5-project-template",
    "ref": "develop",
    "commit": "a7a8df5d0d41b0a4a281f833c608ae8ae91748d2",
    "url": "https://github.com/Kwik-Dev/kwik5-project-template.git"
  },
  "plugin": {
    "repo": "Kwik-Dev/kwik5-plugin",
    "tag": "20261127-1200",
    "digest": "e7b447e3cc7d1cf5db10bc6bdf4fdc1ddc47e76a659b6045452542082f99de39",
    "installedAt": "2026-12-04T03:48:48Z"
  },
  "exporter": { "file": "UXP/com.kwiksher.kwik5.exporter_PS.ccx" },
  "solar2d": {
    "path": "/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator",
    "log": ".kwik/logs/simulator.log"
  }
}
```

| field | means |
| --- | --- |
| `manifestVersion` | the shape. **2** is current; a **1** file is migrated in memory when read, and written back as 2 by the next command that legitimately saves |
| `project` | the project's name, as `kwik new` was given it |
| `cli` | the version of `kwik` that last wrote the file |
| `template` | the commit a `kwik new` cloned, so `kwik update` can move it forward deliberately |
| `plugin` | the installed Solar2D plugin: repo, tag, the **digest** of the file that was unpacked, and when |
| `exporter` | the `.ccx` sitting in `UXP/` — a path, not a pin: the panel is installed by double-clicking it |
| `solar2d` | the Simulator path and where its log goes. The path is *remembered*, not required: resolution is `--solar2d` → `KWIK_SOLAR2D_PATH` → this field → the platform default, and a remembered path that no longer exists falls through instead of failing |
| `createdAt`, `updatedAt` | UTC, second precision, written on save |

**A newer manifest is refused, not interpreted.** A file with `manifestVersion` higher than the binary
understands exits **9** with *"upgrade the CLI"* — the alternative is a project that silently loses a
pin because the wrong version wrote it.

**Reading never writes.** `kwik run`, `kwik doctor` and `kwik version` must not dirty a tracked file
just by looking at it, so the v1 → v2 migration happens in memory and is persisted only by the next
command that saves anyway.

Everything else under `.kwik/` is generated and stays out of the tree: `logs/` (the Simulator's output,
`.kwik/logs/simulator.log`), `exporter/` (the panel's mailbox), `scenes/` (what `kwik cloud` submits),
and the `UXP/*.ccx` bundle, which is ~25 MB.

> **Known issue, verified on 0.1.0.** The project template's `.gitignore` contains `.kwik/`, which
> ignores the manifest along with the generated files — so a fresh `kwik new` does *not* commit
> `.kwik/project.json`, although the CLI and the guides treat it as part of the project. Until that line
> is narrowed to the generated subdirectories, `git add -f .kwik/project.json` if you want the pins in
> your repository.

## `cloud.json`, and `jobs.json` beside it

The cloud client's state: the licence key, the endpoint it belongs to, and when it was stored. The file
is `chmod 600`; the directory is created with the ordinary permissions of a `mkdir -p`, so the key is
protected by its own mode only.

| OS | directory |
| --- | --- |
| macOS | `~/Library/Application Support/kwik/` |
| Linux, Windows | `~/.config/kwik/`, or `$XDG_CONFIG_HOME/kwik/` |

`KWIK_HOME` overrides the directory outright — the one variable a CI job or a second profile needs.

```json
{
  "key": "polar_…",
  "endpoint": "https://kwik5-cloud-api-stage.kwiksher.workers.dev",
  "saved_at": "2026-12-03T09:12:44Z"
}
```

`kwik cloud login` writes it and prints the path; `kwik cloud logout` empties and removes it;
`kwik cloud status` prints the endpoint and a fingerprint of the key, never the key. Nothing else on
the machine reads it, and it deliberately does **not** live inside a project — `.kwik/` is a directory
people commit.

### Entering the key

`kwik cloud login` asks for the key on the terminal with echo off, so it is not in the scrollback and
not in a screen recording. The prompt belongs to the CLI process itself (`kwik.prompt_secret`, over
`charmbracelet/x/term`), not to a shell helper, which is why it behaves the same in a terminal, an
editor's terminal pane and the TUI.

When stdin is **not** a terminal — a pipe, a CI job, an agent — the prompt cannot read anything, and
says which flag does work instead of returning an empty key:

```
kwik: stdin is not a terminal — pipe the key instead: kwik cloud login --key-stdin
```

`--key-stdin` reads one line from stdin:

```bash
pbpaste | kwik cloud login --key-stdin             # macOS: from the clipboard, never argv
printf '%s\n' "$KWIK_KEY" | kwik cloud login --key-stdin
kwik cloud login --key-stdin < /run/secrets/kwik   # a mounted secret
```

There is deliberately **no** `kwik cloud login <key>` form: an argument lands in your shell history
and in `ps` for every user on the machine — the two places a licence key must not be.

`login` validates the key against `GET /v1/credits` **before** it writes anything, so a rejected key
leaves the old `cloud.json`, and the old key, exactly as they were. When the *service* cannot answer
rather than the key being refused, `login` says so — see
[when the licence service is busy]({{% relref "/kwik_CLI/troubleshooting" %}}#when-the-licence-service-is-busy).

### What `kwik cloud logout` does not do

It is a local `rm`, and nothing more — worth knowing before you treat it as the end of a key.

| after `kwik cloud logout` | what happens |
| --- | --- |
| `cloud.json` | blanked to `{}` first, then unlinked, so the key is not left in a stale file |
| `jobs.json`, `keys/device.json` | **stay.** The device key is the seal key, not the account |
| the key itself | **still valid** at Polar and the Worker. Logout is not revocation |
| `kwik cloud status` | exits **3**, “not signed in” |

- **A key you logged out of is a key that still spends.** Anyone holding a copy — a backup, a
  screenshot, another machine — keeps buying credits with it. If it leaked, re-issue it at
  [the credits page](https://kwiksher.com/cloud/credits/), `kwik cloud login` the new one, and only
  then look at `kwik cloud credits`. Rotating first is what stops the drain.
- **`KWIK_HOME` decides which file logout clears.** With it set, logout removes
  `$KWIK_HOME/cloud.json` and leaves the default profile's key exactly where it was — which is also
  why a second profile is safe to test against a local server.
- **One profile can be signed out while the machine is not.** After a logout, `kwik cloud status`
  failing is proof about *that* directory only; the TUI's cloud pane and any shell with a different
  `KWIK_HOME` resolve their own `cloud.json`.
- **`rm` is the same thing.** Delete the file by hand (see the table above for the path) and `status`
  answers the same way.

## Environment variables `kwik` reads

| variable | what it changes |
| --- | --- |
| `KWIK_HOME` | the support directory above, so a whole second identity fits in one shell |
| `KWIK_CLOUD_URL` | the cloud endpoint for this shell, overriding the stored one (it is stripped of a trailing slash so the two forms cannot disagree) |
| `KWIK_SOLAR2D_PATH` | the Simulator, second in the resolution order |
| `KWIK_NO_DOWNLOADS=1` | `kwik setup` treats as *skip*: nothing is installed, whatever the flag said |
| `KWIK_FEED_URL` | where the update feed (`versions.json`) is read from — a mirror, or a test server |
| `KWIK_UXP_PLUGINS_STORAGE` | where Photoshop keeps UXP plugins, when the platform default is wrong |

`KWIK_INSTALL_DIR` is not one of them: `install.sh` reads it, the CLI never does. `KWIK_MODEL_DIR` and
`HF_HOME` belong to the weight menu `kwik setup` does not have yet — see
[The toolchain `kwik setup` asks about]({{% relref "/oss/toolchain" %}}).

## What is not here

`book.yaml` is the *template's* file — canvas, cast, placement, art direction — not the CLI's; the
project template documents it, and [Assets](https://kwiksher.com/cloud-sandbox/guides/11-assets/) shows
how the pipeline consumes it. `build.settings` and `config.lua` are Solar2D's, documented under
[Install & Setup]({{% relref "/introduction" %}}).
