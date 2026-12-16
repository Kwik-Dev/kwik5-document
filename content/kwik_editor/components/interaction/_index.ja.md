---
title: "インタラクションツール"
chapter: true
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: ef96b7c154137a31
translated_at: "2026-12-16"
---

クラス

| 名前 | アイコン | 概要 |
|------|------|-------------|
| ボタン | <img src="{{< ref-img "./img/icons/intButtonColor_over.png" >}}" width="48" class="popup-image"> | タップまたはクリックすることでアクションを実行するインタラクティブな要素 |
| キャンバス | <img src="{{< ref-img "./img/icons/intCanvasColor_over.png" >}}" width="48" class="popup-image"> | 自由なコンテンツ作成と操作が可能な描画エリア |
| ドラッグ | <img src="{{< ref-img "./img/icons/intDragColor_over.png" >}}" width="48" class="popup-image"> | タッチやマウスの操作で、オブジェクトを画面上で自由に移動できるようになります。 |
| パララックス | <img src="{{< ref-img "./img/icons/intParallaxColor_over.png" >}}" width="48" class="popup-image"> | スクロール中に各レイヤーの移動速度を変えることで、奥行きのある視覚効果を生み出します。 |
| ピンチ | <img src="{{< ref-img "./img/icons/intPinchColor_over.png" >}}" width="48" class="popup-image"> | 2本指のピンチ操作で、オブジェクトの拡大・縮小が可能です。 |
| スクロール | <img src="{{< ref-img "./img/icons/intScrollColor_over.png" >}}" width="48" class="popup-image"> | 画面内に収まりきらない、スクロール可能なコンテンツ領域を作成します |
| シェイク | <img src="{{< ref-img "./img/icons/intShakeColor_over.png" >}}" width="48" class="popup-image"> | デバイスのシェイク動作を検知して、インタラクションをトリガーします |
| 回転 | <img src="{{< ref-img "./img/icons/intSpinColor_over.png" >}}" width="48" class="popup-image"> | 指やマウスで円を描くように動かすことで、オブジェクトを回転させることができます。 |
| スワイプ | <img src="{{< ref-img "./img/icons/intSwipeColor_over.png" >}}" width="48" class="popup-image"> | スワイプの方向を検知して、画面遷移やアクションの実行を行います。 |

## 追加設定

- useStrinctBounds

  ```lua
    if dmc.useStrictBounds then
        local bounds = obj.contentBounds
        xDelta = checkBounds( event.x, { bounds.xMin, bounds.xMax } ) - event.xStart
        yDelta = checkBounds( event.y, { bounds.yMin, bounds.yMax } ) - event.yStart
    else
        xDelta = event.x - event.xStart
        yDelta = event.y - event.yStart
    end
  ```

-----

https://docs.coronalabs.com/guide/media/imageMask/index.html
- ヒットマスキング

interactions/book.psd は、PSDファイル内の ReadMe レイヤーグループにある各ボタンとともに公開されます。

- レイヤーグループ: ReadMe - sp - pt - ja - en

<img src="{{< ref-img "./img/2025-01-28-15-49-09.png" >}}" width="1600" class="popup-image">

Kwik Exporter パネル > レイヤーグループ
 - 結合解除

    children of a layer group are exported

  - キャンセル

    one image of a layer group is exported

 - 更新

    it refreshes the current export settings of layer groups


kwikmask レイヤーは、ユーザーがタッチ可能な kwkwitch のボタン領域を指定するために使用されます。

<img src="{{< ref-img "./img/2025-01-28-15-54-37.png" >}}" width="300" class="popup-image">