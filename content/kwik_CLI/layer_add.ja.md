---
title: "Adding a layer"
chapter: true
weight: 7
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik layer list`, `add`, `set` and `remove` are done
> (`lua/commands/layer.lua`, `test/specs/layer/`). Editing a layer's properties
> afterwards is covered in [Layer properties]({{% relref "/kwik_CLI/props" %}});
> deleting is in [Removing things]({{% relref "/kwik_CLI/remove" %}}).

`kwik layer add` adds a layer to pages that already exist, with the same
layer/class semantics [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) uses
for creation. `kwik layer` with no verb lists a page's layers in scene order.

```text
kwik layer [<book>] [flags]         list a page's layers
kwik layer add <layer> [flags]      add a layer (a shape by default) to pages

kwik layer add <layer> --book <book> --pages <pages>…
        [--shape new_rectangle|new_ellipse|new_text]     # default: new_rectangle
        [--image] [--type png|jpg]                       # image layer instead of a shape
        [--parent <parent>]                              # add a child under a nested parent
        [--size ss|s|m|l|ll|<WxH>]                       # default: m (½ of the short edge)
        [--x <n>] [--y <n>] [--rotation <deg>]           # default: tiled, rotation 0
        [--dummy-size ss|s|m|l|ll|<WxH>] [--dummy-color <name|#rrggbb>] [--no-dummy]
        [--class c1,c2]                                  # attach generated classes
        [--action key=value]                             # bind a class's M.actions entry
        [--layer <file>[@<class>,…]]                     # opt-in: import instead of generate
        [--replace <from>=<to>] [--no-replace]           # class-file substitution
        [--force] [--dry-run] [--json] [--project <path>]
```

Adding a layer whose name already exists on the page is exit 3 unless `--force`.
`add` defaults to every page when `--pages` is omitted.

`--size` is the size the layer is created at; `--dummy-size` is only the size of the
placeholder image written for an `--image` layer. They share the same presets.

**`--parent <parent>`** adds a **nested** layer: the child lives under its parent
in the scene and on disk, and is addressed as `parent/child`. The parent must
already exist. See [Nested layers]({{% relref "/kwik_CLI/nested_layers" %}}).

## From scratch, or importing an exporter's file

A layer can come into being in two ways, and they must not be confused. **The CLI
never reads the exporter's output on its own initiative.**

| | **from scratch** — the default | **exporter import** — opt-in |
|---|---|---|
| how | `kwik layer add <layer>`; `page add` without `--layer` uses the plugin's `bg.lua` | `kwik layer add <layer> --layer <file>[@<class>]`, or `page add --layer <file>` |
| what the CLI does | renders the plugin's own template (`shape/new_rectangle.lua`, `new_ellipse.lua`, `new_text.lua`, `new_image.lua`) with defaults, and generates the dummy image when the layer is an image | copies the file — and its `--class` siblings — verbatim, applying only the `emitter_gemini.lua → <page>.json` substitution |
| whose file is it afterwards | the CLI's: `layer set` owns its `_properties.lua`, `add --force` replaces it | the exporter's: the first line is `-- $weight=…`, it is unsafe to edit, and **the next export rewrites it** |

The import path exists because an exporter-generated layer carries geometry — the
PSD's bounds, x/y, color, sprite type — that the CLI has no way to invent. It is
**always an explicit request**: the CLI does not scan `components/<page>/layers/`
looking for files to adopt, and it never opens the exporter's output unless a
`--layer` argument points at it.

`layer add` says which path it took: `"source": "generated" | "exporter" | "file"`
in `--json`, and a `warn` line naming the layer when the imported file is
exporter-owned. `--layer` is mutually exclusive with `--image` / `--shape`.


## Two kinds of layer

A layer draws one of two things, and the CLI has to know which before it can
create or change one. This is the contract `layer add`, `layer set`, `layer
remove` and `layer rename` all have to agree on.

| Kind | Runtime | Needs a pixel asset? | Generated from |
|---|---|---|---|
| **image** | `components.kwik.layer_image` | **yes** — `assets/images/<page>/<layer>.png` (or `.jpg`), with optional `@2x`/`@4x` | `resources/template/components/pageX/shape/new_image.lua`, `layer/layer_image.lua` |
| **shape** (default) | `components.kwik.layer_shape` — `createRectangle` / `createCircle`, or `display.newText` for text | **no** — drawn as a vector | `shape/new_rectangle.lua`, `new_ellipse.lua`, `new_text.lua`, `layer/layer_shape.lua`, `layer_text.lua` |

The discriminator is the template the layer file came from, and it is visible in
the file itself:

- **image** — `kind = "pixel"`, `type = "png" | "jpg"`,
  `require("components.kwik.layer_image")`, and `imagePath = "<page>/<name>.<type>"`;
  no `shapedWith`.
- **shape / text** — `shapedWith = "new_rectangle" | "new_ellipse" | "new_text"`
  and no `type`; the plugin's `layer_shape.createRectangle` / `createCircle`
  builds it, or `new_text.lua` calls `display.newText` directly.

Real examples: `App/BTree_test/components/animation/layers/background.lua` is an
image layer (`kind = "pixel"`, `type = "png"`), and
`App/animation/components/blink/layers/rect_0.lua` is
`shapedWith = "new_rectangle"`.

## A shape is the default

**`kwik layer add` creates a shape by default.** A shape needs no asset, so it can
always succeed, and it leaves a visible, editable object; an image layer cannot
exist without pixels.

`--image` asks for an image layer instead, and
`--shape <new_rectangle|new_ellipse|new_text>` picks the shape.

## Asset resolution for an image layer

In order:

1. **`<book>/assets/images/<page>/<layer>.png`, then `.jpg`, then `.jpeg`** — use
   it as it is. The `@2x` / `@4x` files are optional Solar2D suffixes; a suffixed
   file alone is still the image, and none of them is touched.
2. Otherwise **generate a dummy**, so the layer renders immediately and can be
   replaced later by dropping a real file of the same name. It is a flat image,
   sized and colored by flag:

   | Flag | Values | Default |
   |---|---|---|
   | `--dummy-size` | `ss` (a fixed 64 × 64), `s` (¼ of the canvas), `m` (½), `l` (¾), `ll` (the whole canvas), or an explicit `<WxH>` | `m` |
   | `--dummy-color` | `magenta`, `gray`, `white`, `black`, `red`, `green`, `blue`, `yellow`, `cyan`, `#rrggbb` | `magenta` |
   | `--type` | `png` \| `jpg` | `png` |

The canvas is the Kwik/PSD coordinate space the layer's `x`/`y`/`width`/`height`
already live in: **1920 × 1280** for the template's landscape default
(`build.settings` `orientation.default = "landscapeRight"`), **1280 × 1920** for
portrait. It is 4 × Solar2D's `config.lua` content size (`320 × 480`) — exactly
what `app.getPosition`'s `x * 0.25` maps onto, and what the `background` layer template
hard-codes as `1920/4, 1280/4` (that template is embedded in `kwik`: `kwik script which background`).

Each preset is a fraction of that canvas, keeping its aspect ratio — except `ss`,
which is a fixed small swatch (the reference's own `rect_0` / `ellipse_0` are
62 × 59 and 67 × 67, so a canvas fraction would dwarf them). Landscape sizes
shown:

| Preset | Basis | 1x (landscape) | `@2x` | `@4x` |
|---|---|---|---|---|
| `ss` | fixed | 64 × 64 | 128 × 128 | 256 × 256 |
| `s` | ¼ | 480 × 320 | 960 × 640 | 1920 × 1280 |
| `m` | ½ | 960 × 640 | 1920 × 1280 | 3840 × 2560 |
| `l` | ¾ | 1440 × 960 | 2880 × 1920 | capped (long edge 4096) |
| `ll` | 1 (the canvas) | 1920 × 1280 | 3840 × 2560 | capped (long edge 4096) |

The chosen size is also written into the new layer's `width`/`height` (design
units), so the dummy is not stretched, and `--dummy-size 800x600` overrides the
presets — the presets are a shorthand, not a constraint. `magenta` is the default
color because a dummy that has not been replaced yet should be impossible to
miss.

The dummy is written at the chosen size **and at 2× and 4×**, as
`<layer>@2x.png` / `<layer>@4x.png`, matching the `imageSuffix` the project's
`config.lua` declares (`{["@2x"]=2.0, ["@4x"]=4.0}`), so it is scale-correct. Past
a 4096 px long edge the `@4x` file is written at the cap instead — for a flat
color that is visually identical, and it keeps an `ll` dummy from being a
7680 × 5120 allocation.

`--no-dummy` refuses instead (exit 3), for a caller that would rather be told than
get a placeholder.

A shape needs no dummy: it is created at the `m` preset with a `gray` fill, and its
geometry is then `kwik layer set`'s job. The same presets are what the shape uses,
so a layer's size means the same thing whichever kind it is.

### A `path` class gets a generated curve

The runtime reads `path.filename` at `create` time and returns without `buildAnim`
when the file is missing. So `kwik layer add --class path` writes
`<book>/assets/images/<page>/<layer>_Path_open.json` — a four-point curve around
the layer — when the exporter's own curve is not present, and fills
`path.filename` with it.

An existing file is left alone, and `--dry-run` plans both files.

## Placement tiles the page

A generated layer is **centered in the next cell** of the largest grid of
`<width> × <height>` cells that fits the canvas (2 × 2 for the default `m`), in
scene order, so a page built one `layer add` at a time does not stack every layer
on the center.

- `--force` replacing a layer **keeps its slot**.
- Once the grid is full the next pass **cascades** by a small step, so no two
  layers ever sit on exactly the same point.
- `--x` / `--y` (and `--rotation`) override the tiled position at creation.
  Afterwards, a specific position is `kwik layer set`'s job.
- `--layer` imports bring their own geometry and ignore both.

> Generating the dummy, rather than copying a shipped file, is deliberate: the
> plugin's own `resources/template/assets/images/pageX/bg.png` is 1000 × 520, its
> `@2x`/`@4x` are byte-identical to the 1x (so not scale-correct), and it can be
> neither sized nor colored per layer.

The dummy is only ever written for a layer that has no image, and an existing
asset is never overwritten.

This does not change `page add`'s default layer (the plugin's `layer/bg.lua`),
which is a plain `newModule` layer rather than one of the `shape/new_*` templates.
This section governs the layers the CLI creates itself with `layer add`.

## What each verb does to code and assets

| Verb | Code | Asset |
|---|---|---|
| `layer add` (shape, **default**) | write `layers/<layer>.lua` from `new_rectangle.lua`, add the scene entry | none |
| `layer add --image` | write `layers/<layer>.lua` from `new_image.lua`, add the scene entry | resolve from `assets/images/`, else generate a dummy (`--dummy-size`, `--dummy-color`, `--type`) |
| `layer set` | properties only — `<layer>_properties.lua`, or the class file | never touched |
| `layer rename` | rename the layer file(s), the `_properties`/class siblings and the scene key | rename `<old>.png\|jpg` and its `@2x`/`@4x` to `<new>…`, and rewrite `imagePath` |
| `layer remove` | delete the generated layer, `_properties`, every class file, and the scene entry | **kept** by default — an asset may be shared, or expensive to regenerate; `--images` deletes it |

`layer set` never changes the kind. Turning a shape into an image (or the reverse)
means replacing the *generated* layer file, which belongs to the exporter — so it
is `layer remove` + `layer add --image`, or a future `--kind`, not `set`.

## Classes

`--class c1,c2` attaches classes to the new layer: each `<name>_<c>.lua` is
**generated** from the plugin's `<group>/defaults/<c>.lua` plus the class
template. An unknown class name is exit 3 listing what the plugin provides. Valid
names are the plugin's layer implementations:

```text
animation base button canvas counter drag dynamictext filter image image_comic
image_infinity map mask multiplier parallax particles physicsBody physicsCollision
physicsForce pinch scroll shake shape spin spritesheet swipe sync text textinput
vector video video_png web
```

On the import path, `--layer <file>[@<class>]` copies the file and its class
siblings verbatim instead, applying only the substitution rules below.

### `--action <key>=<value>` binds the class's `M.actions`

Repeatable (a leading `actions.` is accepted). The defaults carry placeholders —
the plugin's `interaction/defaults/button.lua` leaves `onTap = ""` — so without it
a generated button has **no action name to relay**, and its tap reaches
`UI.scene` as a nameless event.

The exporter writes the real name from the editor (`onTap = "actWitch"`);
`kwik layer add … --class button --action onTap=actWitch` does the same.

`layer set --class` can still edit `M.properties` afterwards (`eventType`, `mask`,
`over`), but the action binding is **generation-time**.

### `--color` / `--dummy-color`

`--color` sets the fill of a generated **shape**; `--dummy-color` sets the fill of
the **placeholder image** written for an `--image` layer. Both accept a named
color (`magenta`, `gray`, `white`, `black`, `red`, `green`, `blue`, `yellow`,
`cyan`) or `#rrggbb` / `#rrggbbaa`.

### A class file must be runnable, not just parseable

A class is rendered from the plugin's `<group>/defaults/<class>.lua` plus a
`<group>/layer_*.lua` template, and the result has to give the runtime what it
asks for:

- the module returns itself through its `components.kwik.layer_<x>` mixin — the
  template usually ends with that, and the CLI appends it when a template omits it
  (as `animation/layer_filter.lua` does), and
- an effect class (`filter` / `composite` / `generator`) carries a populated
  `filterTable` entry for its effect; the plugin's own `defaults/filters.json`
  supplies the parameters.

A class that merely compiles can still fail the moment the Simulator loads the
page, so this contract is asserted against the reference's own class file in the
animation specs — and it is why [`kwik layer get` / `diff`](#inspecting-a-layer)
exist, since `kwik layer list` reads only the scene and cannot show file contents.

**Substitutions inside class files.** The scripts hardcode one project-specific
rewrite; it becomes a small explicit table:

- default: `emitter_gemini.lua` → `<page>.json` (parity with both scripts),
  applied only when that text is present, and named in the output;
- `--replace <from>=<to>` adds or overrides entries, and `{page}` in `<to>`
  expands to the page name — so the default is equivalent to
  `--replace emitter_gemini.lua={page}.json`;
- `--no-replace` disables substitution entirely, for layers that need none.

## Inspecting a layer

`kwik layer list` reads only the **scene**, so it reports which layers and classes
a page *names* — not what their files contain. Two more verbs answer the other
half:

```text
kwik layer get <layer> [<book>]   --pages <pages>   --class <name>   --summary   --content
kwik layer diff <layer> [<book>]  --pages <pages>   --against <project>   --summary
```

- **`kwik layer get <layer>`** prints each of the layer's own files with its path,
  size and digest. The digest is a DJB2 hash, not a cryptographic one, so
  `get`/`diff` can say "this file is this revision" without a crypto dependency.
  `--class` narrows to one class file; `--content` (alias `--src`) prints the
  file's text; **`--summary`** reads the class's `M.properties` / `M.actions`
  semantically instead of the raw text; `--json` reports the same.
- **`kwik layer diff <layer> --against <project>`** prints a unified line diff for
  every code / `_properties` / class file that differs between two projects. It
  reports each file as `identical`, `different`, `only here` or `only against`.

```bash
$K layer get rect_0 --book animation --pages blink --content
$K layer diff rect_0 --book animation --pages blink --against ~/kwik5-sample-books
```

This is the check to reach for when a page boots in the Simulator but a layer
behaves differently from the reference book.

## Next

- [Layer properties]({{% relref "/kwik_CLI/props" %}}) — `kwik layer set`, `--props-file`, `--unset`
- [Removing things]({{% relref "/kwik_CLI/remove" %}}) — `layer remove`, `page remove`, `book remove`
- [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) — the same layer/class semantics at creation time
