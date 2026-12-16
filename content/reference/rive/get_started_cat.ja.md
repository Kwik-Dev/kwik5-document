---
title: 猫の作成
weight: 30
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5a7e0177e267de79
translated_at: "2026-12-16"
---

- [ ] 猫のアニメーションのリファレンス、またはRiveのチュートリアルやマーケットをウェブで検索する

  -  https://community.rive.app/c/staff-picks/math-is-a-croc

ステップ

1. Framerをテンプレートとして使用したRiveチュートリアルのレイアウト

> Rive 101 - 8.5 ダイナミックコンポーネントを使用したリフロー

    timelines
    - ポートレート
    - 風景

    => export to the two movies or png sequences

1. メインのSVGコンテンツ（ヘッドホンをつけた猫）の背景PNGを差し替えます
1. 猫の顔を正面に向けて、その後にロボットのようなスタイルに変更できますか？

[Riveによるインタラクティブなロボット](https://www.youtube.com/watch?v=r_468Xu6TNA)

```
Fefly an illustration of a cute cat listening music wearing headphones, musical wave, neon theme
```

Framer
- https://www.framer.com/academy/

  - [ワークショップ：Framerでフルイドレイアウトをデザインする](https://www.framer.com/academy/lessons/framer-fundamentals-designing-fluid-layouts) - [ワークショップ：Framerでブレイクポイントを作成する](https://www.framer.com/academy/lessons/framer-fundamentals-breakpoints)


Rive
- [RIVEとReactで、Web開発に人間のようなアニメーションを](https://medium.com/design-bootcamp/bringing-human-like-animation-to-life-with-rive-and-react-2a5de706c544)

> 逆方向に動くコントロールバック

> Firefly_cat3

- ターゲットとしてのカーソル
- groupとしてのcontrol_front - 制約事項
    - 強み
    - カーソルとしてターゲットを選択

- ステートマシン > リスナー - ヒットボックスの整列 > ポインターの移動 > カーソルの整列

{{<img src="./img/2025-05-17-18-06-34.png" width="600" class="popup-image">}}

---

## 自動販売機UI

### メイン

{{<img src="./img/2025-05-17-19-31-59.png" width="800" class="popup-image">}}

- メイン > 入力 > 画面選択

  - 購入する - フレーバーを選択 - メイン画面 - 数量・価格 - パルス - マイナス - 取得 - キャンセル

  ### 画面を選択


{{<img src="./img/2025-05-17-19-38-42.png" width="800" class="popup-image">}}

  - 画面から選択 - メイン画面からフレーバーを選択

  #### キャンセル画面を表示

{{<img src="./img/2025-05-17-20-07-21.png" width="600" class="popup-image">}}

  - リスナー：ヒットを取得 > スクリーンをオンにして楽しむ

  #### 画面をお楽しみください

  - リスナー: {{<img src="./img/2025-05-17-20-00-50.png" width="600" class="popup-image">}}

{{<img src="./img/2025-05-17-19-46-50.png" width="800" class="popup-image">}}


  #### ゲーム画面

  - リスナー：ここをタップ > 押されました

{{<img src="./img/2025-05-17-20-14-31.png" width="600" class="popup-image">}}

  - タイマーがオンの状態です

{{<img src="./img/2025-05-17-20-16-17.png" width="600" class="popup-image">}}

{{<img src="./img/2025-05-17-19-50-49.png" width="800" class="popup-image">}}