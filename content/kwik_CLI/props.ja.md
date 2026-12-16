---
title: "Layer properties"
chapter: true
weight: 8
translation: pending
translation_note: English body; Japanese pending
---

`kwik layer set` edits a layer's *properties* without touching the geometry the
exporter generated. It is the durable half of layer editing.

```text
kwik layer set <layer> [<book>] --pages <pages> key=value [key=value…]
                                  [--props-file <path>] [--class <name>] [--unset <key>…]
                                  [--project <path>] [--dry-run] [--json]
```

- **without `--class`** — updates layer properties, i.e. writes
  `<layer>_properties.lua`, creating it if the page only has the generated layer.
- **with `--class`** — updates that class file's `M.properties`;
  `layerOptions.<key>` addresses `M.layerOptions`.

`set` needs `--pages`; the layer is the positional argument, so pages come only
from the flag.

## Which file is safe to write

There are two property spaces, and they live in different kinds of file. Which
file the CLI writes decides whether the change survives the next export.

| Kind | Example | First line | Written by | Safe for the CLI? |
|---|---|---|---|---|
| Generated layer | `components/<page>/layers/bg.lua` | `-- $weight=4` | the exporter, from the PSD | **no** — every export rewrites it. Its kind is in the file: `kind`/`type` for an image, `shapedWith` for a shape |
| Layer property override | `components/<page>/layers/bg_properties.lua` | `local parent,root, M = newModule(...)` | hand-authored; read by the plugin and the editor | **yes** — the exporter never mentions `_properties` (verified: zero occurrences in `kwik5-exporter`) |
| Class file | `components/<page>/layers/bg_button.lua` | `local parent,root, M = newModule(...)` | hand-authored or copied; `M.class = "button"` | **yes** — a class is behavior, not exported geometry |
| Page scene | `<page>.lua` | `local sceneName = ...` | the exporter / editor | **unknown — assume no** |
| Book scene list | `index.lua` | `local scenes = {` | `create_book`, the editor | merge only |

**Layer properties are written to `<layer>_properties.lua`, never to the generated
layer.** The plugin loads the generated layer as `M.layerMod` (which strips the
`_properties` suffix) and then `M:init` copies the override across:

```lua
for k, v in pairs(self.properties) do
  if v ~= nil and v ~= "" then
    layerMod[k] = v
  end
end
```

So a CLI edit survives the next export, and the Kwik editor already reads the same
file. A real example overrides `blendMode, height, width, kind, name, type, x, y,
alpha, align, randXStart/End, randYStart/End, xScale, yScale, rotation, layerAsBg,
isSharedAsset, infinity` (plus text properties).

> **That merge rule is also a trap.** An override that is `nil` **or `""` is
> ignored** — an empty string means "no override", not "set it empty". So `--unset
> <key>` writes `nil`, and there is no way to set an empty string.

Class properties live in `<layer>_<class>.lua`, whose `M.properties` holds the
behaviour's parameters — from a real sample, `type, target, autoPlay, delay,
duration, loop, reverse, resetAtEnd, easing, …` under `M.class = "linear"`, plus
`M.layerOptions = { referencePoint, deltaX, deltaY }`.

Valid class names are the plugin's layer implementations:

```text
animation base button canvas counter drag dynamictext filter image image_comic
image_infinity map mask multiplier parallax particles physicsBody physicsCollision
physicsForce pinch scroll shake shape spin spritesheet swipe sync text textinput
vector video video_png web
```

## Setting values

```bash
$K layer set star bg --pages page1 width=333 alpha=0.5 autoPlay=true
$K layer set star bg --pages page1 name="my star"
$K layer set bg bg --pages page1 --unset rotation
$K layer set hat linear --pages page2 --class linear duration=800
```

### `--props-file`

**`--props-file <path>` (alias `--props`) takes the key/value list from a file**,
for a long or reused set. Two forms, chosen by the first non-blank character:

- **a JSON object** — nested keys are flattened to the dotted form, so
  `{ "layerOptions": { "deltaX": 40 } }` becomes `layerOptions.deltaX=40`:

  ```json
  { "width": 333, "alpha": 0.5, "autoPlay": true, "name": "my star" }
  ```

- **`key=value` lines** — `#` comments and blank lines are ignored:

  ```text
  # my star
  width=333
  alpha=0.5
  autoPlay=true
  name=my star
  ```

Order of precedence: the file is read **before** the positionals, so an explicit
`key=value` (or `--unset`) on the command line wins over the same key from the
file. A key named twice in the file keeps the last value. A missing or unreadable
file is exit 3; a line that is not `key=value` is exit 3 naming the line.

### Value typing

Values are typed, so `alpha=1` becomes a number and `name=bg` a string:

| Input | Parsed as |
|---|---|
| `123`, `1.5` | number |
| `true`, `false` | boolean |
| `nil` | nil |
| `key="quoted"` | string (quotes force it) |
| anything else | string |

In a JSON props file the types come from JSON itself: strings render quoted,
numbers and booleans unquoted.

`--json` reports the parsed type of every value, so a caller can see what each
value became.

### Other options

Editing is **textual and minimal**: the target table is located, then a
`key = value` line inside it is replaced in place if present, or inserted.
Comments, ordering and formatting are preserved so the diff is reviewable — the
same philosophy as the scripts' `sed`, done properly.

Both class-file shapes are found: the animation templates' `M.properties = {` and
the filter template's nested `local M = { properties = { … } }`. A key that follows
comment lines (the plugin's defaults carry comment blocks before `easing`,
`deltaX`, …) is still found and replaced in place, not appended.

- **Nested keys use dots**: `layerOptions.deltaX=40`, `infinity.enabled=true`.
- **`--unset <key>`** writes `nil`, which is how the plugin reads "no override".
  It can be repeated.
- Per key, the output says `updated`, `added`, `unchanged` or `removed`;
  `--dry-run` prints all of it and writes nothing.
- **`set` refuses rather than guesses**: if the target table cannot be located,
  exit 3 names the file and the table it looked for — edit that file by hand.
- Book and `--pages` resolution work as everywhere else.

## Nested layers

The layer name may be a path: `kwik layer set readMe/en duration=250` writes
`components/<page>/layers/readMe/en_properties.lua`. Everything else — typing,
`--props-file`, `--unset`, the refusal rules — is unchanged. A parent's
`_properties` file is never written, because a parent has no properties of its
own. See [Nested layers]({{% relref "/kwik_CLI/nested_layers" %}}).

## Next

- [Nested layers]({{% relref "/kwik_CLI/nested_layers" %}}) — `parent/child` addressing
- [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}) — kinds, templates, placement and dummy images
- [Removing things]({{% relref "/kwik_CLI/remove" %}}) — `layer remove`, `page remove`, `book remove`
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes
