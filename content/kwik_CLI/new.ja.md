---
title: "Creating a project"
chapter: true
weight: 4
translation: pending
translation_note: English body; Japanese pending
---

Run this **outside** the repo, in a scratch directory:

```bash
mkdir -p ./kwik-test && cd ./kwik-test
$K new MyBook --no-exporter ; echo "exit=$?"
```

Expected output:

```text
==> creating ./MyBook from https://github.com/Kwik-Dev/kwik5-project-template.git@develop
Cloning into './MyBook'...
 ok cloned ./MyBook (<sha>)                    <- 49c3676e or newer
 ok removed .github, img, UXP/kwik-exporter, .git
==> installing modules (downloads the latest plugin release)
Installation complete. Plugin version: 20260518-1743
 ok modules installed
 ok wrote .kwik/project.json
 ok initialised a fresh git repository
 ok project ./MyBook is ready
exit=0
```

`--no-exporter` skips the ~25 MB `.ccx` download, so a project is ready in about
a minute instead of four.

Then check what it produced:

```bash
ls MyBook/                                       # .github, img, UXP/kwik-exporter are gone
cat MyBook/.kwik/project.json                    # template ref+commit, plugin tag
git -C MyBook status --porcelain                 # MUST be empty
git -C MyBook log --oneline                      # exactly one commit
ls MyBook/Solar2D/lua_modules/ | wc -l           # 40
ls -l MyBook/Solar2D/lua_modules/kwiksher/kwik.lua
```

## What `new` does, step by step

1. Resolve the target `./<name>` (or `--dir`). Refuse if it exists and is
   non-empty → exit 3. With `--force`, merge into it instead (see below).
2. `git clone --depth 1 --branch <ref> <template-url> <dir>` (default ref:
   `develop`).
3. Strip `.git`, `.github/`, `img/`, `UXP/kwik-exporter/`.
4. `git init && git add -A && git commit -m "kwik: new project <name>"`.
   `--git=keep` keeps the template history and renames its `origin` to `template`, so a
   push cannot target the template; `--git=none` removes it and does not re-init.
5. Install modules: the **native installer** ([Utilities]({{% relref "/kwik_CLI/utilities" %}})),
   without an approval prompt — `kwik new` is the request. Records
   `plugin.tag` / `plugin.digest` in the manifest.
6. Download the exporter `.ccx` into `<dir>/UXP/` unless `--no-exporter`.
7. Write `<dir>/.kwik/project.json`.
8. Print next steps: `kwik run <dir>`, where to find the `.ccx`, how to open the
   exporter.

The initial commit is created **last**, after the exporter download and the
manifest write, so `kwik new` leaves a clean `git status`. Consequence:
`.kwik/project.json` and the `.ccx` are tracked (the `.ccx` is ~25 MiB), and
`kwik update` will show `.kwik/project.json` as modified — which is accurate,
since it records the plugin tag.

`kwik run` writes `<project>/.kwik/logs/simulator.log`, which would otherwise
dirty the tree, so `new` appends `.kwik/logs/` to the project's `.gitignore`
(idempotently) and the initial commit picks it up. The manifest itself stays
tracked.

Idempotency: `new` twice into the same path is refused (exit 3) unless `--force`.

## `new` flags

| Flag | Default | Meaning |
|---|---|---|
| `--dir <path>` | `./<name>` | Target directory |
| `--branch <ref>` | `develop` | Template branch/tag |
| `--template <url>` | Kwik-Dev/kwik5-project-template | Override template (dev/testing) |
| `--tag <tag>` | — | Pin one plugin release (native installer) |
| `--git <mode>` | `reinit` | `reinit` \| `keep` \| `none` |
| `--no-modules` | off | Skip the module install step |
| `--no-exporter` | off | Skip the `.ccx` download |
| `--force` | off | Allow a non-empty target; merges without overwriting |
| `--yes` | off | Non-interactive; assume yes |
| `--json` | off | Machine-readable result on stdout |
| `--dry-run` | off | Print the plan, change nothing |

## Creating into a directory that already has files (`--force`)

Without `--force` a non-empty target is refused (exit 3). With it, the template is
**merged** in instead of cloned over, so nothing already there is touched:

```bash
mkdir -p ~/kwik-test/existing/img && echo mine > ~/kwik-test/existing/README.md
$K new Proj --dir ~/kwik-test/existing --force --no-exporter

# ==> merging the template into ... (existing files are kept)
#  ok added 11 missing top-level entries from 49c3676e
#     kept existing: README.md, img
#  ok removed .github
```

`git clone` refuses a non-empty destination, so `--force` does not clone into the
target. It clones into a temporary sibling directory
(`<dir>.kwik-template-tmp`, removed afterwards) and merges in only the top-level
entries the target does not already have.

What is guaranteed:

- an existing top-level entry is **never overwritten, merged into or deleted** —
  your `README.md` and your `img/mine.png` survive, and an existing `img/` is not
  stripped (it is yours, not the template's)
- `.git` is never copied from the template, and an existing `.git` is never
  removed, and never committed into: `--force` into a repository leaves its
  history alone and says so
- `.github/`, `img/` and `UXP/kwik-exporter/` are stripped only when the merge
  just added them
- if the target has no repository, one is still created, and the initial commit
  covers everything the run produced

Two consequences worth knowing:

- `--force` **cannot replace an existing file** — including a stale template
  script — but there is no installer script to go stale any more.
- The manifest records the freshly cloned template commit even when older
  template files were kept, so it can overstate what is on disk after a merge.

## Dry run

```bash
$K new T2 --dry-run ; echo "exit=$?"     # 0 — prints the plan, touches nothing
$K new Bad --branch nope ; echo "exit=$?"  # 6 — clone fails
$K new ; echo "exit=$?"                    # 1 — no name
```

## Next

- [Books and pages]({{% relref "/kwik_CLI/book_page" %}})
- [Running a project]({{% relref "/kwik_CLI/run" %}})
