---
title: "アニメーションツール"
chapter: true
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: d7d718ff57a120f3
translated_at: "2026-12-16"
---

クラス

| 名前 | アイコン | 概要 |
|---|---|---|
| リニア | <img src="{{< ref-img "./img/icons/animLinearColor_over.png" >}}" width="48" class="popup-image"> | ある地点から別の地点へ、スムーズでダイレクトなアニメーションを作成します。 |
| Blink | <img src="{{< ref-img "./img/icons/animBlinkColor_over.png" >}}" width="48" class="popup-image"> | オブジェクトを繰り返し表示・非表示にします。 |
| バウンス | <img src="{{< ref-img "./img/icons/animBounceColor_over.png" >}}" width="48" class="popup-image"> | バウンス効果をシミュレートします。 |
| フィルター | <img src="{{< ref-img "./img/icons/animFilterColor_over.png" >}}" width="48" class="popup-image"> | オブジェクトにアニメーション付きのビジュアルフィルターを適用します。 |
| パス | <img src="{{< ref-img "./img/icons/animPathColor_over.png" >}}" width="48" class="popup-image"> | 定義されたパスに沿ってオブジェクトをアニメーションさせます。 |
| Pulse | <img src="{{< ref-img "./img/icons/animPulseColor_over.png" >}}" width="48" class="popup-image"> | 拡大・縮小のエフェクトを作成します。 |
| 回転 | <img src="{{< ref-img "./img/icons/animRotationColor_over.png" >}}" width="48" class="popup-image"> | オブジェクトを回転させます。 |
| シェイク | <img src="{{< ref-img "./img/icons/animShakeColor_over.png" >}}" width="48" class="popup-image"> | 揺れをシミュレートします。 |
| 切り替え | <img src="{{< ref-img "./img/icons/animSwitchColor_over.png" >}}" width="48" class="popup-image"> | 異なる状態や画像の間で切り替えます。 |

## レイヤーアニメーション

## グループアニメーション

グループアニメーションと、グループ内のレイヤーアニメーションを組み合わせて使用できます。

例えば、グループ内のレイヤーに回転アニメーションを設定し、そのグループ自体には位置を移動させるリニアアニメーションを設定するといった使い方が可能です。

### レイヤーへのアニメーション適用

例えば、赤い三角形が720度回転します。
- x, y から - nil - rotation: 720 - scale: 0.2 へ

  <img src="{{< ref-img "./img/2024-12-24-21-20-02.png" >}}" width="1600" class="popup-image">

### グループにアニメーションを適用

group0 の位置が (200, 0) に移動します

- group0_linear.lua ```lua M.to = {
    x     = 200,
    y     = 0,
    --
    alpha = 1,
    yScale   = 1,
    xScale   = 1,
    rotation = 0,
}
  ```

  <img src="{{< ref-img "./img/2024-12-25-14-54-20.png" >}}" width="1600" class="popup-image">

### Path Animation

- Photoshop/animation/path.psd

  <img src="{{< ref-img "./img/2025-01-26-15-37-52.png" >}}" width="1600" class="popup-image">

  <img src="{{< ref-img "./img/2025-01-26-15-38-38.png" >}}" width="300" class="popup-image">

  - PathSnow closed
  - PathStar open

- Solar2D/animation/path

  <img src="{{< ref-img "./img/2025-01-26-17-37-16.png" >}}" width="1600" class="popup-image">

  select a path json file that has been generated with Kwik exporter in Photoshop. You can find it the image folder of images generated

  - App/book/assets/images/{page name}/
