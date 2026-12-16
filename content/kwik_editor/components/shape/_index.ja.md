---
title: "シェイプツール"
chapter: true
weight: 5
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5de51a58303e9386
translated_at: "2026-12-16"
---

<img src="{{< ref-img "./img/toolShapeColor_over.png" >}}" width="48" class="popup-image">

クラス

| 名前 | アイコン | 概要 |
|---|---|---|
| 長方形 | <img src="{{< ref-img "./img/shapeRectColor_over.png" >}}" width="48" class="popup-image"> | 長方形を作成します。 |
| 楕円 | <img src="{{< ref-img "./img/shapeEcllipseColor_over.png" >}}" width="48" class="popup-image"> | 楕円形を作成します。 |
| テキスト | <img src="{{< ref-img "./img/shapeTextColor_over.png" >}}" width="48" class="popup-image"> | テキスト要素を作成します。 |
| 画像 | <img src="{{< ref-img "./img/shapeImageColor_over.png" >}}" width="48" class="popup-image"> | 画像要素を作成します。 |

### コンテキストメニュー
- 編集 - 移動 - サイズ変更 - 回転

    <img src="{{< ref-img "./img/2025-01-10-11-06-04.png" >}}" width="1600" class="popup-image">

### 長方形用イメージピッカー

例えば、imageFolder を使用して、image > imageFile プロパティに画像 (.png) を設定することができます。

- imageFile: title2.png
- imageFolder: App/shape/asset/image

利便性を高めるため、imageFile プロパティをクリックすると、サムネイルが表示され、画像を選択できるようになります。サムネイルパネル内の画像は App/{{book}}/assets/{{page}}/images フォルダから取得されます。画像を assets/{{page}}/images フォルダに手動でコピー＆ペーストすることも可能です。

  <img src="{{< ref-img "./img/2025-01-10-11-08-44.png" >}}" width="1600" class="popup-image">