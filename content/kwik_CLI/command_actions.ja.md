---
title: "Command actions"
chapter: true
weight: 9
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik command list|add|set|remove`
> (`lua/commands/command.lua`, `lua/lib/action.lua`), with `test/specs/interaction/`
> reproducing the reference `interaction` book.

A **command** is a named, ordered list of actions attached to a page. It is the
runtime's *ActionCommand*: each action is `{ command = "<class>.<verb>", params = { … } }`,
drawn from the catalog the plugin ships.

```json
{"name":"eventPlay","actions":[{"command":"animation.play","params":{"target":"rect_0_linear4center"}}]}
```

The vocabulary is `commandClass.verb` — `animation.play`, `audio.play`,
`layer.showHide`, `page.gotoPage`, `timer.create`, … Each verb's parameters are
the fields **`M.commands` in the plugin's `resources/template/commands/model.lua`**
lists for it (`animation.play` takes `_target`; `audio.play` takes `channel`,
`delay`, `loops`, …). A `_target` becomes `params.target`.

**That catalog is the source of truth** — not the editor's
`editor/action/_model.lua` (a different catalog, for its action-table UI), nor the
rendering template `actionX.lua` (a Mustache renderer with no defaults).
Validation follows it, so `--actions` accepts exactly what the renderer can
render. See [Syntax help]({{% relref "/kwik_CLI/help" %}}) for how the CLI reads
and prints it.

## Commands

```text
kwik command [list] [<book>]          list a page's commands
kwik command add <name> [flags]       add a command to pages
kwik command set <name> [flags]       edit a command's action list
kwik command remove <name> [flags]    remove it again
kwik command diff <name> [flags]      diff its module and model against another project
```

All four take `--book`, `--pages`, `--dry-run` and `--json` like the other nouns.

`list` reports, per command, whether the module and the model exist.

## Adding a command

`add` writes the module and the model, and names the command in the page's scene
`commands = { … }` list — all-or-nothing across the selected pages. It refuses
(exit 3) unless `--force` when the command is already there. The list is a **set**:
the reference `shake` page names `shakeAction` twice, and the CLI adds it once.

Exactly one source is needed:

- **`--from <file.lua>`** — the **opt-in import** (the same shape
  [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}) uses for `--layer`): copy
  the module verbatim and lift its `ActionCommand.model` into the model file.
  Nothing is validated; the file brings its own code.
- **`--actions <json>`** / **`--actions-file <path>`** — render the module from the
  plugin's own `actionX.lua` template, with every action validated as
  `<class>.<verb>`. An unknown class or verb is exit 3, listing what the plugin
  provides. The JSON is either the bare list or the editor's `{ name, actions }`
  object.
- **`--empty`** — a command with no actions, for a hand-written `:execute`.

```bash
$K command add shakeAction --book interaction --pages shake \
    --from $SAMPLES/Solar2D/App/interaction/commands/shake/shakeAction.lua

$K command add eventPlay --book interaction --pages shake \
    --actions '[{"command":"animation.play","params":{"target":"rect_0"}}]'

$K command add stubs --book interaction --pages shake --empty
```

## Editing a command

`set` **edits** a command: it re-renders `commands/<page>/<name>.lua` from the new
action list and rewrites the paired model JSON, leaving the scene entry (already
present) untouched — the editor's own edit path. An imported command's
hand-written `:execute` is replaced.

It takes the same `--actions` / `--actions-file` / `--from` / `--empty` sources as
`add`, and refuses (exit 3) when the name is not in the scene or has no module.

```bash
$K command set shakeAction --book interaction --pages shake \
    --actions '[{"command":"animation.play","params":{"target":"rect_0"}}]'

$K command set shakeAction --book interaction --pages shake --actions-file props.json
```

## Diffing a command

`kwik command diff <name> --against <project>` prints a unified line diff for the
command's **module** (`commands/<page>/<name>.lua`) and its **model**
(`models/<page>/commands/<name>.json`) between two projects, mirroring
[`layer diff`]({{% relref "/kwik_CLI/layer_add" %}}).

Statuses are `identical` / `different` / `only here` / `only against` / `missing`;
the exit code is **0 either way**, and a summary line says how many files differ.
It reads both projects' files directly, so a command only one side has is still
reported. `--pages` defaults to every page in the book, and `--against` is
required (exit 1 without it).

```bash
$K command diff actWitch --against ~/kwik5-sample-books --json
```

## Removing a command

`remove` deletes the module, the model JSON and the scene entry — all-or-nothing,
like the other removals.

## What the files look like

The editor's action system writes two files per command, and inserts the name
into the page's scene:

```text
App/<book>/commands/<page>/<name>.lua          the module
App/<book>/models/<page>/commands/<name>.json  the same model, for the editor
```

The rendered module is an `ActionCommand` whose `:execute(params)` inlines one
`AC.<Class>:<verb>(…)` call per action, and whose declarative half is:

```lua
ActionCommand.model = [[ {"name":"<name>","actions":[…]} ]]
```

At runtime the application context reads the scene's `commands = { … }` and maps
each name to its module, so **the name in the scene, the module path and the
module's own `name` must agree**.

## Creation time: `--command`

`--command <name>[,<name>…]` — repeatable, on both `kwik book new` and
`kwik page add` — records the **names only** in the scene's `commands = { … }`.
Duplicates are dropped and order preserved. The page skeleton creates
`commands/<page>/` and `models/<page>/` for you.

> A page with a command name but no module is accepted by `--command` and fails at
> run time, when Solar2D `require`s `commands/<page>/<name>.lua` as the page is
> shown. Use `kwik command list` to see which names have code behind them.

## The boundary

This is the same boundary as layers: the CLI owns the *names* (cheap, textual,
part of the scene) and can generate or import the *code*, but **it never invents
an action list or a verb the plugin does not provide.**

## Next

- [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}) — the same generate-or-import shape
- [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) — `--command` at creation time
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes
