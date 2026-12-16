---
title: "スプライトシート"
chapter: true
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 96b1932b28a6d1c1
translated_at: "2026-12-16"
---

スプライト作成を開始する方法は2通りあります。

 1. アセットテーブルからイメージシートを選択してください
    1. 次に、_target プロパティをクリックしてレイヤーを選択します。

 2. スプライトシートを置換するレイヤーを選択し、spritesheet replacement toolをクリックしてから、**_filename** プロパティをクリックしてスプライトシート画像を選択してください。


スプライトシートには、いずれかの sheetType が含まれています。
- サイズが統一された

PNGファイルです。プロパティパネルでスプライトの幅と高さをそれぞれ手動で設定する必要があります。

- sheetInfo - texture packer

imagesheetのPNGファイルとLuaファイル（フレームデータ）のペアを使用します。Luaファイルは**sheetInfo**プロパティで指定できます。

---
## sheetInfo Lua (Texture Packer) を使用

サイズが統一されたスプライトシートの前の例では、**_filename** プロパティを使用して各スプライトの幅と高さを計算していました。TexturePacker で作成されたスプライトシートには、スプライトシートの情報が含まれた Lua ファイルがあります。_filename の代わりにスプライトシートの画像を選択するには、**sheetInfo** プロパティをクリックしてください。

レイヤーテーブルから、スプライトシートの置換を適用したrect_0を設定します。

{{<img src="img/icons/repSpriteColor_over.png" width="48" class="popup-image">}}

1. 置き換え > スプライトシート

    Default value is displayed. (template/components/pageX/replacement/defaults/sprite.lua).

    {{<img src="./img/2025-02-25-15-07-25.png" width="1600" class="popup-image">}}


2. **sheetInfo** プロパティをクリックした後、assetTable 内にあるシート画像のファイル名（.png）を**もう一度**クリックしてください。

    Kwik will look for .lua with the same name, and set it to sheetInfo, then internally it reads the frames properties set in the lua file.

    {{<img src="./img/2025-02-25-15-08-32.png" width="600" class="popup-image">}}

    A spritesheet consists of a paire of an imagesheet png and sheetInfo lua in assets/sprites folder, properties like sequence data are defined in the sheetInfo lua.

    - [画像シート](https://docs.coronalabs.com/guide/media/imageSheets/index.html)

     - [Texture Packer - CodeAndWeb](https://www.codeandweb.com/texturepacker/tutorials/how-to-create-sprite-sheets-and-animations-with-solar2d)


     A frames table in a sheetInfo lua
     ```lua
      {
          frames =
          {
              {   -- frame 1
                  x = 0,
                  y = 0,
                  width = 232,
                  height = 276
              },
              {   -- frame 2
                  x = 232,
                  y = 0,
                  width = 277,
                  height = 276
              }
          }
      }
      ```


スプライトシートは、assets/sprites フォルダ内の imagesheet PNG ファイル、components/page/layers フォルダ内の layerA_sprite.lua で定義されるシーケンスデータなどのプロパティ、そして layerA のスプライトクラスを宣言する components/page/index.lua で構成されます。

3.  シーケンスデータテーブルで**default**スプライトを選択したら、正しいフレーム数を設定する必要があります。例えば、uma.png の場合は 8 フレームとなります。

    {{<img src="./img/2025-02-25-17-55-18.png" width="800" class="popup-image">}}

    save it.

4. スプライトシートの置換を保存

{{<img src="./img/2024-11-26-13-23-59.png" width="600" class="popup-image">}}

5. シミュレーターが自動的にリロードされます。**option**キーを押しながら、star レイヤーの **sprite** をクリックしてください。

    it will show the sprite properties for editing.

    {{<img src="./img/2025-02-25-17-57-42.png" width="1600" class="popup-image">}}

---
## サイズが統一されたスプライトシート

アセットテーブルから sprites.png を選択します

{{<img src="./img/2025-02-25-14-35-19.png" width="1600" class="popup-image">}}

- sprites.png

{{<img src="./img/2025-02-25-14-36-55.png" width="400" class="popup-image">}}

1. **_target** プロパティのラベルをクリックしてください

    rect_0 is selected

{{<img src="./img/2025-02-25-14-38-10.png" width="600" class="popup-image">}}

2. numFramesの値は64です

{{<img src="./img/2025-02-25-14-40-31.png" width="600" class="popup-image">}}

3. **numFrames**ラベルをクリックすると、numFramesから計算された_widthと_heightがスプライトシートの画像サイズに基づいて更新されます。

    - height: 50
    - width: 50

{{<img src="./img/2025-02-25-14-42-51.png" width="600" class="popup-image">}}


4. 次に、シーケンスデータテーブルのデフォルトの行を選択します。

{{<img src="./img/2025-02-25-17-42-06.png" width="600" class="popup-image">}}

各スプライトは4フレームで構成されているため、**count**入力フィールドには「4」を入力してください。

5. **Preview** をクリックしてスプライトアニメーションを確認し、シーケンスデータを保存してください。データは上部に表示されます。

{{<img src="./img/2025-02-25-17-53-17.png" width="600" class="popup-image">}}


6.  シーケンスデータの行を削除するには、**test** を選択してから **Delete** をクリックしてください。

{{<img src="./img/2024-11-26-12-36-55.png" width="600" class="popup-image">}}

テストは削除されました。

{{<img src="./img/2024-11-26-12-35-52.png" width="600" class="popup-image">}}


7. 保存するとシミュレーターがリロードされ、レイヤーテーブル内に **sprite** が表示されます。

{{<img src="./img/2024-11-26-12-39-11.png" width="600" class="popup-image">}}


"option"ボタン（mac）を押しながらマウスをクリックすると、スプライトのプロパティが表示されます。

---
### シーケンスデータとは何ですか？

https://docs.coronalabs.com/api/library/display/newSprite.html

- 連続フレーム ```lua {
      name="walking",
      start=3,
      count=6,
      time=100,
      loopCount = 0,   -- Optional ; default is 0 (loop indefinitely)
      loopDirection = "bounce"    -- Optional ; values include "forward" or "bounce"
}
  ```

- Non-Consecutive Frames

  ```lua
{ name="walking", frames= { 3, 4, 5, 6, 7, 8 }, -- アニメーションのフレームインデックス（画像シート内） time = 240, loopCount = 0 -- オプション ; デフォルトは0 }
  ```

---

## Copilot

Add more sequenceData if sprites.png

{{<img src="./img/2025-02-25-18-20-31.png" width="600" class="popup-image">}}

```lua
-- これはスプライトの1行目です。charaA、charaB、charaC、charaDのそれぞれについて、2行目、3行目、4行目を追加してもらえますか？

M.sequenceData = { { name = "charaA_1", start = 1, count = 4, time = 1000, loopCount = 0, loopDirection = "forward", }, { name = "charaB_1", start = 5, count = 4, time = 1000, loopCount = 0, loopDirection = "forward", }, { name = "charaC_1", start = 9, count = 4, time = 1000, loopCount = 0, loopDirection = "forward", }, { name = "charaD_1", start = 13, count = 4, time = 1000, loopCount = 0, loopDirection = "forward", }, }
```

Answer

```lua
M.sequenceData = { -- 1行目 { name = "charaA_1", start = 1, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" }, { name = "charaB_1", start = 5, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" }, { name = "charaC_1", start = 9, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" }, { name = "charaD_1", start = 13, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },

    -- Second row
    { name = "charaA_2", start = 17, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaB_2", start = 21, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaC_2", start = 25, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaD_2", start = 29, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },

    -- Third row
    { name = "charaA_3", start = 33, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaB_3", start = 37, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaC_3", start = 41, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaD_3", start = 45, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },

    -- Fourth row
    { name = "charaA_4", start = 49, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaB_4", start = 53, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaC_4", start = 57, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
    { name = "charaD_4", start = 61, count = 4, time = 1000, loopCount = 0, loopDirection = "forward" },
}
```
