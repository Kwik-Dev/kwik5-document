---
title: "スプライト"
weight: 20
summary: "スプライトアセット：PNG形式のイメージシート、およびそれに対応するsheetInfo.lua、framesテーブル、そしてスプライトクラスが保持するシーケンスデータで構成されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 9f4de27d62e1fea4
translated_at: "2026-12-16"
---

スプライトシートは、`App/<Book>/assets/sprites/`における2つのファイルの**ペア**です。

- `uma.png` — パックされた画像シート（`@2x` / `@4x` バリアントがこれに隣接します）
- `uma.lua` — シート情報：シートをパックした際のフレームの矩形範囲

両方の名前が一致している必要があります。Asset Viewには`.png`がリストされ、クラスが必要になった際、エディタはその名前で`.lua`を見つけ出します。

<img src="{{< ref-img "./img/sprites-list.png" >}}" width="400" class="popup-image">

## レイヤーにシートをアタッチする

1. レイヤーに `sprite` クラス（Asset View → **Sprites**）を適用してから、シートを選択します。
2. **sheetInfo** プロパティをクリックした後、アセットテーブルにあるシートの `.png` を**もう一度**クリックします。すると、Kwik は同じ名前の `.lua` を探し、そこからフレームを読み込みます。

   <img src="{{< ref-img "./img/sprite-sheetinfo.png" >}}" width="400" class="popup-image">

3. **デフォルト**のシーケンスを選択し、フレーム数を設定します。`uma.png`は8フレームです。

   <img src="{{< ref-img "./img/sprite-sequence.png" >}}" width="600" class="popup-image">

パネルに表示されているスプライトクラスのプロパティ：

<img src="{{< ref-img "./img/sprite-props.png" >}}" width="600" class="popup-image">

## シート情報のLua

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

[Solar2Dのイメージシート](https://docs.coronalabs.com/guide/media/imageSheets/index.html)が求める形状と同じものを、[Texture Packer](https://www.codeandweb.com/texturepacker/tutorials/how-to-create-sprite-sheets-and-animations-with-solar2d)が自動で作成します。

## クラスファイル

`App/<Book>/components/<page>/layers/<layer>_sprite.lua`は、シートとシーケンスを保持します：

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

パネル下部にあるシーケンスエディタで編集するのは`sequenceData`です。各シーケンスは、`start`からの`count`であるか、あるいは明示的な`frames`リストのいずれかになります。

```lua
-- App/<Book>/components/<page>.lua
layers = {
  { bg     = {} },
  { layerA = { class = { "sprite" } } },
},
```

デフォルトは `sheetInfo = NIL` です。これが nil の場合、エディタは `.png` の横にある `.lua` からシートのコンテンツサイズとフレーム数を取得します。そのため、ステップ2では数値を入力するのではなく、そのファイルを読み込むという説明になっています。

## 置換クラス

スプライトの開始方法には2通りあります。まずスプライトシートを選択してから `_target` を設定する方法と、先にレイヤーにクラスを追加してから `_filename` を設定する方法です。これらの詳細は、[Replacement → Spritesheet](../components/replacement/spritesheet.md) 内のクラスのドキュメントに記載されています。

## プレイ中

このシートは、登録された名前でレイヤーのスプライトを指定する[sprite action commands](../actions/Replacements/sprite/_index.md) (`play`, `pause`)によって制御されます。
