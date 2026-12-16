---
title: "Property Pickers & Helpers"
chapter: true
weight: 8
---

Every props panel in the Kwik editor is a list of **label + value** rows: the label on the left, a native text field on the right. Typing in the field edits the value directly. **Tapping the label** is the part that matters here: for many properties it opens a picker, a table, or a toggle helper instead of asking you to remember a value format.

The wiring is one table, `M.handler`, in
[`kwik/editor/parts/basePropsControl.lua`](https://github.com/Kwik-Dev/kwik5-plugin/blob/develop/kwik/editor/parts/basePropsControl.lua).
This page lists what that table drives, then walks through it on the **Blink** page of the `animation` sample book in kwik5-sample-books.

{{% notice note %}}
The sample project here is `Solar2D/` from [kwik5-sample-books](https://github.com/Kwik-Dev/kwik5-sample-books), opened with `env.book = "animation"` and `env.page = "blink"` in `main.lua`. Screenshots are the editor running on a desktop Simulator ("Kwik Editor Landscape" skin).
{{% /notice %}}

## How a label becomes a helper

```
*Props / properties table            (one row per property)
        │
        ▼  baseProps:createTable()
label text object + native text field
        │
        ▼  baseProps:setHandler(UI, prop, obj)
tap listener is attached to the LABEL, chosen by prop.name / value type
        │
        ▼  baseProps:tapListener(event, type)
basePropsControl.handler[type](event, self)
        │
        ▼
picker / table / popup / inline toggle
        │
        └─ callback writes obj.field.text  (and often the live scene object)
```

- `setHandler` in [`kwik/editor/parts/baseProps.lua`](https://github.com/Kwik-Dev/kwik5-plugin/blob/develop/kwik/editor/parts/baseProps.lua) decides the handler key from the property name, or from the value type (`boolean`).
- `classProps.lua` overrides the default sets for the class editors: for example `x`/`y` only get the position popup when the editor is `animation` or `physics`.
- `_target`, `over`, `mask`, `dropArea`, `_filename`, `sheetInfo`, `to`, `numFrame` (plus physics `_body`, `_bodyA`, `_bodyB`) are **layer-valued**, so their label opens the layer table.
- The picker callbacks all assign `obj.field.text`; the panel is the source of truth until **Save**.

## Blink, on the animation sample book

`App/animation/components/blink/layers/rect_0_blink.lua` declares the layer's animation:

```lua
M.properties = {
  type = "", target = "rect_0",
  autoPlay = true, delay = 1000, duration = 500,
  loop = 3, reverse = false, resetAtEnd = false,
  easing = "inOutBack",
  xSwipe = false, ySwipe = false, useLang = false,
}
M.from = { x = nil, y = nil, alpha = nil, rotation = nil, xScale = nil, yScale = nil }
M.to   = { x = nil, y = nil, alpha = nil, rotation = nil, xScale = nil, yScale = nil }
```

The editor turns that into four panels plus the layer list:

<img src="{{< ref-img "./img/blink-editor.png" >}}" width="1130" class="popup-image">

Green strips open a picker/list, blue strips flip a boolean in place, orange opens the action menu, grey is a plain text field with no handler.

### The twelve class-props rows

| Label | Value in the sample | Tapping the label | Where it lands |
| --- | --- | --- | --- |
| `_target` | `rect_0` | `layer` handler | component view + layer table; pick another layer |
| `_type` | *(empty)* | — | plain field (free text) |
| `autoPlay` | `true` | `boolean` handler | value flips to `false` immediately |
| `delay` | `1000` | — | plain field (milliseconds) |
| `duration` | `500` | — | plain field (milliseconds) |
| `easing` | `inOutBack` | `easing` handler | easing grid with curve previews |
| `loop` | `3` | — | plain field |
| `resetAtEnd` | `false` | `boolean` handler | inline toggle |
| `reverse` | `false` | `boolean` handler | inline toggle |
| `useLang` | `false` | `boolean` handler | inline toggle |
| `xSwipe` | `false` | `boolean` handler | inline toggle |
| `ySwipe` | `false` | `boolean` handler | inline toggle |

Two more rows live in the same right-hand column:

| Panel | Label | Tapping the label | Where it lands |
| --- | --- | --- | --- |
| Reference Point | `referencePoint` | `referencePoint` handler | nine-item anchor list (Center, TopLeft, …) |
| Reference Point | `deltaX`, `deltaY` | — | plain fields |
| onComplete | `onComplete` | `action` handler | action menu (`New` / `Select`) → action editor |
| From A / To B | `x`, `y` | — (the A/B points are dragged on canvas) | plain fields kept in sync by the point draggers |
| From A / To B | `alpha`, `xScale`, `yScale`, `rotation` | — | plain fields |

### Pickers in action

Easing — one click on `easing`, the grid replaces the middle of the screen; tapping a curve writes its name into the field and closes the picker.

<img src="{{< ref-img "./img/blink-easing-picker.png" >}}" width="960" class="popup-image">

Reference point — the same panel, rendered as a list by the `baseSelector` picker.

<img src="{{< ref-img "./img/blink-reference-point-picker.png" >}}" width="960" class="popup-image">

`_target` — the `layer` handler shows the layer table (and opens the component view) so the value can be picked from the page's layers instead of typed.

<img src="{{< ref-img "./img/blink-layer-picker.png" >}}" width="960" class="popup-image">

`onComplete` — the `action` handler opens the context menu first; `New` creates an action, `Select` lists existing ones.

<img src="{{< ref-img "./img/blink-action-menu.png" >}}" width="960" class="popup-image">

## The full handler table

`M.handler` is the closed set of behaviours a label can get. "Trigger" is the property name or value shape that `setHandler` matches.

| Handler key | Function | Trigger | Opens / does | Used by |
| --- | --- | --- | --- | --- |
| `url` | `tapListenerURL` | `url`, `_filename`, `sheetInfo` | class `path`: native file dialog for a `.json` path. Otherwise the asset table (`assetsSelector`), class-filtered (sprites, videos, audios, …). | video / audio props, sprite sheets, path animations |
| `layer` | `tapListenerLayer` | `onTapLayerSet`: `_target`, `over`, `mask`, `dropArea`, `_filename`, `sheetInfo`, `to`, `numFrame`; physics `_body`, `_bodyA`, `_bodyB` | component view + layer table, populated from `UI.scene.model.components.layers` | animation `_target`, replacement masks/drop areas, physics bodies |
| `color` | `tapListenerColor` | any name containing `color` / `Color` | `colorPicker`; a **double-tap** opens the eyedropper instead | breadcrumb color, shape/text fill color, layer color props |
| `audio` | `tapListenerAudio` | action command `audio` | component view + audio table | action command `_target` |
| `imageFile` | `tapListenerImage` | `imageFile` | `editor.parts.imagePicker`; writes both filename and `imageFolder` | filter effects of type `image` |
| `action` | `tapListenerAction` | `onTapActionSet`: `onComplete` (class props), plus `onTap`, `onMoved`, `onDropped`, `onReleased`, `onCollision` (action box) | `buttonContext` menu (`New` / `Select`) → action table / action editor | animation `onComplete`, interaction callbacks |
| `posXY` | `tapListenerPosXY` | `x`, `y` when the editor class is `animation` or `physics` | point A / point B dragger popups; also substitutes `bodyA.x` / `bodyB.x` from the scene | physics body positions, animation point editing |
| `group` | `tapListenerGroup` | `others` | component view + group table | group-valued properties |
| `variable` | `tapListenerVariable` | `variable` | component view + variable table | action commands that read/write a variable |
| `valueType` | `tapListenerValueType` | action command `valueType` | radio group for the variable's value type | action command `valueType` |
| `boundaries` | `tapListenerShape` | *(no current prop)* | opens the action table for the given action box | reserved / legacy |
| `easing` | `tapListenerEasing` | `easing` | `editor.picker.easing` grid, positioned left of the panel | animation and particles easing |
| `filters` | `tapListenerFilters` | `_effect` | `editor.picker.filters` (filter / composite / generator) | the Filter animation class |
| `anchor` | `tapListenerAnchor` | `anchorX`, `anchorY` | `anchorPopupController` (anchor point on the object) | layer / shape transforms |
| `valuePopup` | `tapListenerValuePopup` | `alpha`, `blendMode`, `height`, `width`, `x`, `y`, `rotation`, `xScale`, `yScale`, `randXStart/End`, `randYStart/End` | `valuePopupController` numeric dial/popup | transform props outside animation/physics |
| `pageEffect` | `tapListenerGotoEffect` | action command `pageEffect` | `editor.picker.gotoSceneEffect` list | `page.gotoPage` effect |
| `pageName` | `tapListenerGotoName` | action command `pageName` | `editor.picker.gotoScenePageName` list of pages | `page.gotoPage` target |
| `referencePoint` | `tapListenerReferencePoint` | `referencePoint` | `editor.picker.referencePoint` list | animation / layer options |
| `attachToEdge` | `tapListenerCheckbox` | `attachToEdge` | `editor.picker.checkbox_responsive` (responsive checkbox) | responsive layout props |
| `boolean` | `tapListenerBoolean` | any property whose value is a boolean | toggles `true` / `false` in the field, no popup | any boolean prop |
| `numFrames` | `tapListenerNumFrames` | `numFrames` | recomputes sheet width/height after the field changes | sprite sheets |

Three pickers are not reached through `M.handler` at all:

- `editor/picker/name.lua` — name dialogs used by rename/create flows.
- `editor/picker/confirmation.lua` — yes/no dialogs in rename and page-icon flows.
- `editor/picker/jsonSelector.lua` — the shape editor's JSON picker.

## Reading a panel

A few rules that hold on every `*Props` panel, not just Blink:

1. **Tap the label, not the field.** The field is a native text input; tapping it starts editing text.
2. **Grey row means "type it".** `delay`, `duration`, `loop` are numbers the editor parses on Save; there is no unit picker.
3. **Booleans never open anything.** The label flips the value; the new value is visible immediately.
4. **`_name` / `_target` / `_type` / `_file` prefixes** are internal keys (`name`, `target`, `type`, `filename`) that the panel renames to keep them near the top of the sorted list. `_target` is the one that opens a table.
5. **A picker writes back into the field.** Most pickers only change the panel; **Save** is what writes the `*Props` data. Two preview immediately: the fill color (`basePropsControl.enableFillColor`, disabled for the animation editor) and the image picker (`targetObject.fill`).

## Try it on the sample book

```lua
-- Solar2D/main.lua
env.book = "animation"
env.page = "blink"
env.mode = "development"
```

Open the project in the Solar2D Simulator, click the layer icon in the top bar (component view), select `rect_0` → the Blink class editor opens on the right. On the animation sample, the Blink class is assigned in `App/animation/components/blink/layers/rect_0_blink.lua` (`class = "blink"`).
