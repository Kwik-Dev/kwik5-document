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
[Bookstore]({{% relref "/advanced/bookstore" %}}) for the manifest that picks between them.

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
