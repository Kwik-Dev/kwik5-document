---
title: "Running a project"
chapter: true
weight: 17
translation: pending
translation_note: English body; Japanese pending
---

```bash
$K doctor MyBook ; echo "exit=$?"        # all ok, exit 0
$K update MyBook --dry-run               # show the plan, write nothing, exit 0
$K update MyBook                         # idempotent: "modules are up to date (20260518-1743)"
$K update MyBook --exporter              # also refresh the .ccx
$K run MyBook ; echo "exit=$?"
```

## How `run` launches

```text
"<simulator>" -no-console YES <path>/Solar2D/main.lua
```

> On Windows the CLI runs inside WSL and drives the *Windows* Simulator; the
> launch line, the path form and the flags differ there. Read
> [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}) before debugging a
> Windows run.

`-no-console YES` sends `print()` to stdout rather than a GUI window, so the
output can be captured — which is the point of the log below.

`kwik run` returns as soon as the Simulator is started, and writes the Simulator's
output to a fixed path inside the project:

```text
<project>/.kwik/logs/simulator.log
```

Inside the Simulator the Kwik editor should load, and its **Skins** menu should
list `KwikEditorLandscape`, `KwikEditorLandscape2x`, `KwikEditorPortrait` and
`KwikEditorPortrait2x`.

### Three modes

| Mode | Output goes to | Returns |
|---|---|---|
| default | `.kwik/logs/simulator.log` | immediately |
| `--follow` | the terminal **and** the same log (tee'd) | when the Simulator exits |
| `--console` | the Simulator's own GUI console window | immediately |

So a coding agent can launch a project and then read the log — the path is fixed,
so it never has to be discovered or parsed out of output:

```bash
$K run MyBook
cat MyBook/.kwik/logs/simulator.log
```

A human can watch it live:

```bash
$K run MyBook --follow      # streams to the terminal; Ctrl-C detaches
# or
$K run MyBook && tail -f MyBook/.kwik/logs/simulator.log
```

`--follow` keeps working after Ctrl-C: only the CLI detaches, the Simulator keeps
running. Note that `--console` sends output to the Simulator's window, so the log
stays nearly empty in that mode. The log is rewritten on every run (not appended),
and `.kwik/logs/` is added to the project's `.gitignore` so a run never dirties
`git status`.

> The log file exists the moment `run` returns, but the child's first output lands
> a moment later — read it after a short pause, or poll for content rather than
> assume an empty file means failure.

### Pre-flight

Before launching, `run` checks in order:

- project valid (manifest present) → else exit 9
- `Solar2D/main.lua` exists
- `Solar2D/lua_modules/kwiksher/kwik.lua` exists → else refuse and suggest
  `kwik update` (this is what would otherwise trip `env.lua`'s own installer
  prompt)
- Simulator found → else exit 7 with the discovery paths tried

### `run` flags

```text
--solar2d <path>   --console   --follow   --log-file <path>
--editor   --scale <1x|2x>   --skin <name>   --singleton
--refresh <on|off>   --open-log   --no-activate   --http-server
--mode <debug|dev|prod>
```

## Editor mode (`--editor`)

The default is deliberately bare — it launches the Simulator on the project's
`main.lua` and does nothing else. Book development needs more, and
the sample books' `startSolar2D.command` already encoded that workflow, so
`--editor` reproduces it instead of inventing a second one:

```bash
$K run MyBook --editor --scale 2x      # KwikEditorLandscape2x, main.lua scale set to 2
$K run MyBook --editor --singleton     # stop running Simulators first
$K run MyBook --editor --refresh off   # disable relaunch-on-resource-change
$K run MyBook --editor --follow        # the foreground variant, streamed + logged
$K run MyBook --editor --open-log      # open the log in VS Code when it starts
```

| What it does | Flag |
|---|---|
| `defaults write …relaunchSimulatorOptionForResourceChangeNotification -int 1\|2` | `--refresh on` (default) / `--refresh off` |
| `-scale 1x`/`2x` → skin `KwikEditorLandscape` / `KwikEditorLandscape2x` | `--scale` (default `1x`) |
| patches the first `scale = N` in `Solar2D/main.lua` | implied by `--scale` |
| `pgrep` + `kill` running Simulators | `--singleton` |
| launches with `-skin <skin>` | implied |
| `osascript` brings the Simulator forward | on by default, `--no-activate` to skip |
| `code "$LOG"` | `--open-log` (opt-in) |

Three things to know before using it:

- **It edits `Solar2D/main.lua`**, a tracked file, whenever the scale differs — so
  `git status` will show it. It is idempotent: same scale, no write.
- **`--refresh` writes a machine-wide macOS default**, not a project setting.
- **`--singleton` kills Simulator processes** on this machine (only ones whose
  command line matches the Simulator binary).

`--scale` implies `--editor`. `--skin` also works on its own, so a bare run can
take a skin without the rest of the workflow. The log path stays
`.kwik/logs/simulator.log` rather than the script's `tmp.log`; pass
`--log-file tmp.log` if a tool expects that name.

### `--http-server`

The live commands — [`kwik interact`]({{% relref "/kwik_CLI/interact" %}}),
[`kwik screenshot`]({{% relref "/kwik_CLI/screenshot" %}}),
[`kwik record`]({{% relref "/kwik_CLI/record" %}}) and `kwik editor`'s live rows — need
the Simulator's HTTP server, which the template ships **off**.

`--http-server` flips the first `httpServer = <bool>` in `Solar2D/main.lua` to `true`
before launching:

```bash
$K run MyBook --http-server          # then interact/screenshot work without a hand edit
$K run MyBook --editor --http-server # composes with the editor workflow
```

It is a project edit, so it happens only when asked, is **idempotent** (a second run
writes nothing), and **refuses** a `main.lua` with no `httpServer = <bool>`
assignment (exit 3) rather than launching with a silently unreachable endpoint.

The template's `Solar2D/main.lua` has exactly one `scale = N`, so the "first
match" semantics of the script are unambiguous in practice. A project whose
`main.lua` has none fails with a clear message instead of silently doing nothing.

### `--mode`

The template's `Scripts/toggle_mode.command` (mac) and `toogle_mode.bat` (win)
flipped a book between development and production by editing **two files**, and
the pair has to move together — a production book at the adaptive content scale
is not a production layout, and an adaptive one inside the letterbox is not a
development one. `--mode` is that pair, as one flag:

| `--mode` | `env.mode` in `Solar2D/main.lua` | `scale` in `Solar2D/config.lua` |
| --- | --- | --- |
| `debug` | `debug` | `adaptive` |
| `dev` | `development` | `adaptive` |
| `prod` | `production` | `letterbox` |

```bash
$K run MyBook --mode prod            # env.mode="production" + config.lua scale="letterbox"
$K run MyBook --mode dev --editor    # back to development, adaptive, in the editor
$K run MyBook --mode prod --follow   # look at the production build, streamed
```

The long names are accepted too (`--mode production`, `--mode development`),
because those are what `env.mode` actually contains.

Four things to know:

- **It is two files, or neither.** Both are read and validated before either is
  written, so a project whose `config.lua` has no `scale = "…"` keeps the
  `main.lua` it had (exit 3) rather than landing in half a mode.
- **It is line-anchored.** Only a line that *begins* with the field changes, so
  the template's commented-out alternatives (`-- env.mode = "production"`, `--
  scale = "letterbox"`) are left alone. A file with no such line, or with more
  than one, is refused — which one is in force would otherwise be a guess.
- **It is idempotent.** Running the same mode twice writes nothing, so a bare
  `kwik run --mode dev` in a script does not dirty the tree every time.
- **It edits tracked files**, so `git status` will show `Solar2D/main.lua` and
  `Solar2D/config.lua`. That is the point: the mode is a property of the book,
  committed with it, not a flag the Simulator carries.

A misspelled mode is a usage error (exit 1) and is rejected before anything is
written.

## Running the specs

```bash
$K test                      # the recipes in test/specs/ and the internal specs
$K test test/e2e             # the end-to-end suite (needs a real Simulator)
$K test --dir <path>         # a specific directory
$K test --verbose            # per-case output
$K test --json               # machine-readable results
$K test --lunatest <path>    # an explicit lunatest library
```

`kwik test` runs the specs headlessly inside the binary. It discovers `*_spec.lua`
recursively under the default dirs (`test/specs`, then `test/internal`), or under
the files / `--dir` you pass, puts each spec's dir on `package.path`, and exits 1
on failure.

There are three layers of test:

| Layer | Where | What it is |
|---|---|---|
| **recipes** | `test/specs/` | lunatest suites that reproduce the reference sample books (`animation`, `interaction`) end to end |
| **internal** | `test/internal/` | the CLI's own contracts, with no reference book (args, help, interact `--dry-run`, the asset reader) |
| **e2e** | `test/e2e/` | the real Simulator. Deliberately **not** in the default scan — run it with `kwik test test/e2e` |

The Go unit/contract tests are separate: `go test ./...` (embed, scaffold,
interact, screenshot, image). Run the reference recipes that assert against the
sample books with `KWIK_SAMPLE_BOOKS` set; a suite that needs it skips cleanly
without it.

## Updating a project

```bash
$K update MyBook --dry-run               # show the plan, write nothing, exit 0
$K update MyBook                         # idempotent; rewrites the manifest
$K update MyBook --exporter              # also re-downloads the .ccx into UXP/
```

`kwik update` verifies the project, then runs the **native installer**
([Utilities]({{% relref "/kwik_CLI/utilities" %}})): it resolves the release,
verifies the asset's sha256, swaps `Solar2D/lua_modules/kwiksher`, installs the
Simulator skins, and records `plugin.digest`. `--exporter` also re-downloads the
`.ccx` into `UXP/`, and the manifest is rewritten with a before/after summary
(`plugin 20260513-1931 → …`).

`--tag <tag>`, `--force` and `--no-skins` come from the native installer; the removed
`--installer` is a **usage error**, not ignored. `--dry-run` writes nothing and
resolves nothing — `kwik install --dry-run` is the preview that looks the release up
and shows its digest.

## Next

- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}})
- [Internals]({{% relref "/kwik_CLI/internals" %}})
