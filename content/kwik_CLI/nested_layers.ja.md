---
title: "Nested layers"
chapter: true
weight: 6
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** SPEC.md §26, designed from the reference book's
> `interaction/button` page.

Some books group layers. The exporter and editor can put a layer **inside**
another one — the reference's `interaction/button` page has a `readMe` parent
holding `en`, `ja`, `pt`, `sp` — and the runtime addresses the child by its **full
path** (`readMe/en`).

The CLI reads, creates and edits those layers, and the flat behavior every other
command relies on is unchanged.

## The scene shape

Both shapes stay a list of `{ name = { … } }` entries. A **flat** entry's value is
its class clause:

```lua
{ rect_0 = { class= { "blink" } } }
```

A **parent** entry's value is instead a **child list** — each child written in the
flat syntax, one level down:

```lua
{ readMe = {
    { en = { class= { "button" } } },
    { ja = { class= { "button" } } },
  }
}
```

The CLI writes that inline; the editor writes the same thing multi-line. A parent's
own `classes` are empty — a parent with children has no class of its own.

## Addressing

A nested layer is addressed by its **path** `parent/child`:

```bash
$K layer set readMe/en duration=250 --book interaction --pages button
$K layer get readMe/en --book interaction --pages button
$K layer diff readMe/en --against <reference> --book interaction --pages button
$K layer remove readMe/en --book interaction --pages button
```

A bare child name (`en`) is **not** accepted — the path is the identity, exactly as
a class's `target` is. `kwik layer` (list) prints `parent/child` for each child,
after the parent.

## The file layout

A child's files live under its parent's directory, named after the **basename**:

```text
components/<page>/layers/<parent>/<child>.lua
components/<page>/layers/<parent>/<child>_properties.lua
components/<page>/layers/<parent>/<child>_<class>.lua
components/<page>/layers/<parent>/index.lua      the parent directory's module stub
```

Path composition is literal: every place that builds `<layers dir>/<name><suffix>`
receives `parent/child`, and the `/` becomes the directory boundary. Image assets
follow suit (`assets/images/<page>/<parent>/<child>.png`), as does the `path`
class's curve file.

## `layer add --parent`

```text
kwik layer add <child> --parent <parent> [--shape … | --image …] [--class …] [--force] …
```

- The parent must already be in the scene; a missing parent is exit 3.
- `<child>` is a plain layer name (no `/`); the path is the parent's plus the
  child's.
- The rendered layer and class files use the **full path** as their layer name, so
  the reference's shape is reproduced exactly: the class's
  `properties.target = "readMe/en"` and its `name = "readMe/en_<class>"`.
- A new parent directory gets `index.lua` from the plugin's own template; an
  existing one is left alone.
- Adding a second child appends to the parent's existing child list; the parent's
  entry is untouched otherwise.

## set / get / diff / remove

- **`set readMe/en key=value`** writes
  `components/<page>/layers/readMe/en_properties.lua` (creating it), or with
  `--class` the class file's `M.properties`. The path composes; nothing else
  changes.
- **`get` / `diff readMe/en`** cover the child's code, `_properties` and class
  files, and `diff` compares them against `--against <project>`. `--summary` reads
  the child's class `M.properties` / `M.actions` like a flat layer's.
- **`remove readMe/en`** deletes the child's files and removes it from the parent's
  list, leaving the parent and its other children. The `index.lua` stub stays.
- **`remove readMe`** removes the parent entry and **every** file under
  `layers/readMe/` — the child files, their classes and `index.lua` — because the
  whole subtree is gone.

A parent's `_properties` file is never written: the parent has no properties of its
own.

## Errors

§13's taxonomy, unchanged:

- **1** usage — `--parent` with no parent, a bad child name.
- **3** conflict — no such parent, the child is already in the scene without
  `--force`, a scene the CLI cannot read, a child that is not there.

All edits are **all-or-nothing across the selected pages**.

## Rules worth knowing

- **A parent may need `index.lua`.** The reference ships one in every nested
  directory (a no-op module stub the runtime loads), so the CLI writes it from the
  plugin template when it first creates the directory. It is not required to *read*
  a nested layer.
- **The parent is a grouping node.** The reference's `readMe` has no code file.
  `layer add <parent>` writes an ordinary `<parent>.lua` as well, so a CLI-made
  parent is a normal layer that *also* holds a child list. A file-less container —
  the reference's exact shape — is accepted when read or edited, but `layer add`
  has no flag that creates one.
- **`layer add --parent` takes a top-level parent only.** The parser and `find`
  accept a child list at any depth and `a/b/c`, so a deeper tree is **read and
  edited**, not created.

## Next

- [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}) — the flat case, and `--parent`'s flags
- [Layer properties]({{% relref "/kwik_CLI/props" %}}) — what `set` writes
- [Removing things]({{% relref "/kwik_CLI/remove" %}}) — the removal rules
