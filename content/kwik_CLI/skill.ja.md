---
title: "Agent skill"
chapter: true
weight: 21
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** The skill lives in the CLI repo at
> `.pi/skills/kwik-cli/` — `SKILL.md` plus `install-skill.sh`.

`kwik` ships as an **agent skill**, so a coding agent can drive the CLI headlessly
without reading the whole specification. It teaches the operational workflow —
setup, project/book/page/layer/command CRUD, the exit-code taxonomy, the global
flags, interaction/screenshot/record, and the gotchas.

It is distinct from the repo's `kwik-spec-authoring` skill, which is about writing
test recipes.

## The two files

```text
.pi/skills/kwik-cli/SKILL.md          the skill (frontmatter + instructions)
.pi/skills/kwik-cli/install-skill.sh  one-command installer
```

A skill is just a **directory containing `SKILL.md`**. Any harness that discovers
`<skills-dir>/<name>/SKILL.md` can use it.

## Installing the skill

A skill is discovered from a skills directory. Pi loads from:

- **Global** — `~/.pi/agent/skills/`, `~/.agents/skills/`
- **Project** (after trust) — `.pi/skills/`, `.agents/skills/` in cwd or an
  ancestor

So it is already discoverable inside the CLI repo via `.pi/skills/` (a trusted
project). To make it **global**, run the installer:

```bash
# default: ~/.pi/agent/skills/kwik-cli
.pi/skills/kwik-cli/install-skill.sh

# anywhere, e.g. a shared agents dir
.pi/skills/kwik-cli/install-skill.sh --dir ~/.agents/skills/kwik-cli

# symlink instead of copy (dev-friendly, stays in sync with the repo)
.pi/skills/kwik-cli/install-skill.sh --link

# list known harness dirs
.pi/skills/kwik-cli/install-skill.sh --targets
```

| Directory | Harness |
|---|---|
| `~/.pi/agent/skills/` | pi (global, preferred) |
| `~/.agents/skills/` | pi / other Agent Skills harnesses (global) |
| `~/.claude/skills/` | Claude Code |
| `~/.codex/skills/` | OpenAI Codex |
| `<project>/.pi/skills/` | pi (project-scoped; committed, trusted projects) |
| `<project>/.claude/skills/` | Claude Code (project-scoped) |

**Other harnesses:** either drop the directory into their skills dir, or point pi's
`settings.json` at another harness's folder:

```json
{ "skills": ["~/.claude/skills", "~/.codex/skills"] }
```

**In pi, after installing:** restart, or run `/skill:kwik-cli` to force-load it.

## What the skill teaches

- **A project is `.kwik/project.json`.** Most commands need one; without it they
  exit **9**. The exceptions are `new`, `doctor`, `help`, `request`, `test`,
  `version`, and `font list` / `font fetch --target`.
- **Everything is scene + files.** `layer list` reports what a scene *names*; the
  actual layer bodies are files under `components/<page>/layers/`. `layer get`
  inspects files; `layer diff` compares against another project.
- **Additive by default.** `index.lua` is *merged*, never replaced. Generated layers
  **tile the page** (2×2 for the default `m`) unless `--x` / `--y` place one.
- **Global flags** — `--project <path>`, `--dry-run`, `--json`, `--yes` are
  cross-cutting; reuse them, never reinvent. `--json` output is deterministic.
- **Exit codes** — with the warning that **non-zero does not always mean broken**:
  `asset check` returns 3 to report inconsistencies, and `doctor` returns 2 when it
  finds a problem.
- **Gotchas** — `--lua-dir` is development-only; `page add` / `book new` lay down
  **code only**; a generated dummy image is magenta on purpose; don't run
  `kwik new` inside an existing project; and this repo has **two** test suites
  (`go test ./...` for the host/Lua-lib contract, `kwik test` for the headless
  specs).

## The skill's own workflow example

```bash
# 1. create a project (run outside the CLI repo, in a scratch dir)
kwik new MyBook --no-exporter          # ~1 min; drop --no-exporter to fetch the exporter
git -C MyBook status --porcelain       # MUST be empty (one clean commit)

# 2. a book and its first pages
kwik book new MyBook page1 page2       # default layer: bg
kwik page add MyBook page3

# 3. layers (a shape needs no asset, so it can always succeed)
kwik layer add star --book MyBook --pages page1
kwik layer add label --shape new_text --book MyBook --pages page1
kwik layer add logo --image --book MyBook --pages page1 --dummy-size l --dummy-color gray
kwik layer set star --book MyBook --pages page1 width=200 alpha=0.5

# 4. run / inspect
kwik run MyBook                        # --editor for the book workflow
kwik interact list --book MyBook --page page1
kwik screenshot shot.png
kwik record clip.mp4 --seconds 5
```

## Installing the CLI itself

Separate from the skill, the binary installs with:

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
# or: KWIK_VERSION=0.1.0 KWIK_INSTALL_DIR=$HOME/.local/bin sh install.sh
# from a checkout: go build -o kwik ./cmd/kwik
```

See [Installing kwik]({{% relref "/kwik_CLI/install" %}}).

## Next

- [Installing kwik]({{% relref "/kwik_CLI/install" %}}) — the CLI itself
- [Commands]({{% relref "/kwik_CLI/commands" %}}) — the full surface the skill summarizes
- [Utilities]({{% relref "/kwik_CLI/utilities" %}}) — `kwik install`, which the skill calls
