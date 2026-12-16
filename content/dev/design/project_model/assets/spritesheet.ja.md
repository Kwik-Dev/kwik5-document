---
title: "Spritesheet"
chapter: true
weight: 14
translation: pending
translation_note: English body; Japanese pending
---

Spritesheet asset


> TODO rename it as Imagesheet?

- Sample slots.png

  > slots imagesheet is downloaded from https://roaminggamer.github.io/RGDocs/pages/Plugins/texturepackerhelpers/
  https://github.com/roaminggamer/RG_FreeStuff/raw/master/myPluginSamples/texturepackerhelpers/sample.zip

  {{<img src="./img/2023-07-08-20-17-29.png" width="200" class="popup-image">}}

    ```
    {
      filename = "slots.png",
      sheetInfo = "slots.lua",
    }
    ```


- Sample butflysprite.png

  {{<img src="./img/butflysprite.png" width="200" class="popup-image">}}

  - Frame 188 x 188
  - Sheet Width 376 Height 188

    ```
    {
      filename = "butflysprite.png",
      sheetInfo = {
        width = 188,
        height = 188,
        sheetWidth = 376,
        sheetHeight = 188,
      }
    }
    ```

  the above example has sheetInfo value but it could be empty for the first time when user just puts an imagesheet file in the assets folder. The sheet info is specified by Spritesheet replacement tool in editor later.



---
Adobe Animate

  https://kwiksher.com/blog/2019/08/09/sprite-sheet-from-adobe-animate/
