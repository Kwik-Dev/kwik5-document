---
title: "Kwik CLI"
chapter: true
weight: 6
---

`kwik` is the command-line entry point into the Kwik 5 workflow. It turns *a name*
into a working, runnable Solar2D project with the Kwik modules installed, and
keeps it updated afterwards.

Instead of cloning the template by hand, installing the plugin modules, the
Simulator skins and the Photoshop exporter, and finally opening `main.lua`, you
run one command:

```bash
kwik new MyBook
```

What `kwik new` does for you:

- clone `Kwik-Dev/kwik5-project-template` (`develop`, `--depth 1`) into a folder you name
- strip what a user's project doesn't need (`.github/`, `img/`, `UXP/kwik-exporter/`)
- install the Kwik modules with the CLI's **own native installer** (no `update_kwik` script)
- download the Photoshop exporter `.ccx` into `UXP/` for you to double-click
- write `.kwik/project.json`, then create a single clean initial commit
- launch `Solar2D/main.lua` in the Solar2D Simulator

> The CLI is a small Go binary that hosts **gopher-lua** and embeds all command
> logic as Lua scripts. Adding a command means adding a `.lua` file.

## Where to go next

| Page | What it covers |
|---|---|
| [Installing kwik]({{% relref "kwik_CLI/install" %}}) | The released binary, `go install`, or a checkout |
| [Install & Setup]({{% relref "introduction/kwik_CLI" %}}) | Verify the install with `version` and `doctor` |
| [Commands]({{% relref "kwik_CLI/commands" %}}) | The full command surface, aliases, and flags |
| [Creating a project]({{% relref "kwik_CLI/new" %}}) | `kwik new`, its output, and `--force` merges |
| [Books and pages]({{% relref "kwik_CLI/book_page" %}}) | `kwik book` / `kwik page`, layers and classes |
| [Adding a layer]({{% relref "kwik_CLI/layer_add" %}}) | `kwik layer add` — layer kinds, image assets, dummy images |
| [Layer properties]({{% relref "kwik_CLI/props" %}}) | `kwik layer set` — `--props-file`, `--unset`, value typing |
| [Removing things]({{% relref "kwik_CLI/remove" %}}) | `layer remove`, `page remove`, `book remove` |
| [Command actions]({{% relref "kwik_CLI/command_actions" %}}) | `kwik command` — the ActionCommand model and its sources |
| [Interaction dispatch]({{% relref "kwik_CLI/interact" %}}) | `kwik interact` — dispatch synthetic events at a running page |
| [HTTP requests]({{% relref "kwik_CLI/request" %}}) | `kwik request` — one HTTP request, for stubs and other routes |
| [Screenshots]({{% relref "kwik_CLI/screenshot" %}}) | `kwik screenshot` — save a PNG of the running Simulator's screen |
| [Asset library]({{% relref "kwik_CLI/asset" %}}) | spec'd — `kwik asset`, `model.lua`, the `--asset` shortcut |
| [Syntax help]({{% relref "kwik_CLI/help" %}}) | `kwik help commands` / `classes` |
| [Nested layers]({{% relref "kwik_CLI/nested_layers" %}}) | `parent/child` addressing and `layer add --parent` |
| [Recording]({{% relref "kwik_CLI/record" %}}) | `kwik record` — capture the Simulator to a video |
| [Utilities]({{% relref "kwik_CLI/utilities" %}}) | `kwik install` (replaces `update_kwik`) / `font` / `psd` |
| [Running a project]({{% relref "kwik_CLI/run" %}}) | `kwik run`, log modes, and editor mode |
| [Troubleshooting]({{% relref "kwik_CLI/troubleshooting" %}}) | `doctor`, exit codes, the manifest, and rough edges |
| [Internals]({{% relref "kwik_CLI/internals" %}}) | Architecture, host API, development and status |
| [Photoshop exporter]({{% relref "kwik_CLI/exporter" %}}) | `kwik exporter` — driving the exporter panel |
| [Agent skill]({{% relref "kwik_CLI/skill" %}}) | The bundled `kwik-cli` skill for coding agents |

## Requirements

- macOS, or **Windows through WSL** — PowerShell and `cmd.exe` are not
  supported terminals, and the Simulator to launch is the Windows one. Read
  [Windows (WSL)]({{% relref "kwik_CLI/windows_wsl" %}}) before the first run.
- Linux is not supported (there is no Simulator to drive)
- Go 1.26+ (build only)
- `git` and `curl` on PATH
- Solar2D / Corona Simulator installed

  (default: `/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator`)
- Network access: `new` and `update` download the plugin release (~13 MB) and the
  exporter is ~25 MB

Continue to [Install & Setup]({{% relref "introduction/kwik_CLI" %}}).
