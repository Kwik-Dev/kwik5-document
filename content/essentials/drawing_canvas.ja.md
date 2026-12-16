---
title: 描画キャンバス
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: eecf8049f5984bf8
translated_at: "2026-12-16"
---

描画キャンバス

画面にタッチして描画するためのキャンバスを作成する手順は以下の通りです。

{{<img src="./img/icons/intCanvasColor_over.png" width="48"  class="popup-image">}}

チュートリアルファイルをダウンロードできます。

TODO kwik5 用の canvas.zip を更新

* https://www.kwiksher.com/tutorials/Kwik4/canvas.zip


## 新規プロジェクト
canvas.psd を開きます。PSDのサイズは1024x768なので、iPad Mini 用の Kwik プロジェクトを作成しましょう。

PSDファイルをKwikに読み込んだ後、すべてのレイヤー名が正しいことを確認するために、一度「Publish」ボタンをクリックしてから画像のエクスポートをオフにするのが推奨される手順です。これで、アニメーションやインタラクションの作成に取り掛かる準備が整いました。

{{<img src="./img/2025-01-29-17-14-32.png" width="1600" class="popup-image">}}

シミュレーター上に公開された画像

{{<img src="./img/2025-01-29-17-47-08.png" width="1600" class="popup-image">}}


## キャンバス

canvas.psd 内の bigCandeice レイヤーは、ユーザーがシンプルなブラシで描画するためのキャンバスとして機能します。Kwik Exporter がレイヤーからキャンバスサイズを検出するためのテクニックが一つあります。

bigCandice レイヤーの左上と右下に小さな正方形があることにご注意ください。レイヤーが完全に透明な場合、Photoshop のスクリプトの仕様により Kwik Exporter がレイヤーの幅と高さを取得できないため、Kwik がサイズを正しく認識するためにこれらの小さな正方形が必要となります。

{{<img src="./img/canvas_psd___100___Layer_1__RGB_8___big.jpg" width="600"  class="popup-image">}}

黄色い背景がない状態の実際の見た目です。白いレイヤーは bigCandice の下に配置されています。

{{<img src="./img/canvas_psd___100___back__RGB_8___1.jpg" width="300"  class="popup-image">}}

### シミュレーター内のKwik Editor
bigCandice レイヤーを選択し、Interactions から Set canvas をクリックします。

{{<img src="./img/2025-01-29-17-16-16.png" width="1600" class="popup-image">}}


プロパティテーブルでは、ブラシのサイズやブラシの色などのデフォルトのプロパティを使用できます。

- 自動保存: true
- brushColor: 0,0,255,1
- ブラシサイズ:10
- canvasColor:255,255,255,1

brushColor と canvasColor のラベルをクリックしてカラーピッカーを開きます

{{<img src="./img/2025-08-24-11-49-44.png" width="300" class="popup-image">}}

カラーを選択した後、ピッカー以外の場所をどこでもクリックするだけで、ピッカーが閉じ、テキストフィールド内のカラー値が更新されます。

{{<img src="./img/2025-08-24-11-53-45.png" width="600" class="popup-image">}}

## インタラクションの作成

これらのボタンが作成され、ユーザーがデバイスを振るとキャンバスが消去されます。

* ブラシサイズ調整ボタン
* ブラシの色を選択するボタン
* 描いた絵をデバイスのフォトギャラリーに保存するためのスクリーンショットボタン
* デバイスを振ってキャンバスを消去します

### ブラシサイズボタン

- 中間レイヤー

   -  インタラクション > Kwik Editor のボタン
      -  onTap > 新規アクション
         -  インタラクション > キャンバス > **ブラシサイズ**

    From Canvas interactions,  create a brush with Size 15 and Alpha 100%.

- largeボタン

but_large のブラシサイズは 30、不透明度は 15% です

### スクリーンショット撮影ボタン

- butCamera

   -  インタラクション > Kwik Editor のボタン
      -  onTap > 新規アクション
         -  インタラクション > キャンバス > **スクリーンショット**


スクリーンショットを撮影してデバイスのフォトフォルダに保存するには、Cameraレイヤーを選択し、スクリーンショット用のボタンを作成してください。


### カラーボタン
- butOrange

次のカラーリングブラシを選択して、Orangeを選択し、Brush Colorボタンを作成します。


オレンジ色のブラシカラーが作成されました


- butWhite

白色のブラシを使用する場合、レイヤーを「butWhite」にします。白を表現するためにすべてのRGB値を255に設定するのではなく、Bの値を252に設定するのが最適です。

- butBlue

    Brush blue.

### シェイクでキャンバスを消去

- インタラクション > シェイク

デバイスを振ることでキャンバスを消去できます。あらかじめ「Project」と「Pages」の「Actions」から、消去アクションを作成しておきましょう。


  - 新しいアクションを作成: act_erase
    - インタラクション > キャンバス > **キャンバスを消去**

    Now Enable shake in Interactions is set with the action above.


#### シェイク

シミュレーターで、Hardwareメニュー > Shake の順に選択してください

{{<img src="./img/Hardware_and_Menubar.jpg" width="600"  class="popup-image">}}

## 備考

Set Canvas機能には、描いた絵を一時フォルダに保存する機能があります。これにより、ページを切り替えた後でも、以前の作品を再開することが可能です。