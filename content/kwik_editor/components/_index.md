---
title: "Component View"
chapter: true
weight: 2
summary: "Component View: the layer, action and asset tables for the open page, and the classes a layer carries."
---

Component View shows the list of layers - Layer table, the list of actions, and the list of assets in the selected page. The left icon to the table by the following icon in the top bar

- the layer icon

  <img src="{{< ref-img "./img/icons/toolLayer_over.png" >}}" width="48" class="popup-image">

At the top bar, you will see these icon, the left one is the layer icon, the middle is [action icon](../actions) to show the action table, and the right one is [asset icon](../assets)
 to show the assets

<div style="display: flex;justify-content: space-evenly;width:200px">
<img src="{{< ref-img "./img/icons/toolLayer_over.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "./img/icons/actionsColor.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "./img/icons/toolAssets.png" >}}" width="48" class="popup-image">
</div>
<br>

  Layer table

  <img src="{{< ref-img "./img/component-view.png" >}}" width="960" class="popup-image">

Those three icons pick the **view**. Inside Component View a second row of labels picks the
**component table** of the open page — `Layer`, `Audio`, `Group`, `Timer`, `Var`, `Joint`
(`kwik/editor/parts/selectors.lua:152-157`). They are separate tables, not filters of one table: the
`Layer` tab lists layers, `Audio` lists the page's audios, `Timer` its timers, and so on.

## The layer table

One row per layer of the open page, in the order the layers are listed in the page scene — that
order is the draw order, so the last row is drawn on top. A layer that belongs to a group is
indented under its parent and prefixed `├` (or `└` for the last child), which is how a nested
group reads in the table without a separate panel.

Under each layer sit its **class tokens** — one small icon or text label per class the layer
carries. Clicking a token selects that class of that layer, which is how you reach a class's
properties when a layer has more than one. Clicking the layer name itself selects the layer.

The `ALL` above the table is the class filter (`kwik/editor/parts/selectLayerFilter.lua`): it shows
every layer, and picking a class from it narrows the table to the layers carrying that class.

## Where the layers come from

The layers of a page are the `components.layers` list of its scene file,
`Solar2D/App/<Book>/<page>.lua`. Each entry is a table keyed by the layer name, with a `class`
list naming the behaviours attached to it:

```lua
local scene = require('controller.scene').new(sceneName, {
  components = {
    layers = {
      { bg = {} },
      { rect_0    = { class = { "linear" } } },
      { ellipse_0 = { class = { "linear" } } },
    },
    audios = {}, groups = {}, timers = {}, variables = {}, joints = {}, page = {}
  },
  commands = {},
})
```

The rest of a page's component data lives beside it, one folder per component kind, under
`Solar2D/App/<Book>/components/<page>/`: `layers`, `audios`, `groups`, `joints`, `page`,
`timers` and `variables`. Images, fonts, audios and video of the whole book live in
`Solar2D/App/<Book>/assets/`, and are what the [asset table](../assets) lists.

## Right-click a layer

Right-clicking a selected layer row opens its context menu. The entries are the editor's own
buttons (`kwik/editor/parts/buttons.lua`, `_contextMenus`):

| entry | what it does |
|---|---|
| **New** | adds a shape layer — `rectangle`, `ellipse` or `text` (only offered for a layer the editor can add a sibling to) |
| **Rename** | renames the layer in the scene file; not offered for a multi-selection or for a class token |
| **Edit** | `move`, `scale` or `rotate` the layer with the anchor popup |
| **Copy** / **Paste** | copies the selected layer and pastes it into the page |
| **Delete** | removes the layer from the page |
| **In vscode** | opens the page's scene file in Visual Studio Code |

## Classes

A class is a behaviour a layer can carry: an animation, an interaction, a physics body, a
replacement. `class = { "linear" }` in the snippet above is one. A layer may carry several, and
the same class may be applied to many layers, which is why the tables above work per layer and
the class pages are documented apart from them:

- [Animation](animation/)
- [Interaction](interaction/)
- [Layer Properties](layer/)
- Page components — [audio](page/audio.md), [group](page/group.md), [timer](page/timer.md), [variable](page/variable.md)
- [Physics](physics/) — [joints](physics/joints.md)
- [Property pickers](property-pickers/)
- [Replacement](replacement/) — [dynamic text](replacement/dynamicText.md), [input text](replacement/inputText.md), [particles](replacement/particles.md), [sprite sheet](replacement/spritesheet.md), [sync audio and text](replacement/sync_audio_and_text.md)
- [Shape](shape/)
