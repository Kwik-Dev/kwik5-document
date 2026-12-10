---
title: "Component & Asset"
chapter: true
weight: 1
aliases:
  - "/get_started/component_with_asset/"
---

First of all, you need to put media files into each folder under App/book/assets. Use Finder(Mac) or File Explorer (Win), and copy&paste your pre-made files into them. The folder names under App/book/assets are fixed for kwik editor to use them, so don't change it.

- App/book/asset

  > kwik editor lists media files under App/book/assets folder

  {{<img src="./img/2024-11-22-18-33-01.png" width="400" class="popup-image">}}


  you may create a sub folder, for instance "myvideo" folder in videos folder

    {{<img src="./img/2024-11-22-19-18-21.png" width="400" class="popup-image">}}

    {{<img src="./img/2024-11-22-19-19-29.png" width="300" class="popup-image">}}

- kwik editor > asset view

  Click kwik editor > Asset Icon, then you can select one of them

  {{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}}

  then you will see the following asset types

    - Audio
    - Particles
    - Sprites
    - Synctext
    - Video

  {{<img src="./img/2024-11-22-18-30-55.png" width="400" class="popup-image">}}

  They do not all work the same way once they are listed:

  | type | what makes it work |
  |---|---|
  | **Audio** | an **action** — a sound is not drawn on a layer, so nothing plays it until an action command does (`audio.play`, `audio.fade`, …), or its own `autoPlay` is on |
  | **Particles** | a **layer replacement** — the emitter takes over a layer |
  | **Sprites** | a **layer replacement** — the sheet takes over a layer |
  | **Synctext** | a **layer replacement** — the narration's words are drawn on a layer as it plays |
  | **Video** | a **layer replacement** — the clip is drawn where the layer sits |

> [!NOTE] The two words that are Kwik's own
> **Action** — a named list of commands belonging to one page, stored in
> `App/<Book>/models/<page>/commands/<action>.json`. It is what a button tap, a page load or a timer
> runs, and it is what the editor's action panel edits. The commands one can hold are all
> documented under [Actions](../kwik_editor/actions/_index.md).
>
> **Layer replacement** — a class on a layer that swaps that layer's image for media. The layer keeps
> its position, size and classes; the sheet, emitter or video is drawn there instead and the layer's
> own image is set to `alpha = 0`. Without the class the file is only a file in `assets/` — which is
> why a sheet can sit in the asset table and still do nothing.

Each asset type has its own reference under [Assets](../kwik_editor/assets/_index.md) —
[audio](../kwik_editor/assets/audio.md), [sprites](../kwik_editor/assets/spritesheet.md),
[particles](../kwik_editor/assets/particles.md), [sync text](../kwik_editor/assets/sync.md),
[video](../kwik_editor/assets/video.md). This page is the walkthrough for the two that a page
almost always needs: an audio bed, and a sprite sheet on a layer.

## Audio

  {{<img src="./img/2024-11-22-19-21-29.png" width="400" class="popup-image">}}

  1. App/book/assets/audios/long/GentleRain.mp3

  2. App/book/components/page3/index.lua

      ```lua
      local sceneName = ...
      --
      local scene = require('controller.scene').new(sceneName, {
          name = "page3",
          components = {
            layers = { },
            audios = {
              long  = {"GentleRain", "Tranquility" },
              short ={} ,
            },
            groups = {},
            timers = {},
            variables = {},
            page = { }
          },
          commands = { "onComplete", "play" },
          onInit = function(scene) print("onInit") end
      })
      --
      return scene
      ```

  3. App/book/components/page3/audios/long/GentelRain.lua

      ```lua
      local name = ...

      local props = {
        name     = "GentleRain",
        type     = "stream",
        autoPlay = false,
        channel  = 1,
        folder   = nil,
        filename = "GentleRain.mp3",
      }

      local M = {
        -- name        = {{aname}},
        -- type        = {{atype}},
        -- language    = nil  -- or {"en", "jp"},
        -- filename    = "{{fileName}}",
        -- folder      = nil
        -- allowRepeat = false,
        -- autoPlay    = {{aplay}},
        -- deplay      = {{adelay}},
        -- volume      = {{avol}},
        -- channel     = {{achannel}}
        -- loops       = {{aloop}},
        -- fadein      = {{tofade}},
        -- retain      = {{akeep}}
      }
      -- you can play it with UI.audios[self.name]:play()

      return require("components.kwik.page_audio").set(props)
      ```

  The properties are listed in full under [Assets → Audio](../kwik_editor/assets/audio.md); the
  commands that play it are the [audio action commands](../kwik_editor/actions/Audio/_index.md).

## Spritesheet

A sheet in the asset table is only a file. What makes it play is a **layer replacement**: the
`sprite` class on a layer, which swaps that layer's image for the sheet. The two halves meet in the
class's properties — `filename` (the `.png`) and `sheetInfo` (the `.lua`) — so the steps below are
that meeting being set up, not just a file being chosen.

- The **asset table** is the library: one row per file in `assets/sprites/`. A sheet that no layer
  references still shows there, and still does nothing.
- The **replacement class** is what runs. Tapping a row while a layer is selected creates it on that
  layer — `assetTableListener.lua` dispatches `editor.selector.selectTool` with the asset and
  `isNew = true` — which is the moment the file becomes a component.
- At runtime `layer_spritesheet.lua` builds `display.newSprite(sheet, sequenceData)` at the layer's
  position and sets the layer's own image to `alpha = 0`. The layer keeps its place and its size;
  the sheet takes over how it looks. That hand-over is what "replacement" means here.

`sprites` is one of the **replacements** the editor groups together — beside text, dynamic text,
input text, map, mask, particles, sync, video, web, counter, multiplier and vector
(`../kwik_editor/components/replacement/`). They all follow this shape: an asset supplies the media,
a replacement class names it and decides what the layer becomes. The same is true of the audio in
the section above, where the audio class is the replacement and `filename` names the sound.

The class itself — its two ways of starting a sprite, `_target` / `_filename`, and what else it
carries — is documented at
[Replacement → Spritesheet](../kwik_editor/components/replacement/spritesheet.md).

1. Asset icon > Sprite

   the properties are default. You need to set appropriate values of your spritesheet image.

     {{<img src="./img/2024-11-25-19-08-54.png" width="1080" class="popup-image">}}

2. click  **sheetInfo** property, then click sheet image name (.png) **again** in assetTable.

    Kwik will look for .lua with the same name, and read the frames properties

     {{<img src="./img/2024-11-25-19-20-58.png" width="300" class="popup-image">}}

    A spritesheet consists of a pair of an imagesheet png and sheetInfo lua in assets/sprites folder, properties like sequence data are defined in the sheetInfo lua.

    - [Image Sheets](https://docs.coronalabs.com/guide/media/imageSheets/index.html)

     - [Texture Packer - CodeAndWeb](https://www.codeandweb.com/texturepacker/tutorials/how-to-create-sprite-sheets-and-animations-with-solar2d)

3.  select **default** sprite, and you need to set a correct number of frame count. For instance, uma.png has 8 frames.

    {{<img src="./img/2024-11-25-19-29-18.png" width="600" class="popup-image">}}

  The pair of files, the frames table and the `sequenceData` the class carries are described under
  [Assets → Sprites](../kwik_editor/assets/spritesheet.md).

  #### lua code

  -  App/book/assets/sprites/imagesheet.png

      spritesheet.lua in the same folder has the sheetInfo properties.

  -  App/book/components/index.lua

      ```lua
      local scene = require('controller.scene').new(sceneName, {
          name = "page1",
          components = {
            layers = {
                  {  bg={} },
                  {  layerA={class={"sprite"}} },
            },
            audios = {},
            groups = {},
            timers = {},
            variables = {},
            page = {}
          },
          commands = {},
          onInit = function(scene) print("onInit") end
      })
      ```

  - App/book/components/layers/layerA.lua

      ```lua
        -- layer properties
        local Props = {
          blendMode = "normal",
          height    = 100,
          width     = 100,
          kind      = pixel,
          name      = "layerA",
          x         = display.contentCenterX,
          y         = display.contentCenterY,
          alpha     = 100/100,
        }
      ```

  - App/book/components/layers/layerA_sprite.lua

        > sheetInfo "spritesheet" loads spritesheet.lua in the same folder

        ```lua
          local M = {
          name = "spritesheet",
          class = "spritesheet",
          type  = "uniform-sized", -- TexturePacker, Animate
          properties = {
            sheetType  = "uniform-sized", -- TexturePacker, Animate
            filename = "imagesheet.png",
            sheetInfo = NIL,
            sheetContentWidth  = 376, -- same size or loaded from sheetInfo
            sheetContentHeight = 188, -- same size or loaded from sheetInfo
            numFrames          = 2,   -- same size or loaded from sheetInfo
            width              = 188, -- same size, disable for TP, Aniamte
            height             = 188, -- same size, disable for TP, Animate
           },
          sequenceData = {
            {
                name = "default",
                count = 2,
                loopCount = 0,
                loopDirection = "forward", -- reverse after last frame
                pause = false,
                start = 1,
                time = 1000,
            },
            {
              name = "test",
              frames = {1,2},
              loopCount = 0,
              loopDirection = "forward", -- reverse after last frame
              pause = false,
              time = 1000,
            }
          },
        }
        ```
