---
title: PSDのスクリーンサイズと向き
weight: 30
aliases:
  - "/get_started/screen_size_orientation/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 985de7058a53642d
translated_at: "2026-12-16"
---


## Kwik Actions .atn

Photoshop/book フォルダ内に、Photoshop アクション用の .atn ファイルがあります。

{{<img src="./img/2024-11-16-22-49-34.png" width="300" class="popup-image">}}

{{<img src="./img/2024-04-12-15-05-38.png" width="300" class="popup-image">}}

Actionsパネルのサブメニュー（ハンバーガーアイコン）から「Load Actions」を選択することでインストールできます。

{{<img src="./img/2024-11-16-22-53-59.png" width="600" class="popup-image">}}

### 1024x768 から iPhone(2776x1440) へ

ステップ1. セーフエリア 1920x1280 を表示
  - すべてのレイヤーを選択し、展開します。 ステップ2：2776 x 1440を表示 - 背景レイヤーを選択します - 2776x1440の長方形を覆うように変形します

{{<img src="./img/2025-08-04-13-48-00.png" width="600" class="popup-image">}}

{{<img src="./img/2025-08-04-13-55-44.png" width="600" class="popup-image">}}


> [!TIP] 幅と高さが偶数の画像を使用してください。偶数にすることで、バイリニア補間が利用可能になります。

- [ ] TODO 幅や高さが奇数の画像は自動的にリサイズされ、その後 Kwik が小型デバイス向けの画像を生成します。

---

## Solar2D

## config.lua

```
width = 320,
height = 480,
scale = "letterBox"
```

- https://forums.solar2d.com/t/content-positioning/355677/11

- https://forums.solar2d.com/t/image-scaling/150116/10

幅 1080、高さ 1620

- https://coronalabs.com/blog/2018/08/08/understanding-content-scaling-in-corona/

- https://forums.solar2d.com/t/from-the-blog-understanding-content-scaling-in-corona/348296

config.lua は常にポートレート（縦向き）の向きを前提として書き込まれます

- https://forums.solar2d.com/t/image-scaling/150116/

1.5は細かな変更ですが、2x画像を2160pxのディスプレイまで待つ必要がなくなり、1620pxのスクリーンから使用できるようになります。

- https://github.com/SpyricGames/Solar2D-Plugins-Public

画面


## build.settings

### デフォルトの横向き設定

#### landscape.psd

- iPad Air 1536 x 2048

{{<img src="./img/2023-11-24-12-03-50.png" width="300" class="popup-image">}}

    => landscape to portrait

{{<img src="./img/2023-11-24-12-04-20.png" width="200" class="popup-image">}}

> デバイスをポートレートモードに回転させたときのみ、ディスプレイオブジェクトが中央に表示されます。

- iPhone X 1125x2436

{{<img src="./img/2023-11-24-12-03-02.png" width="400" class="popup-image">}}

横向きから縦向きへ

{{<img src="./img/2023-11-24-12-09-25.png" width="200" class="popup-image">}}


    #### portrait.psd
    {{<img src="./img/2023-11-24-12-21-34.png" width="400" class="popup-image">}}

    => landscape to portrait

    {{<img src="./img/2023-11-24-12-19-44.png" width="200" class="popup-image">}}

---
### デフォルトのポートレート

#### portrait.psd


- iPad 1536 x 2048

{{<img src="./img/2023-11-23-21-14-09.png" width="300" class="popup-image">}}

    => portrait to landscape

    {{<img src="./img/2023-11-23-21-15-17.png" width="300" class="popup-image">}}

> リサイズされた表示オブジェクトと、その両側の黒い領域が表示されます。



- iPhone X 1125x2436

{{<img src="./img/2023-11-23-20-44-57.png" width="240" class="popup-image">}}

    => portrait to landscape

{{<img src="./img/2023-11-24-12-14-51.png" width="500" class="popup-image">}}

  #### landscape.psd

{{<img src="./img/2023-11-24-12-26-16.png" width="300" class="popup-image">}}

縦向きから横向きへ

{{<img src="./img/2023-11-24-12-17-14.png" width="600" class="popup-image">}}