---
title: "Troubleshooting"
chapter: true
weight: 19
translation: pending
translation_note: English body; Japanese pending
---

## Exit codes

| Code | Meaning |
|---|---|
| 0 | success |
| 1 | usage error / unknown command |
| 2 | `doctor` found a failure |
| 3 | target exists / conflict (`--force` merges into it without overwriting) |
| 4 | network / GitHub API failure |
| 5 | release has no usable plugin asset |
| 6 | `git` missing or clone failed |
| 7 | Simulator not found |
| 8 | module install failed |
| 9 | not a kwik project (no manifest) |
| 10 | internal error (a CLI bug — please report it) |

Every failure prints the cause and the next command:

```bash
$K new MyBook       ; echo "exit=$?"   # 3  target not empty
$K new T2 --dry-run ; echo "exit=$?"   # 0  prints the plan, touches nothing
$K new Bad --branch nope ; echo "exit=$?"   # 6  clone fails
$K new              ; echo "exit=$?"   # 1  no name
$K bogus            ; echo "exit=$?"   # 1  unknown command
$K run /tmp         ; echo "exit=$?"   # 9  not a kwik project
$K update /tmp      ; echo "exit=$?"   # 9
$K version --json
$K doctor MyBook --solar2d /nonexistent ; echo "exit=$?"   # 2
```

Worth trying on purpose — a broken template script is *diagnosed* rather than
reported as a network error:

```bash
$K new Broken --template https://github.com/Kwik-Dev/kwik5-project-template.git \
              --branch 20260513-1931
```

### `kwik cloud` uses a different table

The table above is right for **every command except `kwik cloud`**, which reuses the low numbers for
cloud meanings. Nothing is renumbered here; this is the same taxonomy applied to a different failure,
and the general table is unchanged for `new`, `run`, `doctor`, `update` and the rest.

| Code | `kwik cloud` means |
| --- | --- |
| 1 | usage error: unknown subcommand, a missing `--book`/`--page`, no key given |
| 2 | the key was rejected — `401`, *"that key is not a licence key"* |
| 3 | not signed in (`cloud status`), or a `--dry-run` refusal naming what a render still needs |
| 4 | unreachable, **or** `503` `licence_check_unavailable` — in both cases retrying is correct |
| 5 | refused: `402` insufficient credits, `409` conflict, `400` rejected, any other failed call |
| 6 | no such job (`cloud job <id>` → `404`) |
| 7 | the job failed (`<id> <state>`, with the worker's error) |
| 8 | `cloud wait` timed out before the job settled |

So a bare `exit=5` from `kwik cloud render` is a refusal about **money or the request**, not the
plugin asset the general table names, and `exit=7` is a job that ran and failed, not a missing
Simulator.

## When the licence service is busy

```
$K cloud credits
kwik: the licence service is busy — retry in 889s
hint: the licence service did not answer in time; retry shortly
```

That is exit **4**, and **nothing is wrong with your key**. The Worker checks every caller against
Polar's unauthenticated validation endpoint, which allows **3 requests per second**, and the Worker's
own egress IP is shared with other tenants of its platform — so the budget can be gone for a quarter
of an hour without anybody having done anything wrong. `retry_after` is Polar's own number; the
message prints it because *"the service returned 503"* would leave you retrying blindly.

- **Do not rotate the key.** A `503` is not a verdict about it. The two messages are deliberately
different: `that key is not a licence key` (exit `2`) means `401` and a genuinely rejected key,
while `cannot check the key right now` (exit `4`) means the check itself could not run.
- **A key that worked recently usually rides it out.** The Worker remembers a successful validation
  for 24 hours, so a rate-limited minute does not lock out somebody who logged in yesterday. A key
  that has never been validated cannot be remembered, and waits like everything else.
- **Retrying is the correct response**, and waiting is better than hammering: the limit is per IP, and
every extra request spends the same budget you are waiting for.

## Project manifest

`<project>/.kwik/project.json` is mandatory, and the gate for every command except
`new` / `help` / `version`:

```json
{
  "manifestVersion": 1,
  "cli": "0.1.0",
  "project": "MyBook",
  "createdAt": "2026-09-28T19:45:00Z",
  "updatedAt": "2026-09-28T19:45:00Z",
  "template": { "repo": "Kwik-Dev/kwik5-project-template", "ref": "develop", "commit": "49c3676e" },
  "plugin":   { "tag": "20260518-1743" },
  "exporter": { "file": "UXP/com.kwiksher.kwik5.exporter_PS.ccx" },
  "solar2d":  { "path": "/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator",
                 "log": ".kwik/logs/simulator.log" }
}
```

It is ignored by Solar2D. Any command other than `new` / `help` / `version` that
does not find it exits 9 with
`not a kwik project — create one with: kwik new <name>`.

## Notes and rough edges

- **`new` writes outside your project.** Module installation runs the CLI's own
  native installer, which installs 4 skin files into the global
  `~/Library/Application Support/Corona/Simulator/Skins`.
- **The `.ccx` and the run log are gitignored.** `kwik new` appends `UXP/*.ccx`
  (the ~25 MiB exporter bundle) and `.kwik/logs/` to the project's `.gitignore`
  before the initial commit, so neither lands in git and `kwik update --exporter` /
  `kwik run` never dirty the tree. The **manifest stays tracked**: `kwik update`
  reporting it as modified is accurate, since it records the plugin tag and
  digest.
- **The plugin tarball is published manually.** `kwik5-project-template`'s release
  workflow does not build or upload it, so a future release can omit it; `doctor`
  and the failure diagnosis both catch that case.
- **`kwik run` launches the Simulator detached.** The launch path is verified with
  a stand-in command (`--solar2d /bin/echo`): the log captures the exact argv,
  `--follow` streams and tees, and the tree stays clean. What has *not* been
  observed is the Simulator actually rendering a project.
- **`--force` cannot replace an existing file**, including a stale template
  script — repairing such a project needs the file removed by hand.
- **Not implemented yet:** `--json` for `doctor` / `update`, `--yes` (no prompts
  exist), `--force` / `--no-skins` for `update`, `page remove` / `book remove` and
  the book/page/layer **rename** commands, and WSL path translation (Windows is
  usable from WSL — see [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}})).
  (`kwik layer` — `list`, `add`, `set`, `remove` — is implemented:
  [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}),
  [Layer properties]({{% relref "/kwik_CLI/props" %}}),
  [Removing things]({{% relref "/kwik_CLI/remove" %}}).)

## Platform matrix

| Platform | v1 |
|---|---|
| macOS (arm64/amd64) | primary, tested — Simulator at `/Applications/Corona/` |
| Windows | **WSL only** — Linux CLI inside WSL launching the Windows Simulator; PowerShell and `cmd.exe` are not supported. Paths/skins differ. See [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}). |
| Linux | not supported (no Simulator) |

## Non-goals (v1)

- Installing the `.ccx` (download only).
- `create_book`-style PSD authoring in Go — [`kwik psd`]({{% relref "/kwik_CLI/utilities" %}})
  wraps the Python tool instead.
- Exporter UI automation.
- Building device binaries (Solar2D's own pipeline).
- Adopting pre-existing / hand-made clones — greenfield only.

Reimplementing module installation in Go is **no longer a non-goal**: it is done
([Utilities]({{% relref "/kwik_CLI/utilities" %}})).

## History

The template's `update_kwik.sh` / `.bat` searched release metadata for
`plugin-kwik.tgz`, but the asset has been named `kwik5-plugin.tgz` since release
`20260325-2036`, so the installer could not work.

That script-based installer is now **retired** — the CLI installs natively
([Utilities]({{% relref "/kwik_CLI/utilities" %}})), so the stale asset name can no
longer break an install.

## Next

- [Internals]({{% relref "/kwik_CLI/internals" %}})
- [Install & Setup]({{% relref "/introduction/kwik_CLI" %}})
