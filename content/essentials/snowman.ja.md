---
title: Snowmanサンプル
weight: 1
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 16a3ebba5fb9674d
translated_at: "2026-12-16"
---

- [x] 2ページ目 - [x] ツリーのレイヤー用共有アセット - [ ] JPEG形式の背景 - [x] グループアニメーション
    - [x] パスアニメーション

Snowmanのサンプルでは、Kwikでよく使われる以下のテクニックを学ぶことができます。

<!-- toc -->

チュートリアルファイルは以下からダウンロードできます。

- [ ] TODO Kwik5/SnowMan.zip

GitHub リポジトリ [kwik-sample-books](https://github.com/Kwik-Dev/kwik5-sample-books) より


この PSD は Kwik4 の 768 x 1024 サイズであるため、1920x1280 に拡大する必要があります。拡大には Kwik ATN を使用できます。詳細は [Photoshop/screen_size_orientation]({{% relref "/Photoshop/screen_size_orientation" %}}) を参照してください。

{{<img src="./img/2025-02-27-09-58-57.png" width="1600" class="popup-image">}}

---

## Kwik Exporter

- 設定

{{<img src="./img/2025-08-05-10-33-06.png" width="400" class="popup-image">}}

- メニュー

{{<img src="./img/2025-08-05-10-30-18.png" width="400" class="popup-image">}}

  - Photoshopファイル: Photshop\snowMan - Solar2Dプロジェクト: Solar2D\App\snowMan

    if App/snowMan folder is not present, just create it manually in Finder(mac) or Explore (win) or use New Book in settings

    {{<img src="./img/2025-08-05-10-40-33.png" width="400" class="popup-image">}}

### PNGエクスポートを確認

Kwik Exporterで画像を公開する前に、PNGのエクスポートが正常に動作するか確認しておく必要があります。

1. ハットのレイヤーを選択し、右クリックしてコンテキストメニューを表示します。
1. PNGとしてKwik Exporterを選択してください

{{<img src="./img/2025-08-05-10-42-28.png" width="400" class="popup-image">}}

### PSDファイルを選択してください

チェックマークの付いた PSD ファイルを選択してください

{{<img src="./img/2025-08-05-10-45-23.png" width="400" class="popup-image">}}

または、「すべてチェック」のチェックボックスをオンにします

{{<img src="./img/2025-08-05-10-46-19.png" width="400" class="popup-image">}}

### 公開

Publishボタンをクリックしてください

{{<img src="./img/2025-08-05-10-48-24.png" width="600" class="popup-image">}}

ダイアログが表示されたら、**Continue** を選択してください

{{<img src="./img/2025-08-05-10-49-21.png" width="400" class="popup-image">}}

設定ダイアログが表示されたら、**Export** を選択してください

{{<img src="./img/2025-08-05-10-50-14.png" width="400" class="popup-image">}}


### ロードシミュレーター

{{<img src="./img/2025-08-05-10-54-06.png" width="400" class="popup-image">}}

「許可をリクエスト」が表示されたら、「許可」を選択してください。

{{<img src="./img/2025-08-05-10-53-19.png" width="400" class="popup-image">}}

#### macOS

- [ ] TODO スクリーンショット

#### Windows

プロジェクトフォルダ内で **`kwik run`** を実行してください

{{<img src="./img/2025-08-05-10-56-42.png" width="300" class="popup-image">}}


{{<img src="./img/2025-08-05-15-11-08.png" width="600" class="popup-image">}}


---
## 1ページ目

これらは主要なレイヤーです。

* スノーマン
* ハウス
* ツリー
* Please provide the text you would like me to translate.
* 開始

{{<img src="./img/snowman 0001.jpg" width="300"  class="popup-image">}}

#### ハウス
現在、ハウスのレイヤーを制作中のため、Kwikで画像を書き出す際は無視するようにしています。

* レイヤー名の前にダッシュ記号 **-** を追加すると、そのレイヤーは公開されません。

    {{<img src="./img/snowman 0015.jpg" width="350" class="popup-image">}}



---
## Kwik Editor

### ツリー - レンダリング形式

この木の画像は、他の木のレイヤーでも再利用されます。

* tree1、tree2、tree3、tree4の各レイヤーをまとめて選択します。

{{<img src="./img/2025-08-06-18-33-39.png" width="1000" class="popup-image">}}

右クリックして「Edit」を選択すると、プロパティの編集テーブルが開きます。tree1、tree2、tree3、tree4で「tree」レイヤーを共有するために、以下の共有アセットプロパティを設定してください。

  - isSharedAsset: true - name: tree

> tree{1, 2, 3, 4}_properties.lua が作成されましたが、imagePath が tree{1, 2, 3, 4}.png ではなく `tree.png` になっています。

{{<img src="./img/2025-08-06-18-44-15.png" width="600" class="popup-image">}}

### スノーマンのアニメーション

Tremble(Shake)で以下の設定を試してください。レイヤーテーブルビューで `snowman` レイヤーを選択します。


{{<img src="./img/2025-08-07-10-49-48.png" width="600" class="popup-image">}}

アニメーション > 震え

{{<img src="./img/icons/animShakeColor_over.png" width="48" class="popup-image">}}

{{<img src="./img/2025-08-07-11-15-24.png" width="200" class="popup-image">}}

{{<img src="./img/2025-08-07-11-16-50.png" width="340" class="popup-image">}}

* Trembleウィジェット
    * autoplay : false
    * delay : 0
    * 再生時間: 100 (ms)
    * 3回繰り返します


{{<img src="./img/2025-08-07-10-52-27.png" width="300" class="popup-image">}}

  - 回転：15

{{<img src="./img/2025-08-07-11-10-01.png" width="300" class="popup-image">}}

### tremble アニメーションを再生するアクションを作成します

「snowman」という単語のタイミングに合わせて、テキストとオーディオの同期を開始します。

* **Name:**action_sman
* アニメーションを再生

アクション名 "action_sman" は後ほど使用されます。

1. `Action` アイコンを選択
1. `New`を選択

{{<img src="./img/2025-08-07-11-25-04.png" width="400" class="popup-image">}}

入力アクション名に `action_sman` と入力し、`Continue` を押してください

{{<img src="./img/2025-08-07-11-26-50.png" width="1000" class="popup-image">}}

アニメーション > 再生

- snowman_tremble

{{<img src="./img/2025-08-07-11-28-30.png" width="1000" class="popup-image">}}

保存

{{<img src="./img/2025-08-07-11-30-25.png" width="1000" class="popup-image">}}


次に `Save` を押してシミュレーターをリロードすると、Action Table ビューに `action_sman` が表示されます。

{{<img src="./img/2025-08-07-11-31-51.png" width="400" class="popup-image">}}

---
### Snowflake - マルチプライヤー

`snowFlake` レイヤーを選択

{{<img src="./img/2025-08-07-11-36-34.png" width="1000" class="popup-image">}}

レイヤー置換 > 乗算

{{<img src="./img/2025-08-07-11-38-14.png" width="400" class="popup-image">}}

{{<img src="./img/icons/repMultiplierColor_over.png" width="48" class="popup-image">}}

* 自動再生: true
* 物理演算を有効にする : true
* 間隔 0.5 秒
* 部数：40
* 最大回転角：45
* 回転の最小値：0
* 永遠に遊び続けよう
* xEnd : 1920
* xStart: 0
* yEnd : 0
* ySatrt :-480

{{<img src="./img/2025-08-07-11-46-06.png" width="300" class="popup-image">}}

VS Code上でプロパティを直接編集して、マルチプライヤーのアニメーションをより良く調整できます。

{{<img src="./img/2025-08-07-11-48-05.png" width="300" class="popup-image">}}

```lua
properties = {
  target         = "snowFlake",
    alphaMax       = 1,
    alphaMin       = 0.1,
    autoPlay       = true,
    enabledWind    = true,
    enablePhysics  = true,
    enableSeonsor  = true,
    fixedDistance  = false,
    fixedScaleMax   = false,
    fixedScaleMin   = false,
    gravityY        = 0.2,
    interval       = 0.5,
    numOfCopies    = 40,
    playForever    = true,
    rotationMax    = 45,
    rotationMin    = 0,
    physicsShape   = "",
    weightMax      = 4,
    weightMin      = 1,
    windSpeed      = 10,
    xEnd           = 1920,
    xSaleMax       = 1,
    xScaleMin      = 0.7,
    xStart         = 0,
    yEnd           = 0,
    ySaleMax       = 1,
    yScaleMin      = 0.7,
    yStart         = -480,
  },
```

---
### オーディオのReadme

{{<img src="./img/icons/repSyncColor_over.png" width="48" class="popup-image">}}

text2audioの同期はmyTextレイヤーに対して行われます。サンプルには **ohono.mp3** と **ohno.txt** ファイルが含まれています。ohono.txtにはAudacityで作成されたタイムコードが記載されています。詳細は下記のAudacityセクションをご覧ください。

1. ohono.mp3 を「読み上げ用オーディオ」として追加します
1. オーディオとテキストを myText レイヤーに同期させます

ohno.txt の "frozen" の箇所に改行 "/n" が含まれていることにご注意ください。

   ```
   0.185760	0.417959	Oh
   0.417959	0.893968	no
   1.114558	1.381587	said
   1.381587	1.520907	the
   1.520907	1.822766	frozen/n
   1.822766	2.530975	snowman
   2.530975	2.649977	when
   2.649977	2.763175	the
   2.763175	3.041814	snow
   3.041814	3.610703	started
   ```

#### 準備

`ohono.mp3` と `ohono.txt` を App/snowMan/assets/aduios/sync ディレクトリにコピーしてください

```sh
cd YOUR_PROJECT_ROOT
cp ./Photoshop/snowMan/ohono.mp3 ./Solar2D/App/showMan/assets/audios/sync
cp ./Photoshop/snowMan/ohono.txt ./Solar2D/App/showMan/assets/audios/sync
```

{{<img src="./img/2025-08-07-13-12-59.png" width="1000" class="popup-image">}}

assetTable ビューでは、SyncAudio 内の ohno.txt と ohno.mp3 が表示されます。

{{<img src="./img/2025-08-07-13-56-22.png" width="400" class="popup-image">}}

#### Kwikエディタ

オーディオとテキストを同期させるために、ohno.mp3 と ohno.txt を追加しましょう。

オーディオ用
- ファイル名 : ohono.mp3
- チャンネル : 2
- ボリューム：10

テキスト用
- ファイル名 : ohno.txt
- fontSize : 24

レイヤーのテーブルビューで `mytext` を選択し、Replacement > Sync アイコンをクリックします

{{<img src="./img/2025-08-07-14-03-26.png" width="800" class="popup-image">}}

オーディオとテキストのプロパティを設定できるようになりました。`_filanme`のラベルをクリックすると、アセット同期およびテキストのテーブルが表示され、.mp3または.txtのいずれかを選択できます。

ohno.txt が選択されると、自動的に解析が行われ、word-timecode テーブルにデータが入力されます。

{{<img src="./img/2025-08-07-14-32-10.png" width="800" class="popup-image">}}

- 単語タイムコード表

ワードタイムコードのテーブルをスクロールするか、Addボタンを押して新しい行を追加できます。編集が必要な場合は、行をクリックしてください。

{{<img src="./img/2025-08-07-14-36-45.png" width="600" class="popup-image">}}


{{<img src="./img/2025-08-07-14-38-42.png" width="800" class="popup-image">}}


`snowman`という単語を設定して、アクションを開始しましょう `action_sman`

{{<img src="./img/2025-08-07-15-00-54.png" width="800" class="popup-image">}}


#### Audacity

タイムコードファイルを作成するには、AudacityのLabel機能を使用してください。Audacityはこちらからダウンロードできます。 https://sourceforge.net/projects/audacity/

* オーディオファイルを開く
* マウスでタイムラインをドラッグして、波形範囲を選択します。
* トラック > 選択範囲にラベルを追加 (Macでは Command + B、Windowsでは Ctrl + B)
* ファイル > 書き出し
* ファイル > ラベルを書き出し

    {{<img src="./img/snowman 0014.jpg" width="450" class="popup-image">}}

---
デバッグ作業中
- [ ] フォント

    mytext layer is a text layer in Photoshop, font name and other text props are available in mytext.lua but most of the fonts in Photoshop are not available in iPhone or Android app.

    See [Font](font) section for more information

    ```lua
    -- text properties
    contents =  "Oh, no! said the frozen/nsnowman when the snow started",
    font =  "Geneva",
    fontSize =  40,
    alignment =  "left",
    color    =  { 0, 0, 0, 1 },
    orientation = "horizontal",
    ```

    https://docs.coronalabs.com/api/library/display/newText.html

    You may obtain an array of available font names via native.getFontNames() available on devices

    https://docs.coronalabs.com/guide/system/customFont/index.html


- [ ] WordTouch
- [ ] カラーピッカー: - [ ] backgroundRectColor - [ ] speakerIconColor - [ ] fontColor - [ ] fontColorHi
- [ ] readDir: rightToLeft

---

### パンくずリストによるパスアニメーション

Path1は左から右へと作成されます。帽子はこのパスに沿って飛んでいきます。

{{<img src="./img/2025-08-08-13-18-01.png" width="1000" class="popup-image">}}

パスアニメーション

* レイヤー：帽子
* パス: Path1_open
* オートターン
* 再生時間 3秒
* 1回ループ
* 開始時：ページが読み込まれたとき
* パンくずリスト
    * Enable
    * 送信元: Center
    * 形状：円形
    * 幅/半径: 3 px、高さ: 10px
* カラー **rand**（ランダムな色を意味します）
* 間隔: 50
* 1秒後に破棄されます

{{<img src="./img/2025-08-08-13-31-11.png" width="300" class="popup-image">}}

#### パンくずリスト

{{<img src="./img/2025-08-08-15-53-26.png" width="600" class="popup-image">}}

- パンくずリストのプロパティ

非表示の状態ですので、テキストラベルをタップすると表示され、もう一度タップすると非表示になります。

{{<img src="./img/2025-08-08-15-56-09.png" width="300" class="popup-image">}}

- パスのプロパティにおける **_filenme** ラベル

`_filename`ラベルをクリックすると、パスのjsonファイルを選択するダイアログが開きます。Photoshopでパスを作成すると、Kwik Exporterはそれをjsonファイルとして書き出します。

パスアニメーションには Path1_open.json を選択してください

{{<img src="./img/2025-08-08-15-59-09.png" width="500" class="popup-image">}}

{{<img src="./img/2025-08-08-16-02-45.png" width="600" class="popup-image">}}

---
## 2ページ目

### グループのアニメーション

帽子と雪だるまをグループにまとめることができます。上部のバーにある `Group` をクリックしてください。

{{<img src="./img/2025-08-08-19-44-57.png" width="800" class="popup-image">}}

次に、グループ追加アイコンをクリックします。

{{<img src="./img/2025-08-08-19-46-40.png" width="400" class="popup-image">}}

グループ編集パネルが表示されます

{{<img src="./img/2025-08-08-19-48-51.png" width="1000" class="popup-image">}}

帽子と雪だるまのレイヤーを両方選択し、追加矢印をクリックしてください。

{{<img src="./img/2025-08-08-19-55-17.png" width="1600" class="popup-image">}}


グループにリニアアニメーションを設定すると、帽子とスノーマンが一緒に動きます。

* _name: gp_hat_snowmn

Kwik editorの下部にある`Save`ボタンを押して保存すると、シミュレーターが自動的にリロードされます。

コンポーネントビューに移動し、グループテーブルビュー内の '`Group' shows the `gp_hat_snowman' をクリックしてください

{{<img src="./img/2025-08-08-19-53-52.png" width="400" class="popup-image">}}

---
#### グループにリニアアニメーションを適用

* X:605, Y:273
* 再生時間 3秒
* 1回ループ
* 開始時：ページが読み込まれたとき

{{<img src="./img/snowman 0029.jpg" width="250" class="popup-image">}}

#### グループのメンバーにリニアアニメーションを適用

さらに `hat` に対して、スケール、透明度、または回転を追加することもできます。

* 基準点: BottomCenter
* B > rotation: -30

帽子が少し傾いています。

{{<img src="./img/2025-08-09-10-01-52.png" width="1000" class="popup-image">}}

> [!CAUTION] 帽子は帽子とスノーマンのグループに属しており、そのグループには線形アニメーションが設定されています。帽子のアニメーションによって帽子のx, y座標を動かすと不具合が生じるため、AとBからのxおよびyの値は空（nil）になっています。

----

### 背景の共有 - レイヤープロパティ

page1とpage2の背景レイヤーは同一であり、PNGの透過処理も不要です。そのため、JPGとしてレンダリングし、page1とpage2の間でLayer_1の背景を共有しましょう。

- Page2で共有アセットとして保存

    - isSharedAsset: true
    - 名前: page1/Layer_1

{{<img src="./img/2025-10-09-12-45-45.png" width="1000" class="popup-image">}}

### 背景をJPEGとして保存

以下のスクリプトを使用して、背景のPNGをJPEGに変換できます。

- [convert_background_to_jpeg.lua](https://github.com/Kwik-Dev/kwik5-sample-books/blob/develop/convert_background_to_jpeg.lua)

変換をスキップするには、{Book}:* または {BOOK}:{Page} を指定できます。

  ```lua
  local BASE_DIR = "Solar2D/App"

  local SKIP_CONVERSION = {
      "animation:*",
      "book:infinity",

  ```

このスクリプトはJPEG画像を生成し、type = "jpg" として.luaファイルを更新します。

例えば、App/{BOOK}/components/{Page}/layers/bacground.lua

  ```lua
  local layerProps = {
    blendMode = "normal",
    height    =  1360 - -80,
    width     = 2348 - -428 ,
    kind      = pixel,
    name      = "background",
    type      = "jpg",
    x         = 2348 + (-428 -2348)/2,
    y         = -80 + (1360 - -80)/2,
    alpha     = 100/100,
  }
  ```


- PNGからJPEGに変換した際にファイルサイズが増加する場合の主な理由：

PNGはすでに高度に圧縮されています - この画像に対してPNGは効率的な圧縮を使用しています

画像の特性 - 以下のような画像に適しています： ・シンプルなグラフィックやフラットな色使い（PNGが得意とする分野です） ・シャープなエッジやテキスト（PNGのロスレス圧縮が適しています） ・限定的なカラーパレット

JPEG品質の設定 - ImageMagickのデフォルトのJPEG品質は、おそらく高すぎます（通常92%）。透明度はありませんが、このコンテンツについてはPNGの圧縮率の方が優れています。

---

### クリーンアップ

共有アセット用のPNGファイルをクリーンアップするには、以下のスクリプトを使用できます。

- [cleanup_shared_assets.lua](https://github.com/Kwik-Dev/kwik5-sample-books/blob/develop/cleanup_shared_assets.lua)

スクリプトはすべてのページを順に処理し、以下の操作を行います：
1. `index.lua`を解析して、"properties"クラスを持つレイヤーを検索します
2. `isSharedAsset = true`に対応する`{Layer}_properties.lua`ファイルをチェックします
3. `App/{Book}/assets/images/{Page}`フォルダ内の共有アセットから、PNGファイル（@2x、@4xバリアントを含む）を削除します

背景レイヤーなどの共有アセットを設定した後は、共有アセットを参照しているページでPNGファイルが不要になるため、この機能が非常に便利です。

クリーンアップを実行するには：

```sh
cd YOUR_PROJECT_ROOT
lua cleanup_shared_assets.lua
```

スクリプトは削除されたPNGファイルをリストアップし、最後にサマリーを表示します。

---
