---
title: "Assets"
chapter: true
weight: 14
translation: pending
translation_note: English body; Japanese pending
---

## Assets

- audios
  -  long
  -  short
  -  sync
      -  en
      -  jp

      http://kwiksher.com/doc/kwik_toolset/layers_and_replacements/sync_audio_and_text/#working-with-audacity

-  (fonts)
-  (images)
    - (pageX)
-  particles

    https://forums.solar2d.com/t/roaming-gamer-particle-editor-2-now-free/342432

    http://www.effecthub.com/

-  sprites
-  (thumbnails)
-  videos
-  www

TBI

- SVG, WEBP and QOI

  https://forums.solar2d.com/t/graphics-extensions-for-solar2d/354890

  https://github.com/ANSH3LL/Graphics-Extensions-for-Solar2D

  Webp
  - https://developers.google.com/speed/webp
  - https://www.profuture.co.jp/mk/column/40040

  QOI
  - https://qoiformat.org/

  - https://qiita.com/yuji_yasuhara/items/98973742caafc82c2696


  TODO: resvg for macOS/iOS
    - https://github.com/phoboslab/qoi
    - https://github.com/RazrFalcon/resvg
        - https://github.com/yisibl/resvg-js
    - https://github.com/nothings/stb/blob/master/stb_image.h
    - https://github.com/webmproject/libwebp

- physics

  - Physics editor

    https://www.codeandweb.com/physicseditor

  - collision editor in tile map editor

    https://doc.mapeditor.org/en/stable/manual/editing-tilesets/#tile-collision-editor

  - joints?

    https://github.com/labolado/Labo-2D-Game-Level-Editor-For-Solar2D/tree/master

- path animation

- normal map

  Kwik4 how to use a normal map for dynamic lighting effect

  Sprite Illuminator to create a normal map
  https://www.codeandweb.com/spriteilluminator

  1. Create a normal map in sprite illuminator
  2. Export the normal map
  3. Import the map png to photoshop
  4. Use normalMapWith1PointLight from

  normal map of image sheet is not supported yet in Corona SDK. you can only use a single image of normal map

    <img src="{{< ref-img "./img/normal_map.png" >}}" width="300" class="popup-image">

  https://kwiksher.com/blog/2020/06/19/relighting-a-photo-image/


- **Spine**

  https://esotericsoftware.com/

  http://kwiksher.com/doc/kwik_tutorial/animations/spine_animation/


  - papagoya lip sync with Spine

    https://kwiksher.com/blog/2017/05/23/lip-sync-spine/

    https://lostmarble.com/papagayo/

    <img src="{{< ref-img "./img/2023-07-08-20-52-52.png" >}}" width="300" class="popup-image">

- PNGs

  Adobe  Character Animator

  https://kwiksher.com/blog/2019/08/28/character-animator-png-sequence/


-  jig-saw puzzle

  https://www.kwiksher.com/doc/kwik_tutorial/interactions/drag_kwikcatpuzzle/

- tiledmaps

  Berry

  - https://github.com/kwiksher/Tiled_Sample/blob/main/kwik_tiled_sample.md

    <img src="{{< ref-img "./img/2023-07-08-21-19-21.png" >}}" width="300" class="popup-image">

    > https://doc.mapeditor.org/en/stable/manual/worlds/

  Qiso Isometric

  - https://www.solar2dplugins.com/plugins/qiso-isometric-tilemap-engine

  - https://qiso.qweb.co.uk/samples

  - https://forums.solar2d.com/t/qiso-isometric-engine-updates/353951

- crossword?

  https://kwiksher.com/blog/2020/11/13/finger-tracing-crossword/

  <img src="{{< ref-img "./img/2023-07-08-21-19-52.png" >}}" width="300" class="popup-image">

- Inkey

  https://github.com/kwiksher/inky-lua-src

  <=> chatGPT ⭐️

- Storyboard Editor

  - markdown
  - json

    https://kwiksher.com/blog/2020/06/17/storyboard-viewer/

  Fountain script

  https://wonderunit.com/

  - storyboarder

    https://wonderunit.com/storyboarder/

    <=> StableDiffusion ⭐️

  - characterizer
  - script assistant

- Comic

  https://kwiksher.com/blog/2019/08/31/camera-frame-zoom-pan/

---
### model

```lua
  UI.editor.assets = {
    audios = {
      {
        name = "click.mp3",
        path = "audios/short",
        links = {{page = "page1"}}
      }
    },
    videos = {
      {
      name = "videoA.mp4",
      path = "videos",
      links = {{page= "page01", layers = {"layerOne"}}}
      },
      {
        name = "videoB.mp4",
        path = "videos",
        links = {{page= "page01", layers = {"layerTwo"}}}
        }
    },
    sprites = {}

  }
```

### UI

TBI
- displaying layer's name(s) that is linked to each media
- select a media and create a new layer with a replacement component
  -  or layer selectbox to choose one for the replacement

<img src="{{< ref-img "./img/2023-07-04-22-09-43.png" >}}" width="600" class="popup-image">

Create a new layer with a selected media

1. select filename

    preview video?

1. select the icon on the top of asset table
    switch component view.

    <img src="{{< ref-img "./img/2023-07-05-14-17-23.png" >}}" width="600" class="popup-image">

    Please select a layer for replacement or hold + key to add a new layer

    > TODO if assetTable is open, don't show layer props Table

    > save button will add a layer as same as the filename w/o extension

    > renaming  a layer needs to update layerName_class.lua, models and the entry in layers table in index.lua. Use layer properties for renaming

1. edit control props

    > TODO hide the icons of asset table

    > TODO update video props

    <img src="{{< ref-img "./img/2023-07-05-14-21-00.png" >}}" width="600" class="popup-image">

1. save button

    > TODO

    <img src="{{< ref-img "./img/2023-07-05-14-36-50.png" >}}" width="400" class="popup-image">

---
### REST API

editor asset
selectors.tree new, modify, delete (hide filter for selectbox)
show (doGet)  > assetsTable

```
/book/assets
/book/assets/audios
/book/assets/audios/short
/book/assets/audios/long
/book/assets/audios/sync
/book/assets/images
/book/assets/sprites
/book/assets/videos
```

- doPut

  >  assets audio, video, spritesheet, synctext

  >  fetch it from url

  >  openapi plugin whisper with timecode? ⭐️

  >  dummy assets from sample and rename to use it

- doPost for an asset to preview?

  this needs a position to tell where to insert it in layers'tree so use

    ```
    POST /book/page/newLayer/?class=video

    file: video.mp4

    ```

- save it to App/book/models/assets.json

    lfs to traverse files in asset folder  except images. This table is also updated from replacement tools
    for instance, user selects a video replacement and choose a videoA.mp4 to layerOne on page1,

  - page1/layerA_video.json

  - assets.json from the lua table editor.assets
    ```lua
    {
      audios = {},
      fonts = {},
      -- images = {}
      particles = {},
      sprites = {},
      videos = {
        {
        name = "videoA.mp4",
        path = "videos",
        links = {{page= "page01", layers = {"imageOne"}},
                {page= "page02", layers = {"iamgeTwo"}}}
        },
      },
    }
    ```

editor > assets
  - select

    videoA.mp4 layers = page1/layerOne,  page2/layerTwo

    option only current page

  - add

      a new layer is added to index.lua with the asset class with default props on a current page

  - modify

      edit and save properties

  - delete

    remove layers, option to delete from a disk


---
###  BinaryArchive

  https://github.com/siudesu/BinaryArchive

### [Bookstore tool](/bookstore/server/)

Use BookServer/compress_assets/main.lua

