---
title: "Internals"
chapter: true
weight: 20
translation: pending
translation_note: English body; Japanese pending
---

## Architecture

```text
kwik5-CLI/
├── cmd/kwik/main.go        Go host: VM, embed, preload, exit code
├── host/                   exec.go fs.go http.go platform.go json.go host.go
├── preload.go              embeds lua/ and registers the modules
├── lua/
│   ├── cli.lua             dispatch + exit-code contract
│   ├── lib/                args log shell project sim release
│   └── commands/           new update run doctor version help
├── kwik                    built binary (gitignored)
├── SPEC.md                 locked decisions, verified background, open questions
└── ISSUES.md               known defects
```

The Go side is deliberately dumb: it owns the VM, the embed, and OS primitives.
Subcommand behavior, option parsing, messages, prompts and exit codes are Lua.
Adding a command means adding a `.lua` file.

## Host API (Go → Lua)

| Lua | Behavior |
|---|---|
| `kwik.platform()` | `{os="darwin"\|"windows"\|"linux", arch=...}` |
| `kwik.exec(cmd, opts)` | `{code, stdout, stderr}` — non-streaming; `opts.cwd`, `opts.env` |
| `kwik.exec_stream(cmd, opts)` | streams child output to the terminal (used for installers and `run --follow`); `opts.log` tees it into a file; returns `code` |
| `kwik.spawn(cmd, opts)` | starts a detached process, does not wait; `opts.log` redirects its stdout+stderr into a file |
| `kwik.fs.exists/read/write/mkdir/rm_rf/copy_tree/list` | cross-platform filesystem primitives |
| `kwik.fs.stat(path)` | `{bytes, dir, mtime}` — size a tree without reading it (`list` gives names, not sizes) |
| `kwik.image.info(path, opts)` | `{width, height, format, colours}` or nil, err — Go's decoders; `opts.colours=false` skips the slow pass. Lua 5.1 cannot decode a multi-megapixel PNG |
| `kwik.http.download(url, dest, opts)` | progress, optional `sha256` verify |
| `kwik.http.request(method, url, opts)` | one request; returns `{status, ok, headers, body}`; a table body is JSON-encoded (`Content-Type: application/json`); a non-2xx status is a result, not an error |
| `kwik.simulator_path()` | resolved Simulator path, or `nil` |
| `kwik.skins_dir()` | `~/Library/Application Support/Corona/Simulator/Skins` |
| `kwik.env(name)` / `kwik.host_version()` / `kwik.asset(name)` | env, version, embedded file access |
| `kwik.json_encode/decode` | used for the manifest and release metadata |

`gopher-lua`'s `os`, `io`, `string`, `table`, `math` libs stay open. Commands
should prefer `kwik.fs.*` over shelling out to `cp`/`rm` so Windows keeps working.

Probing an external tool is `lib.shell.which(name)` (Lua), **not** `shell.available`:
the latter runs `<name> --version`, which `ffmpeg`/`ffprobe` reject, so it reports a
false negative — that bug is why `kwik asset html` once dropped every duration.

## Development

The Lua scripts are embedded in the binary, so iterate on them without rebuilding:

```bash
$K --lua-dir lua version      # runs lua/ from disk instead of the embedded copy

# prove it: edit a message, rerun, no build step
sed -i '' 's/print("kwik " .. version)/print("DEV kwik " .. version)/' lua/commands/version.lua
$K --lua-dir lua version
git checkout lua/commands/version.lua
```

Go changes still need `go build ./cmd/kwik`. `--lua-dir` validates its argument:
`--lua-dir /nope` fails with a clear message and exit 10.

## Automated tests

```bash
go test ./...                           # the Go unit/contract tests
go test ./... -v                        # per-case output
go test -run TestCopyTree -v ./host     # a single group
go vet ./...
```

The Go tests live in `test/go/` (embed, scaffold, interact, screenshot, image)
alongside the `host/` package tests. They cover the host syscall surface
(`fs.copy_tree` merge semantics, `exec` exit codes, `cwd`, env-override
precedence, `spawn`, JSON encoding rules, Simulator/skins discovery,
`http.request`), and the Lua contracts (`lib/args` parsing, the manifest round
trip, the exit-9 structured failure, `cli.main` dispatch and exit codes,
`PreloadLua` from `--lua-dir`, `lib/scaffold`: index parsing/merging, scene
rendering, the class-sibling rule, the no-overwrite and dry-run rules).

The Lua specs are a separate three-layer set — recipes (`test/specs/`), internal
contracts (`test/internal/`) and the Simulator e2e suite (`test/e2e/`) — run by
`kwik test`, which is documented under [Running a project]({{% relref "/kwik_CLI/run" %}}).

## Implementation status

| Area | State |
|---|---|
| Go host (`host/`): `exec`, `spawn`, `fs.*`, `http.download`, simulator/skins discovery, `json`, args | done |
| Embedded Lua loading (`embed.go`, `cmd/kwik/main.go`) + `--lua-dir` | done |
| `cli.lua` dispatch, aliases, exit-code contract | done |
| `kwik version` (+ `--json`), `kwik help` | done |
| `kwik doctor` (environment, project, release channel; `--offline`) | done |
| `kwik run` (pre-flight + detached launch, `--console`, `--follow`, output log) | done — launch verified with a stand-in command |
| `kwik run --editor` (scale, skin, singleton, refresh, activate, open-log) | done |
| `kwik new` (clone → strip → modules → exporter → manifest → git) | done, verified end-to-end |
| `kwik update` (installer, `--exporter`, manifest, `--dry-run`) | done |
| `kwik book` / `kwik page`: bare nouns list, `new` / `add` create | done |
| Modify / remove: `layer set`, `page` / `layer` / `book remove` | spec'd, not implemented |
| Rename: `book` / `page` / `layer rename` | spec'd, not implemented |
| B1/B2 failure diagnosis (`release.diagnose_install_failure`) | done |
| `--json` for `doctor` / `update` | not yet (only `version`, `new`) |
| `--yes` | parsed, no prompts exist yet |
| `kwik update --no-skins` | not implemented; needs script support |
| Windows / Linux paths | not exercised |

## Verification runs

| Command | Result |
|---|---|
| `kwik new TestBook4 --template <local clone with B1 fixed>` | exit 0 — modules installed (plugin `20260518-1743`), exporter 26,416,585 B, `.kwik/project.json` written, `git status` clean, one initial commit |
| `kwik doctor TestBook4` | exit 0, every check `ok` |
| `kwik new TestBook4` (again) | exit 3 (target not empty) |
| `kwik update TestBook4 --dry-run` | exit 0 |
| `kwik run <dir with no manifest>` | exit 9 |
| `kwik bogus` / `kwik new` (no name) | exit 1 |

## Distribution

Single static binary `kwik`; `go install github.com/Kwik-Dev/kwik5-CLI/cmd/kwik@latest`;
GoReleaser on tag → GitHub Releases (macOS first); Homebrew tap; `install.sh`.

> The repository `Kwik-Dev/kwik5-CLI` is **public** — the whole CLI is OSS (siteground D2), so
> `go install` and the `install.sh` one-liner work without an account.
