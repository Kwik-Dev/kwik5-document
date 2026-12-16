---
title: "Removing things"
chapter: true
weight: 10
translation: pending
translation_note: English body; Japanese pending
---

```text
kwik layer remove <layer> [<book>] --pages <pages> [--class <name>] [--images]   done
kwik page remove <page>…                                                        spec'd
kwik book remove <book>                                                         spec'd
```

Aliases: `delete` → `remove`.

`layer remove` is implemented. `page remove` and `book remove` are specified but
have no code yet.

## Rules that apply to every removal

- **Report exactly what will be deleted**, per file and per scene entry, and stop
  there with `--dry-run`.
- **All-or-nothing across the scene and index.** If `<page>.lua` or `index.lua`
  cannot be updated, nothing is deleted: a removed page still named in `index.lua`
  is worse than a refusal.
- **No `.bak` files.** The editor's own `delete_pages` writes `index.lua.bak` and
  its page rename leaves `main.lua.bak`; the CLI relies on git for undo and leaves
  no artifacts.
- Exit 3 when a target does not exist, naming what does exist instead.

## `kwik layer remove`

```bash
$K layer remove star --book bg --pages page1
$K layer remove hat --pages page2 --class linear     # just one class
$K layer remove star --pages page1 --images          # also delete the asset
$K layer remove star --pages page1 --dry-run --json
```

`layer remove` deletes `<layer>.lua`, `<layer>_properties.lua` and every
`<layer>_<class>.lua`, then removes the layer's entry from each page's scene.

- **With `--class <name>`** it narrows to that one class file plus its name in the
  `class={ … }` list — and removes the `class={ … }` clause entirely when the list
  becomes empty, so the entry returns to `{ }`. The layer itself stays.
- **The asset is kept by default**, because an image may be shared or expensive to
  regenerate. `--images` also deletes `assets/images/<page>/<layer>.{png,jpg}` and
  its `@2x` / `@4x` variants.
- An unknown layer is exit 3 naming what does exist.
- `--dry-run` deletes nothing.

## `kwik page remove` (not implemented)

Specced to delete `<page>.lua`, `components/<page>/`, `commands/<page>/`,
`models/<page>/`, `assets/images/<page>/`, and the page's name from `index.lua`.

## `kwik book remove` (not implemented)

**Conservative, mirroring the editor's own `delete_book`, which deletes
nothing**: it re-points `Solar2D/main.lua` away from the book and prints the
directory.

Without `--force`, nothing is deleted. `--force` deletes `App/<book>`, refusing
when it is the only book.

## Nested layers

`remove readMe/en` deletes the **child's** files and removes it from the parent's
list, leaving the parent and its other children. `remove readMe` removes the
parent entry and **every** file under `layers/readMe/` — the child files, their
classes and the `index.lua` stub — because the whole subtree is gone. See
[Nested layers]({{% relref "/kwik_CLI/nested_layers" %}}).

## The risk removals carry

Everything the CLI writes here is something the exporter or the Kwik editor also
writes. The editor's save path renders component files and calls
`util.saveIndex(book, page, props.layer, props.class, model)`; the exporter owns
the generated layer geometry.

So **a CLI edit to a scene's `class={ … }` list, or to `index.lua`, may be
overwritten by the next export or editor save.** The verified exception is
`_properties.lua`, which is exactly why `set` writes it. The durable half of layer
editing is [`kwik layer set`]({{% relref "/kwik_CLI/props" %}}); the class
attach/detach and the `remove` commands carry the stated risk, and say so in their
output rather than pretending otherwise.

## Next

- [Layer properties]({{% relref "/kwik_CLI/props" %}})
- [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}})
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}})
