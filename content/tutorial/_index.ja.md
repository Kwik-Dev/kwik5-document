---
title: サンプルとチュートリアル
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 8c6f0dfc51b59d13
translated_at: "2026-12-16"
---

## アセットの生成

公開されているリファレンスブック [`biscuit-comes-home`](https://github.com/Kwik-Dev/biscuit-comes-home) に基づいて作成された4つのワークフロー例を紹介します。すべてのプロンプト、パス、数値は、実際に開いて確認することが可能です。生成プロセスを追うために、新たに何かを作り出す必要はありません。各ページには、**Available**（利用可能）なものと、**decided, not built**（決定済みだが未構築）なものが明記されています。このラベルは免責事項ではなく、コンテンツの一部として記載されています。

- [一つのスクリプトですべてのアセットを]({{% relref "/tutorial/generate_pipeline" %}}) — すべての構成要素は、一つのFountainスクリプトと一つのビデオディレクションYAMLから生成されます。そこから、モデル、PSD、Lua、およびリクエストボディが導き出されます。
- [生成: 画像]({{% relref "/tutorial/generate_image" %}}) — 1ページ構成のプレート。テクニカルモデルから、引き伸ばしではなく、拡大した一部をクロップした2776 × 1440の塗り足しを作成します。
- [Generate: a video clip]({{% relref "/tutorial/generate_video" %}}) — 互いに統合できない2つのレンダープロファイル、プローブを含むクロマテイク、そしてランタイムが実際にデコード可能なOgg Theora。
- [Generate: sound effects]({{% relref "/tutorial/generate_sfx" %}}) — 短く、明快な説明：SFXはユーザーが提供するファイルであり、ナレーションは既存のオーディオパスです。
- [生成: Cast LoRA]({{% relref "/tutorial/generate_lora" %}}) — 被写体のID、プロンプトには含めないトリガーワード、そしてその背後にあるデータセット。

未執筆の項目：ページのオーディオ、グループ、ページまたはコンポーネントのコピー

## サンプル

https://github.com/Kwik-Dev/kwik5-sample-books

> 合計：全カテゴリー合わせて93シーン
>

### アニメーション (9)

  <img src="{{< ref-img "./img/Animation.png" >}}" width="600" class="popup-image" >

点滅、バウンス、フィルター、リニア、パス、パルス、回転、スイッチ、震え

### ブック (3)

  <img src="{{< ref-img "./img/Book.png" >}}" width="600" class="popup-image" >

*横向き、縦向き、形状*

### インタラクション (10)

  <img src="{{< ref-img "./img/Interaction.png" >}}" width="600" class="popup-image" >

*ボタン, キャンバス, ドラッグ, パララックス, ピンチ, テキストスクロール, 画像スクロール, シェイク, スピン, スワイプ*

### キーボード (1)

  <img src="{{< ref-img "./img/Keyboard.png" >}}" width="600" class="popup-image" >

*page1*

### KwikTheCat (7)

  <img src="{{< ref-img "./img/KwikTheCat.png" >}}" width="600" class="popup-image" >

*page1, page2, page3, page4, page5, page6, page12*

### LingualSample (4)

  <img src="{{< ref-img "./img/LingualSample.png" >}}" width="600" class="popup-image" >

*ページ1, ページ2, ページ3, ページ4*

### ページ (7)

  <img src="{{< ref-img "./img/Page.png" >}}" width="600" class="popup-image" >

addCode, オーディオ, グループ, 言語, プロパティ, タイマー, 変数

### パーティクル (23)

  <img src="{{< ref-img "./img/Particles.png" >}}" width="600" class="popup-image" >

*air_stars, aurora_3b, big_orange_flame, blood, blue_galaxy, blue_vortex_field, bp_firefly_final, comet, crazy_blue, electrons, fireplace_flame, giving, heart04, hongshizi, im_seeing_stars, lava_flow, my_galaxy, real_popcorn, smoke, trippy, water_fountain, waterfall, wdemitter*

### 物理演算 (11)

  <img src="{{< ref-img "./img/Physics.png" >}}" width="600" class="popup-image" >

*basic, distance, friction, gear, piston, pivot, pulley, rope, touch, weld, wheel*

### 置換 (14)

  <img src="{{< ref-img "./img/Replacement.png" >}}" width="600" class="popup-image" >

カウンター, dynamicText, inputText, マップ, マスク, 乗数, snowman, パーティクル, スプライト, 同期, テキスト, ベクター, ビデオ, ウェブ

### シェイプ (4)

  <img src="{{< ref-img "./img/Shape.png" >}}" width="600" class="popup-image" >

*rect, text, ellipse, image*

