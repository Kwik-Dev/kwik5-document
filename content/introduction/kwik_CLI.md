---
title: "Kwik CLI / Installation"
chapter: true
weight: 6
---

# Install & Setup

## Build

```bash
cd kwik5-CLI
go build -o kwik ./cmd/kwik

K=$PWD/kwik    # shorthand used throughout this page
```

The Lua scripts are embedded in the binary, so nothing else has to be installed.
Go changes still need `go build ./cmd/kwik`.

## Verify the installation

After building, run `version` and then `doctor`. Together they confirm the binary
works and the machine is ready to create a project.

```bash
$K version ; echo "exit=$?"
$K help
$K doctor ; echo "exit=$?"
```

### `kwik version`

Prints the CLI version, the embedded Lua API version, and — inside a project —
the template commit and installed plugin tag from the manifest. It does not need a
project to run.

```bash
$K version
$K version --json          # machine-readable
```

### `kwik doctor`

Checks three things: the environment, the project, and the release channel. Run
outside a project it warns rather than fails, so it is safe to use as a first
smoke test.

```bash
$K doctor                  # inside or outside a project
$K doctor --offline        # same, skipping the GitHub check
$K doctor MyBook           # check a specific project
$K doctor MyBook --solar2d /nonexistent ; echo "exit=$?"   # 2
```

A healthy run outside a project should report `git is available`, your Simulator
path, then `warn . is not a kwik project`, and finish with `no problems found`
and `exit=0`.

Each check is printed as `ok` / `fail` / `warn` with the fix:

| Check | Fail condition |
|---|---|
| `git` on PATH | missing → exit 2 |
| Project valid | no `.kwik/project.json` → exit 9 (or `warn` when run outside a project) |
| Template tree intact | `Solar2D/main.lua` missing |
| Modules installed | `Solar2D/lua_modules/kwiksher/kwik.lua` missing |
| Module version vs manifest | mismatch → `warn` |
| Skins installed | a skin file missing from the Simulator skins dir → `warn` |
| Simulator available | path not found or not executable → `fail` |
| GitHub API reachable; latest release has a usable plugin asset | unreachable → `warn`; asset absent → `fail` |
| Exporter `.ccx` present in `UXP/` | missing → `warn` |

Exit 0 means healthy; exit 2 means at least one check failed.

The Simulator is located in this order: `--solar2d <path>` → `KWIK_SOLAR2D_PATH`
→ the path remembered in the manifest → the platform default. When it finds
nothing, `doctor` prints every candidate it looked for.

## Create your first project

Once `doctor` is clean, create a project:

```bash
mkdir -p ./kwik-test && cd ./kwik-test
$K new MyBook --no-exporter ; echo "exit=$?"
```

`--no-exporter` skips the ~25 MB `.ccx` download, so the project is ready in about
a minute instead of four. See [Creating a project]({{% relref "kwik_CLI/new" %}})
for the expected output and how to verify what was produced.

## Next

- [Commands]({{% relref "kwik_CLI/commands" %}}) — the full command surface
- [Creating a project]({{% relref "kwik_CLI/new" %}}) — `kwik new` in detail
- [Troubleshooting]({{% relref "kwik_CLI/troubleshooting" %}}) — exit codes and fixes
