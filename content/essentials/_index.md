---
title: Essentials
weight: 3
summary: "The six nouns Kwik is built from — book, page, layer, class, action, actionCommand — what each one is, how they nest, and the file each becomes on disk."
---

Kwik keeps a Photoshop document alive inside a Solar2D app. The layer that was a painting becomes
a layer the runtime draws, and that same layer carries behaviour — an animation, a button, a video —
that used to be a separate programming step. Six words cover everything in between.

One project per app, and inside it: **book**, **page**, **layer**, **class** on the side of what is
drawn; **action** and **actionCommand** on the side of what runs.

## At a glance

| word | what it is | what it becomes on disk |
| --- | --- | --- |
| **book** | the top-level unit of content, and the thing Solar2D loads. One project may hold several. | `Solar2D/App/<book>/` — `index.lua` lists its pages |
| **page** | one screen of a book: a PSD artboard, in the order the reader turns them | `App/<book>/<page>.lua` — the scene |
| **layer** | one drawable thing on a page, in draw order; the unit of position, size and touch | `App/<book>/components/<page>/layers/<layer>.lua` |
| **class** | a behaviour a layer carries: animation, interaction, video, particles, physics | `…/layers/<layer>_<class>.lua`, named by `class = { "…" }` in the scene |
| **action** | a named, ordered list of commands belonging to a page, run by an event or by the page | `App/<book>/models/<page>/commands/<action>.json` |
| **actionCommand** | one row of an action: a catalogue `command` plus the `params` it runs with | inside the action's JSON, in `actions` |

A **project** is the container around all of it — the Solar2D folder with `.kwik/project.json`,
`config.lua` and `main.lua`. It is not one of the six: it is what they live in.

## How they nest

```mermaid
classDiagram
  direction LR

  Book *-- Page
  Page *-- Layer
  Layer *-- Class
  Page *-- Action
  Action *-- ActionCommand
  ActionCommand ..> Class : names a command class

  class Book {
    index.lua lists the pages
    env.book picks the open one
  }
  class Page {
    the scene file
    layers, audios, groups, timers, commands
  }
  class Layer {
    draw order, back to front
    position, size, touch target
  }
  class Class {
    behaviour on one layer
    linear, button, video, particles, physics
  }
  class Action {
    a named ordered list
    one JSON per action
  }
  class ActionCommand {
    command: a catalogue entry
    params: what it runs with
  }
```

Two trees meet at the page:

* **what is drawn** — book → page → layer → class. This is the Photoshop export: one artboard per
  page, one layer per layer. The class is the extra file the exporter does not write; it is the
  behaviour added afterwards.
* **what runs** — page → action → actionCommand. An action is *not* attached to a layer: it belongs
  to the page and reaches layers by **naming** them in a command's parameters (`target`,
  `_target`). That is why one action can drive a whole page, and why renaming a layer can break an
  action that still names the old name.

The dotted edge is the trap: an actionCommand names a **command class** from the action catalogue
(`page.autoPlay`, `animation.play`), which is not the **component class** a layer carries
(`--class button`). The two are different namespaces that share the word — see [Two overloaded
words](#two-overloaded-words).

## The same thing as files

```text
Solar2D/
├── main.lua                        env.book / env.page decide what opens
└── App/
    └── <book>/                     ← book
        ├── index.lua               the page list, in order
        ├── <page>.lua              ← page (the scene)
        ├── components/<page>/
        │   ├── layers/<layer>.lua            ← layer
        │   ├── layers/<layer>_<class>.lua    ← class
        │   └── audios/ groups/ timers/ variables/ joints/ page/
        ├── assets/
        │   ├── model.lua           which page and layer use which file
        │   ├── images/<page>/      image layers
        │   └── audios/ sprites/ particles/ videos/ fonts/ www/
        ├── commands/               generated command code
        └── models/<page>/commands/ ← action, one JSON per action
```

## book

The unit of content and of loading. `env.book` in `Solar2D/main.lua` is what the Simulator opens,
and `Solar2D/App/bookstore.lua` is the manifest behind the book table — its `bookignored` list hides
books you do not want to see. A game and a picture book can live in one project and stay separate.

Read more: [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) for the CLI, [Page
View]({{% relref "/kwik_editor/page" %}}) for the book table, and
[Bookstore]({{% relref "/oss/bookstore" %}}) for the manifest that picks between them.

## page

One screen: a scene file plus its own component folders. The page owns its `layers` (in draw
order), its `audios`, `groups`, `timers`, `variables`, `joints`, and the list of `commands` it
declares. Pages are turned by the runtime, which is why the order in `index.lua` is the reading
order.

Read more: [Page View]({{% relref "/kwik_editor/page" %}}), and `kwik page add` in [Books and
pages]({{% relref "/kwik_CLI/book_page" %}}).

## layer

The unit of drawing and of touch. The layer table lists them in draw order — the last row is drawn
on top — and a layer inside a group is indented and addressed as `parent/child`. An image layer
draws `assets/images/<page>/<layer>.png`; a shape layer draws a rectangle, an ellipse or text it
generates. Either can carry classes.

Read more: [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}}), [Layer
properties]({{% relref "/kwik_CLI/props" %}}), [Nested
layers]({{% relref "/kwik_CLI/nested_layers" %}}), [Component
View]({{% relref "/kwik_editor/components" %}}).

## class

A behaviour, as one file beside the layer's own: `<layer>_<class>.lua`. The scene names the classes
a layer carries — `{ rect_0 = { class = { "linear", "button" } } }` — so a layer can animate and be
tappable at once, and the same class can sit on many layers. The plugin renders a class from its
template plus defaults, which is why every class file looks alike and why its `properties` table is
the whole interface.

Read more: [Component View]({{% relref "/kwik_editor/components" %}}) for the class tokens and the
class pages, [Components]({{% relref "/advanced/components" %}}) for the runtime side, [Custom
class]({{% relref "/advanced/custom_class" %}}) for writing one.

## action

A named, ordered list of commands that belongs to a page. It is stored as JSON, one file per
action, and it is edited in the action panel — nothing is written until **Save**. An action runs
when a class on a layer fires it, or when another command names it.

```json
{"actions":[{"command":"animation.play","params":{"_target":"","target":"rect_0_linear"}}],"name":"play"}
```

Read more: [Actions]({{% relref "/kwik_editor/actions" %}}) for the panel and the catalogue,
[Command actions]({{% relref "/kwik_CLI/command_actions" %}}) and [kwik
command]({{% relref "/kwik_CLI/commands" %}}) for the CLI.

## actionCommand

One row of an action: a `command` — `<class>.<verb>`, exactly one row of the catalogue — plus the
`params` that row runs with. An action holds as many rows as you add, in the order added; the props
table edits the selected row. `_target` is the parameter the command template substitutes as
`{{target}}`.

Read more: [Actions]({{% relref "/kwik_editor/actions" %}}) for every command and its parameters,
and [editor select]({{% relref "/kwik_CLI/editor_select" %}}) for addressing one actionCommand row
(`--action <name> --index <n>`) without clicking.

## The editor's windows

The editor *is* the Simulator: it runs the project and puts panels over the page being edited. Three
icons in the top bar pick the view — <img src="{{< ref-img "./img/icons/toolLayer_over.png" >}}" width="22"> layers,
<img src="{{< ref-img "./img/icons/actions_over.png" >}}" width="22"> actions,
<img src="{{< ref-img "./img/icons/toolAssets.png" >}}" width="22"> assets — and one page of one book is open at a
time. Everything below is a panel of that one page, which is why the six nouns are worth knowing
before the buttons are.

| word in the editor | what it lists | read more |
| --- | --- | --- |
| **Page View** | the project's books in the left column, and the open book's pages beside it, in reading order. Picking a page opens it. | [Page View]({{% relref "/kwik_editor/page" %}}) |
| **Component View** | the open page's six tables — `Layer`, `Audio`, `Group`, `Timer`, `Var`, `Joint` — the layer rows with their **class tokens**, the `ALL` class filter, and the **left toolbar** of component families | [Component View]({{% relref "/kwik_editor/components" %}}) |
| **Asset View** | the asset folders as tabs — audio, particles, sprites, SyncText, video — one row per file, sub-folders shown as `folder/name` | [Asset View]({{% relref "/kwik_editor/assets" %}}) |
| **Action panel** | the page's actions at the top (`New` / `Copy` / `Paste` / `Delete` below them), the command palette `commandView` (one row per command class), the chosen class's entries in `commandbox`, the open action's rows in `actionCommandTable`, and the selected row's parameters in the **props table**. **Delete**, **Save**, **Cancel** apply to the open action. | [Actions]({{% relref "/kwik_editor/actions" %}}) |
| **props table** | the parameters of whatever row is selected — a command's `params`, or a class's `properties` | [Layer properties]({{% relref "/kwik_CLI/props" %}}) |

### Page View

<img src="{{< ref-img "./img/book-and-page-tables-labelled.png" >}}" width="860" class="popup-image">

Books on the left, the open book's pages beside them. The four icons in the red box — left of the
tab bar — pick what is on screen, in order: **Page View** (the folder — this table),
**Component View**, the **Action panel**, and **Asset View**. A project holds as many books as you
like, and `App/bookstore.lua` decides which ones this table offers.

### Component View

<img src="{{< ref-img "./img/component-view-labelled.png" >}}" width="760" class="popup-image">

**1 · the left toolbar** is where a component class is chosen. Each icon is a *family*, and clicking
it opens a second row of the variants inside it; picking a variant applies that class to the selected
layer. The families, top to bottom:

| icon | family | the variants it opens |
| --- | --- | --- |
| <img src="{{< ref-img "./img/icons/toolPageColor.png" >}}" width="24"> | **Layer** | `Properties`, `Lang`, `addCode` — the layer's own files, not a component |
| <img src="{{< ref-img "./img/icons/toolLayerColor_over.png" >}}" width="24"> | **Replacements** | Counter, DynamicText, InputText, Map, Mask, Multiplier, Particles, Sprite, Sync, Text, Vector, Video, Web |
| <img src="{{< ref-img "./img/icons/toolAnimColor_over.png" >}}" width="24"> | **Animations** | Linear, Blink, Bounce, Pulse, Rotation, Tremble, Switch, Filter, Path |
| <img src="{{< ref-img "./img/icons/toolInterColor_over.png" >}}" width="24"> | **Interactions** | Button, Canvas, Drag, Pinch, Parallax, Scroll, Spin, Shake, Swipe |
| <img src="{{< ref-img "./img/icons/toolPhysicsColor_over.png" >}}" width="24"> | **Physics** | Physics, Body, Collision, Force, Joint |
| <img src="{{< ref-img "./img/icons/toolShapeColor_over.png" >}}" width="24"> | **Shapes** | new_rectangle, new_text, new_ellipse, new_image — adds a layer, does not decorate one |
| <img src="{{< ref-img "./img/icons/toolTrashColor_over.png" >}}" width="24"> | **Trash** | nothing to open: the icon is the command, and it deletes the selected layer |

**2 · the six component tables** are the labels along the top: `Layer`, `Audio`, `Group`, `Timer`,
`Var`, `Joint`. They are six separate tables, not filters of one — `Layer` lists the page's layers,
`Audio` its sounds, `Timer` its timers. `ALL` beneath them is the class filter for the layer table.

**3 · the layer table** has one row per layer in draw order — the last row is drawn on top — and the
class tokens beside a row (the pencils here) are the classes that layer already carries. Clicking a
token opens that class's properties; clicking the name selects the layer.

A **two-finger tap** on a layer row (or a right-click, or ⌘-click — the editor treats all three as
the same gesture) opens that row's context menu: **Rename**, **Edit**, **In vscode**, **Copy**,
**Paste**, **Delete**, plus **Create** when the row is a generated shape. Rename is hidden for a
multi-selection and for a class token.

### Editing a component: Animations → Linear

Picking a variant is what creates the class, and the properties appear beside the page:

<img src="{{< ref-img "./img/component-editing-linear.png" >}}" width="760" class="popup-image">

**1** the family you clicked in the left toolbar unfolds into its variants (here Animations →
Linear); **2** the class lands on the selected layer row, which is why the row is highlighted and
now carries the class token; **3** the props table shows that class's own properties — `target`,
`duration`, `easing`, `loop`, `resetAtEnd`, `reverse`; **4** the A→B table is the same class read as
two keyframes, one column per end point; **5** **Save** writes `<layer>_linear.lua`, **Cancel**
throws the edit away.

Nothing is written until **Save**: between choosing a variant and saving, the panel is editing an
in-memory model, so **Cancel** really does leave the project untouched.

### Action panel

<img src="{{< ref-img "./img/action-panel-labelled.png" >}}" width="760" class="popup-image">

Six parts, all of them the same open page: **1** `commandView`, the command palette, one row per
command class; **2** `actionTable`, the actions this page owns (one here: `play`);
**3** `commandbox`, the entries of the class you picked in the palette; **4** `actionCommandTable`,
the rows of the open action — here one row, `animation.play rect_0_linear`; **5** the props table,
the selected row's parameters (`_target` and its value); **6** the layer table, unchanged, so a
command's target can be checked while the action is open.

**Selecting an action.** Click its row in `actionTable` to select it, then **Edit** to open it. An
open action is what `actionCommandTable` and the props table are showing, and **Delete**, **Save**
and **Cancel** at the bottom apply to it — Save writes
`models/<page>/commands/<action>.json`, Cancel leaves the file alone. A **two-finger tap** on an
action row opens that row's own context menu, the same gesture the layer table uses.

<img src="{{< ref-img "./img/action-table-new.png" >}}" width="700" class="popup-image">

**New**, **Copy**, **Paste** and **Delete** under the table act on the page's actions; **New** asks
for a name and **Continue** opens it for editing (callouts 1 and 2 above).

{{% notice tip %}}
**Esc** cancels, and **Cancel** closes the panel and takes you back — the normal way out of the
action panel, a props popup or an open action. If neither answers, reload the Simulator and carry
on:

| platform | reload the Simulator |
| --- | --- |
| macOS | <kbd>⌘</kbd> + <kbd>R</kbd> |
| Windows | <kbd>Ctrl</kbd> + <kbd>R</kbd> |

Nothing is written until **Save**, so a reload cannot lose an edit you have not saved.
{{% /notice %}}

### Asset View

<img src="{{< ref-img "./img/asset-view.png" >}}" width="620" class="popup-image">

The asset tabs with the audio table open. The rows are the files themselves — `short/Crickets.wav`,
`long/Gentle-Rain.mp3` — and a sub-folder is part of the name, exactly as it is in `assets/model.lua`.

## From PSD to runtime

1. **Photoshop** — one artboard per page, one Photoshop layer per Kwik layer, and the Kwik exporter
   publishes the JSON that describes them.
2. **Export** — writes `App/<book>/index.lua`, `<page>.lua` and `components/<page>/layers/*.lua`.
   These files are the exporter's; a later export rewrites them.
3. **Editor** — you add what the exporter cannot know: classes on layers, actions and their
   commands, assets linked to layers.
4. **Runtime** — Solar2D loads a book, shows a page, and the scene builds its layers, applies each
   layer's classes, and binds the actions.

That split explains the file tree: whatever the exporter owns lives under `components/`, and
whatever you author afterwards lives in `models/`, `commands/` and `assets/`.

## Two overloaded words

**class.** A *component* class is behaviour on a layer (`linear`, `button`, `video`, `particles`,
`physics`) and is what `kwik layer add --class` names. A *command* class is a row of the action
catalogue (`page`, `animation`, `layer`, `physics`, …) and is what the action panel's `commandView`
groups. They are not interchangeable, and `kwik editor select --class` addresses only the first.

**command.** It can mean a catalogue entry (`animation.play`), the CLI verb that edits an action's
rows (`kwik command`), or a name a page lists in its own `commands = { … }` so its code is loaded.
Without a qualifier, it is the catalogue entry.

## Where to go next

* [Getting started]({{% relref "/get_started" %}}) — install, scaffold, run.
* [Kwik Editor]({{% relref "/introduction/kwik_editor" %}}) — the editor as a program.
* [Kwik CLI]({{% relref "/kwik_CLI" %}}) — the same project from a terminal.
* [Asset View]({{% relref "/kwik_editor/assets" %}}) — audio, sprites, particles, sync text, video.
