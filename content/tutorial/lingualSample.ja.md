---
title: 多言語サンプル
weight: 30
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 308f0e2d55c55b92
translated_at: "2026-12-16"
---

- [ ] Kwik editorのtextPropsでフォント名を取得できるように修正

## 2ページ目

### Photoshop
{{<img src="./img/icons/setLangColor_over.png" width="48">}}

kwik editorで多言語機能を使用する前に、PhotoshopのKwik Exporterを使用して言語ごとに画像を書き出しておく必要があります。

1. レイヤーグループを作成し、言語コードの名前を付けたレイヤーを作成します。
2. レイヤーグループを選択し、Kwik Exporterを使用します：Layer Groups > Unmerge

例えば、lingualSample/page2.psd には father、flyOver、fly、which の4つのレイヤーグループがあります。そのすべてに「en」、「jp」、「sp」、「pt」のレイヤーが含まれています。


{{<img src="./img/2025-02-27-11-14-48.png" width="1600">}}


{{<img src="./img/2025-02-27-11-18-53.png" width="800">}}

### オーディオとテキストを同期するためのアセットファイル

Kwik Exporterを使用してpage2.psdをパブリッシュすると、Photoshopのテキストレイヤーの内容を以下のLuaファイルから取得できます。これらのテキストをコピーして、テキスト読み上げサービスなどの他のアプリケーションに貼り付けて手動で抽出することも可能です。

- App/lingualSample/components/page2/layers/father/en.lua
- App/lingualSample/components/page2/layers/father/ja.lua
- App/lingualSample/components/page2/layers/father/sp.lua
- App/lingualSample/components/page2/layers/father/pt.lua

  ```lua
  local layerProps = {
    blendMode = "normal",
    height    =  530 - 454,
    width     = 1046 - 495 ,
    kind      = text,
    name      = "father/en",
    type      = "png",
    x         = 1046 + (495 -1046)/2,
    y         = 454 + (530 - 454)/2,
    alpha     = 100/100,
    infinity = {
    },
    -- text properties
    contents =  "My father is nice!",  <============= Here!
    font =  "MyriadPro-Regular",
    fontSize =  80,
    alignment =  "left",
    color    =  { 255, 255, 255, 1 },
    orientation = "horizontal",
  }
  ```

- .mp3 とタイムコードの .txt ファイルを作成し、App/lingalSample/assets/audios/sync フォルダに保存してください。

> サードパーティ製ツールやAIを使用してオーディオ（mp3、wavなど）やタイムコードを作成し、App/{book}/assets/audios フォルダに保存してください。

ウェブ上にはtext2audioサービスなどのツールがあり、Audacityを使用すれば.mp3の作成やタイムコード付きのテキスト作成が可能です。

  - [Audacity](../get_started/tools/audacity.md)

    record a narration of a storyteller, and then put a recorded audio file into Audacity, then manually create time codes.

  - [Fountain スクリプト > eSpeak NG](../reference/ai/audio/espeak-ng.md)

    from a fountain script, lib/timecodes.lua calculates timecodes. eSpeak NG is a compact open source software text-to-speech synthesizer

  - [オンラインサービス](../reference/ai/audio/_index.md)

    - https://elevenlabs.io/text-to-speech

    - https://ttsmaker.com/#google_vignette



    {{<img src="./img/2025-02-27-16-37-49.png" width="400" class="popup-image">}}

----

### Solar2DにおけるKwik Editor
#### 言語

kwik editorで**fathe**r レイヤーを選択し、言語アイコンをクリックします

- langClassDeleget: true

falseに設定すると、レイヤーグループ内の各レイヤーに対して、異なるアニメーションやボタンなどを個別に割り当てることができます。trueに設定すると、レイヤーグループの最初のレイヤーにクラスを指定するだけで、Kwikが残りのレイヤーすべてにそのクラスを適用します。

{{<img src="./img/2025-02-27-11-20-59.png" width="600">}}

保存してください。言語コードに従ったレイヤーのみがシミュレーターに表示されます（デフォルト設定は main.lua で指定されています）。

{{<img src="./img/2025-02-27-11-24-56.png" width="600">}}

witch、fly、およびflyOverの残りの**language**クラスを、Kwikの親レイヤーと同じに設定します。すると、以下のようになります。


{{<img src="./img/2025-02-27-12-23-02.png" width="600">}}

#### main.lua

languageプロパティを"en"に設定します。これはデフォルトの言語です。langClassDelegeteを使用している場合、クラス（アニメーションやボタンなどのコンポーネント）は、デフォルトのレイヤーに設定されたクラスから委譲されます。

```lua
require("controller.index").bootstrap{
  name="lingualSample",
  editing = true,
  goPage = "page2",
  language = "en", -- empty string "" is for a single language project
  position = {x=0, y=0},
  common = common} -- scenes.index

```

例えば、**witch > en** に設定されたアニメーションは、witch > jp、sp、et にも適用されます。


{{<img src="./img/2025-02-27-12-27-45.png" width="1600">}}


YouTubeでの短いデモ動画

[{{<img src="./img/2025-02-27-12-29-29.png" width="600">}}](https://www.youtube.com/watch?v=yVGF3s3GTn0)