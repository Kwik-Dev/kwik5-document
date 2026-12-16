---
title: "レイヤーのプロパティ"
chapter: true
weight: 1
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 2498b4a594d060f1
translated_at: "2026-12-16"
---

- [ ] プロパティ - [ ] infinity
    - [ ] 方向 - [ ] layerAsBg - [ ] jpegとしてレンダリング - [ ] 配置 - [ ] blendMdde
- 言語
- [ ] コードを追加

## プロパティ

<img src="{{< ref-img "./img/icons/layerPropColor_over.png" >}}" width="48" class="popup-image">

<div style="display: flex;">
  <div style="width: 50%;">
    The following properties can be set for each layer:
    <img src="{{< ref-img "./img/2025-02-26-18-53-59.png" >}}" width="600" class="popup-image">
  </div>
  <div style="width: 50%; padding-left: 20px;">

  ```lua
  M.properties = {
    {{#properties}}
    blendMode = "{{blendMode}}",
    height    = {{height}},
    width     = {{width}} ,
    kind      = "{{kind}}",
    name      = "{{name}}",
    type      = "{{type}}",
    x         = {{x}},
    y         = {{y}},
    alpha     = {{alpha}},
    --
    align       = "{{align}}",
    randXStart  = {{randXStart}},
    randXEnd    = {{randXEnd}},
    randYStart  = {{randYStart}},
    randYEnd    = {{randYEnd}},
    --,
    xScale     = {{xScale}},
    yScale     = {{yScale}},
    rotation   = {{rotation}},
    --,
    ---
    {{/properties}}
  }
  ```
  </div>
</div>

- mX, mY: シミュレーター上の座標、（x,y）はPhotoshopのレイヤープロパティの座標

## 言語

<img src="{{< ref-img "./img/icons/setLangColor_over.png" >}}" width="48" class="popup-image">

kwik editorで多言語機能を使用する前に、PhotoshopのKwik Exporterを使用して言語ごとに画像を書き出しておく必要があります。

1. レイヤーグループを作成し、言語コードの名前を付けたレイヤーを作成します。
2. レイヤーグループを選択し、Kwik Exporterを使用します：Layer Groups > Unmerge

例えば、lingualSample/page2.psd には father、flyOver、fly、which の4つのレイヤーグループがあります。そのすべてに「en」、「jp」、「sp」、「pt」のレイヤーが含まれています。


   <img src="{{< ref-img "./img/2025-02-27-11-14-48.png" >}}" width="1600" class="popup-image">


   <img src="{{< ref-img "./img/2025-02-27-11-18-53.png" >}}" width="600" class="popup-image">

kwik editorで親レイヤーを選択し、言語アイコンをクリックします

- langClassDeleget: true

falseに設定すると、レイヤーグループ内の各レイヤーに対して、異なるアニメーションやボタンなどを個別に割り当てることができます。trueに設定すると、レイヤーグループの最初のレイヤーにクラスを指定するだけで、Kwikが残りのレイヤーすべてにそのクラスを適用します。

  <img src="{{< ref-img "./img/2025-02-27-11-20-59.png" >}}" width="600" class="popup-image">

保存してください。言語コードに従ったレイヤーのみがシミュレーターに表示されます（デフォルト設定は main.lua で指定されています）。

  <img src="{{< ref-img "./img/2025-02-27-11-24-56.png" >}}" width="600" class="popup-image">

## コードを追加

<img src="{{< ref-img "./img/icons/addCodeColor_over.png" >}}" width="48" class="popup-image">
