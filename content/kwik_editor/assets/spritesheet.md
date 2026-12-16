---
title: "Sprites"
weight: 20
summary: "Sprite assets: an image sheet png paired with a sheetInfo lua, the frames table, and the sequence data a sprite class carries."
---

A sprite sheet is a **pair** of files in `App/<Book>/assets/sprites/`:

- `uma.png` — the packed image sheet (`@2x` / `@4x` variants sit beside it)
- `uma.lua` — the sheet info: the frame rectangles the sheet was packed with

Both names must match; the Asset View lists the `.png`, and the editor finds the `.lua` by that
name when the class needs it.

<img src="{{< ref-img "./img/sprites-list.png" >}}" width="400" class="popup-image">

## Attaching a sheet to a layer

1. Give the layer the `sprite` class — Asset View → **Sprites**, then pick the sheet.
2. Click the **sheetInfo** property, then click the sheet's `.png` **again** in the asset table.
   Kwik then looks for the `.lua` of the same name and reads the frames from it.

   <img src="{{< ref-img "./img/sprite-sheetinfo.png" >}}" width="400" class="popup-image">

3. Select the **default** sequence and set the frame count — `uma.png` has 8 frames.

   <img src="{{< ref-img "./img/sprite-sequence.png" >}}" width="600" class="popup-image">

The properties of the sprite class, as the panel shows them:

<img src="{{< ref-img "./img/sprite-props.png" >}}" width="600" class="popup-image">

## The sheet info lua

```lua
{
  frames = {
    {   -- frame 1
      x = 0,   y = 0,
      width = 232, height = 276
    },
    {   -- frame 2
      x = 232, y = 0,
      width = 277, height = 276
    }
  }
}
```

That is the same shape [Solar2D's image sheets](https://docs.coronalabs.com/guide/media/imageSheets/index.html)
want; [Texture Packer](https://www.codeandweb.com/texturepacker/tutorials/how-to-create-sprite-sheets-and-animations-with-solar2d)
writes it for you.

## The class file

`App/<Book>/components/<page>/layers/<layer>_sprite.lua` holds the sheet and the sequences:

```lua
local M = {
  name  = "spritesheet",
  class = "spritesheet",
  type  = "uniform-sized", -- TexturePacker, Animate
  properties = {
    target     = NIL,        -- the layer the sequence is played on
    sheetType  = "uniform-sized",
    filename   = "imagesheet.png",
    sheetInfo  = NIL,
    sheetContentWidth  = 376, -- same size as, or loaded from, sheetInfo
    sheetContentHeight = 188,
    numFrames          = 2,
    width              = 188, -- same size; disable for TexturePacker/Animate
    height             = 188,
  },
  sequenceData = {
    { name = "default", count = 2, loopCount = 0, loopDirection = "forward",
      pause = false, start = 1, time = 1000 },
    { name = "test", frames = {1, 2}, loopCount = 0, loopDirection = "forward",
      pause = false, time = 1000 },
  },
}
```

`sequenceData` is what the sequence editor at the bottom of the panel edits: each sequence is either
a `count` from `start`, or an explicit `frames` list.

```lua
-- App/<Book>/components/<page>.lua
layers = {
  { bg     = {} },
  { layerA = { class = { "sprite" } } },
},
```

`sheetInfo = NIL` is the default: when it is nil the editor takes the sheet content size and frame
count from the `.lua` beside the `.png`, which is why step 2 above reads that file rather than
asking for numbers.

## The replacement class

The two ways to start a sprite — pick the sheet first and then set `_target`, or add the class to a
layer first and then set `_filename` — are documented with the class itself under
[Replacement → Spritesheet](../components/replacement/spritesheet.md).

## Playing it

The sheet is driven by the [sprite action commands](../actions/Replacements/sprite/_index.md)
(`play`, `pause`), which address the layer's sprite by its registered name.
