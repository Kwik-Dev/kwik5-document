---
title: "Kwik CLI"
chapter: true
weight: 6
translation: pending
translation_note: English body; Japanese pending
---

Kwik CLI — details

This section is the reference for the `kwik` command-line tool. Start with the
[short introduction]({{% relref "/get_started/kwik_CLI" %}}) and
[Install & Setup]({{% relref "/introduction/kwik_CLI" %}}) if you have not built
the binary yet.

`kwik` creates and runs Kwik 5 Solar2D projects. It is a small Go binary that
hosts **gopher-lua** and embeds all command logic as Lua scripts. Go provides
only a syscall surface (`exec`, `fs`, `http.download`, Simulator discovery,
JSON); subcommands, options, messages and exit codes are Lua. Adding a command
means adding a `.lua` file.

**The `update_kwik.sh` / `.bat` scripts are retired.** Module installation is native
to the CLI — [`kwik install`]({{% relref "/kwik_CLI/utilities" %}}) resolves the
release, verifies its sha256, swaps `lua_modules/kwiksher` and installs the Simulator
skins. `kwik new` and `kwik update` call it, and there is no script path: passing
`--installer` is a usage error.

## Pages

| Page | What it covers |
|---|---|
| [Installing kwik]({{% relref "/kwik_CLI/install" %}}) | The released binary, `go install`, and a build from a checkout |
| [Commands]({{% relref "/kwik_CLI/commands" %}}) | The full command surface, aliases, every flag, and how the Simulator is located |
| [Creating a project]({{% relref "/kwik_CLI/new" %}}) | `kwik new` end to end, its output, and `--force` merges |
| [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) | `kwik book` / `kwik page`, the skeleton they write, layers and classes |
| [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}) | `kwik layer add` — layer kinds, image assets, generated classes, dummy images |
| [Layer properties]({{% relref "/kwik_CLI/props" %}}) | `kwik layer set` — where properties live, `--props-file`, `--unset`, value typing |
| [Interaction dispatch]({{% relref "/kwik_CLI/interact" %}}) | `kwik interact` — list a project's layer objects and dispatch a synthetic event |
| [HTTP requests]({{% relref "/kwik_CLI/request" %}}) | `kwik request` — one HTTP request, and the `kwik.http.request` binding |
| [Screenshots]({{% relref "/kwik_CLI/screenshot" %}}) | `kwik screenshot` — save a PNG of the running Simulator's screen |
| [Asset library]({{% relref "/kwik_CLI/asset" %}}) | `kwik asset` — `model.lua` links, `check`/`sync`, the HTML catalog, the `--asset` shortcut |
| [Syntax help]({{% relref "/kwik_CLI/help" %}}) | `kwik help commands` / `classes`, the syntax sources |
| [Nested layers]({{% relref "/kwik_CLI/nested_layers" %}}) | `parent/child` addressing, `layer add --parent`, the file layout |
| [Recording]({{% relref "/kwik_CLI/record" %}}) | `kwik record` — capture the Simulator to a video, via `ffmpeg` |
| [Utilities]({{% relref "/kwik_CLI/utilities" %}}) | `kwik install` (replaces `update_kwik`) / `font` / `psd` |
| [Removing things]({{% relref "/kwik_CLI/remove" %}}) | `layer remove` (done), `page remove` / `book remove` (spec'd) |
| [Command actions]({{% relref "/kwik_CLI/command_actions" %}}) | `kwik command` — the ActionCommand model, `--actions`, `--from`, `--empty` |
| [Running a project]({{% relref "/kwik_CLI/run" %}}) | `kwik run`, its three output modes, and the `--editor` workflow |
| [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) | Exit codes, the project manifest, rough edges, and the platform matrix |
| [Internals]({{% relref "/kwik_CLI/internals" %}}) | Architecture, the Go→Lua host API, development loop, tests, and status |
| [Photoshop exporter]({{% relref "/kwik_CLI/exporter" %}}) | `kwik exporter` — driving the panel through the mailbox |
| [Agent skill]({{% relref "/kwik_CLI/skill" %}}) | The bundled `kwik-cli` agent skill, and how to install it |
| [Agent skill reference]({{% relref "/kwik_CLI/skill_reference" %}}) | The skill's full text, readable here |

## Quick reference

| Command | What it does |
|---|---|
| `kwik new <name>` | create a project from the template |
| `kwik update [path]` | re-install/update modules (and optionally the exporter) |
| `kwik run [path]` | launch `Solar2D/main.lua` in the Simulator |
| `kwik book` / `kwik book new` | list the project's books / create one |
| `kwik page` / `kwik page add` | list a book's pages / add pages |
| `kwik layer` / `kwik layer add` | list a page's layers / add a layer (shape by default) |
| `kwik layer get` / `kwik layer diff` | show a layer's files, or diff them against another project |
| `kwik layer set` | update a layer's or class's properties, from `key=value` or `--props-file` |
| `kwik layer remove` | remove a layer's code and scene entry (assets kept unless `--images`) |
| `kwik command` / `add` / `set` / `remove` | list, add, edit and remove a page's action commands |
| `kwik interact` / `send` / `sequence` | list a project's layer objects / dispatch one event or an ordered list |
| `kwik request <method> <url>` | send one HTTP request and print the response |
| `kwik rag` / `search` / `ask` / `status` | search the local Guaardvark knowledge base — [how to set it up]({{% relref "/oss/guaardvark/rag-with-kwik-cli" %}}) |
| `kwik screenshot [path]` | save a PNG of the running Simulator's screen |
| `kwik asset` / `show` / `check` | list a book's assets / print `model.lua` / report broken links |
| `kwik asset link` / `unlink` / `sync` | bind a file to a layer's class, drop it, reconcile `model.lua` |
| `kwik help [topic]` | usage, or the action/class syntax reference |
| `kwik exporter <verb>` | drive the Photoshop exporter panel (status, run, export, serve) |
| `kwik exporter config` | read/write `kwik.json` — the folders the panel opens with |
| `kwik record [path]` | record the running Simulator to a video file |
| `kwik command diff` | diff a command's module and model against another project |
| `kwik layer add --parent` | add a child layer under a parent (nested layers) |
| `kwik doctor [path]` | check the environment, the project and the release channel |
| `kwik version` | print CLI/host/project versions |
| `kwik help` | usage |

Aliases: `init` → `new`, `sim`/`open` → `run`, `book create` → `book new`,
`page list` → `page`.

`[path]` defaults to the current directory and must be a `kwik` project. Most
commands require a project created by `kwik new` (a directory containing
`.kwik/project.json`), otherwise they exit 9; the exceptions are **`new`,
`doctor`, `help`, `request`, `rag`, `test` and `version`**.
