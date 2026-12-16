---
title: "Syntax help"
chapter: true
weight: 16
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik help [topic]` (SPEC.md §24).

The purpose is that an AI coding agent, or a user, can learn the **exact** syntax
of a class's Lua table or of a command action — without reading the plugin's
source. The plugin already ships both, so the CLI surfaces them rather than
inventing a second copy.

```text
kwik help                                  the static usage page
kwik help commands [--json]                every class.verb with its params and defaults
kwik help command <class.verb> [--json]    one action: params, defaults, the JSON form
kwik help classes [--json]                 every class the plugin ships, with its group
kwik help class <name> [--json]            one class: the Lua table it generates
```

Aliases: `help actions` → `commands`, `help action` → `command`.

```bash
$K help                        # the usage page (works today)
$K help commands               # every class.verb with its parameter defaults
$K help command animation.play # one action: params, defaults, the JSON form
$K help classes                # every class the plugin ships, with its group
$K help class linear           # the Lua table a `layer add --class linear` writes
```

## Where the syntax comes from

All under the project's `Solar2D/lua_modules/kwiksher/resources/template/`:

| Syntax | File | Shape |
|---|---|---|
| **Action catalog** | `commands/model.lua` → `M.commands` | `{ class = { verb = { param = default } } }` |
| Rendering template | `commands/pageX/actionX.lua` | the Mustache body per `{{#class}}{{#verb}}` — the renderer, **not** the syntax source |
| **Class defaults** | `components/pageX/<group>/defaults/<class>.lua` | a Lua table literal (`name`, `properties`, `actions`, `from`/`to`, …) |
| Effect params | `components/pageX/<group>/defaults/filters.json` | the parameter table the filter/composite/generator templates flatten |

**`M.commands` in `commands/model.lua` is the CLI's action catalog.** It is the
table the editor's own action-command builder reads, and its verbs and parameter
names match the `{{#…}}` sections of `actionX.lua` and the runtime's `AC.*`
helpers — it is the catalog that actually gets rendered.

**Parsing `actionX.lua` for syntax is rejected.** It is a Mustache *renderer*: its
substitutions are positional and unquoted, several sections are commented out, and
it carries no defaults. The catalog is data, and it already carries the default
value of every parameter, which is what help must print.

> The plugin's `kwik/editor/action/_model.lua` is a **different** catalog — the
> editor's action-*table* UI, not this one. The two disagree with each other and
> with the runtime; `commands/model.lua` is the one this CLI follows.

## Rules

- **Bare `kwik help` stays project-free** (the static page, as today). Every
  syntax topic resolves a project like the other nouns (`--project <path>`, else
  the current directory); without a readable plugin tree it is exit 3 with the
  `kwik update` hint.
- **One reader for the catalog.** `commands` / `command` load `commands/model.lua`
  through the same code `command add --actions` validates with — so help cannot
  describe a verb validation would reject.
- **`class` shows what `layer add --class` writes.** It reuses the same discovery
  and defaults loader, and prints the same table (with the effect group's
  `filters.json` flattened).
- **Text by default, `--json` for agents.** Text is a readable table plus a
  copy-pasteable example; `--json` is the machine form:

  ```json
  {"classes":[{"name":"animation","verbs":[{"name":"play","params":{"_target":""}}]}]}
  {"classes":[{"name":"linear","group":"animation","defaults":{ "…": "…" }}]}
  ```

- **No network, no writes.** Help only reads the installed plugin; it never touches
  `App/`, never needs the Simulator, and exits 0.
- `commands` / `classes` list the whole catalog (what the plugin provides), not
  just the classes a given page uses — the question being answered is "what can I
  write", not "what exists here".

## Next

- [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}) — the classes `help class` explains
- [Command actions]({{% relref "/kwik_CLI/command_actions" %}}) — the actions `help command` explains
- [Commands]({{% relref "/kwik_CLI/commands" %}}) — the full command surface
