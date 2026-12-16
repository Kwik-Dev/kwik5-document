---
title: "Kwik Editor"
chapter: true
weight: 5
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 4d8dea2b04641abf
translated_at: "2026-12-16"
---

Kwik Exporterを使用して.psdファイルを書き出しました。出力フォルダーのApp/book内に、画像とSolar2D用のコードが格納されています。

PhotoshopでKwik Exporterを使用していない場合は、通常 Solar2D/main.lua を指定することで、手動で Solar2D シミュレーターを起動できます。

### Solar2D ウェルカムウィンドウ > プロジェクトを開く

{{<img src="./img/2024-11-17-12-42-08.png" width="600" class="popup-image">}}


**main.lua**を選択し、コンテキストメニューからCorona Simulatorをクリックします

{{<img src="./img/2025-08-10-12-35-07.png" width="600" class="popup-image">}}

{{<img src="./img/2025-08-10-12-36-22.png" width="1000" class="popup-image">}}

> VS Codeの拡張機能「Run Terminal」を使用して、以下のようにシミュレーターを起動しています。

  - mac

    ```json
    {"command":"\"/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator\" ./ -no-console YES",
    "name":"Solar2D"},
    ```

  - win

    ```
      {
      "command": "'C:\\Program Files (x86)\\Corona Labs\\Corona\\Corona Simulator.exe' -no-console  main.lua",
      "auto": true,
      },
    ```

 - #### kwik run

     `startSolar2D.command` / `startSolar2D.bat` are gone; `kwik run` launches the same Simulator. `--singleton` stops any Simulator already running before starting this one; without it, a second Simulator simply opens alongside the first.

      ```
      kwik run --editor --scale 1x --singleton
      ```

### シミュレータースキン

Kwik Editorのスキンが利用可能です。Solar2Dフォルダ内のインストーラーモジュールによって自動的にインストールされました。

**Simulator > Window > View As** から選択してください

Macでのインストール済みスキンは、以下のフォルダに保存されています。

{{<img src="./img/2025-08-10-12-37-57.png" width="1000" class="popup-image">}}


- env.props.scale

開発やデバッグの際は、skin 2x を使用できます。

  ```
  kwik run --editor --scale 2x --singleton
  ```


----

### main.lua

Solar2D シミュレーターの Kwik Editor には、main.lua を Microsoft Visual Code (vscode) で開く機能があります。アイコンの横にある `main.lua` ラベルをクリックしてください。

{{<img src="./img/2025-08-10-12-40-08.png" width="600" class="popup-image">}}

main.lua で env.goPage 変数を設定することで、現在のページを指定できます。env.mode を "development" に設定すると Kwik Editor が表示され、"production" に設定すると表示されなくなります。

> [!IMPORTANT] 本番環境では、config.lua の scale を `letterbox` に、env.props の scale を 1 に変更するのを忘れないでください。詳細は [Get started > sconfig lua](introduction/#configlua) を参照してください。


```lua

local env = require("env")
env.book   = "book"
env.goPage = "landscape"
env.lang   = ""
--
env.restore = false
--
env.mode = "development"
-- env.mode = "production"
-- env.mode = "debug" -- need kwik5-plugin src from kwiksher's repo

--
if env.mode == "development" or env.mode == "debug" then
  env.props = {
    name = env.book,
    editor = true,
    gotoPage = env.goPage,
    language = env.lang, -- empty string "" is for a single language project
    position = {x = 0, y = 0},
    gotoLastBook = false,
    unitTest = false,
    httpServer = false,
    showPageName = true,
    scale      = 1,
    turnOffNativeVideo = true
  }
elseif env.mode == "production" then
  env.props = {
    name = env.book,
    editor = false,
    gotoPage = env.goPage,
    language = env.lang, -- empty string "" is for a single language project
    position = {x = 0, y = 0},
    gotoLastBook = false,
    unitTest = false,
    httpServer = false,
    showPageName = false,
    scale      = 1,
    turnOffNativeVideo = false
  }
end
--
--
system.setTapDelay(0.2)
--
--
if env.setPlugin(env.mode)  then
  if env.mode == "development" or env.mode == "debug" then
    local forceReloadModules = {
      "kwiksher.kwik.controller.ApplicationUI",
      "kwiksher.kwik.controller.scene",
      "kwiksher.kwik.controller.Application",
      "kwiksher.kwik.components.kwik.layer_image"
    }
    for i = 1, #forceReloadModules do
      package.loaded[forceReloadModules[i]] = nil
    end
  end

  local kwik = require("kwiksher.kwik")
  --
  --display.setDefault( "background", 0.2, 0.2, 0.2, 0.1 )
  kwik.useGradientBackground()
  --

  if env.restore and  kwik.restore() then
    native.showAlert("kwik", "restored comment it out kwik.restore()")
    return
  end

  kwik.setCustomModule(
    "custom",
    {
      commands = {"myEvent"},
      components = {
        -- "align",
        "myComponent",
        "thumbnailNavigation",
        "index"
        -- "keyboardNavigation",
      }
    }
  )
  --
  kwik.bootstrap(env.props)
  --
end

```

`kwik run --mode`は、`toogle_mode.command` (mac) および `toogle_mode.bat` (win) と同様に、ペアの両方を設定します。つまり、`Solar2D/main.lua` 内の `env.mode` **と** `Solar2D/config.lua` 内のコンテンツ `scale` です。詳細は [Running a project]({{% relref "/kwik_CLI/run#--mode" %}}) を参照してください。

 - env.mode=production を設定し、scale=letterbox にします。

    ```
    kwik run --mode prod
    ```

- env.mode=development と scale=adaptive を設定してください

    ```
    kwik run --mode dev --editor
    ```

    {{<img src="./img/2026-03-22-10-59-33.png" width="600" class="popup-image">}}

----

### ブック＆ページ表示

 <div style="display: flex;justify-content: space-evenly;width:200px">
{{<img src="./img/icons/openProject_over.png" width="48" class="popup-image">}} {{<img src="./img/icons/toolLayer_over.png" width="48" class="popup-image">}} {{<img src="./img/icons/actionsColor.png" width="48" class="popup-image">}} {{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}}

</div>

これらのアイコンをクリックすると、ブック＆ページ表示、レイヤーテーブルを表示するコンポーネント表示、アクションテーブル表示、またはアセットテーブル表示に切り替わります。


#### ブック & ページ

- ブック名とページ名がリストに表示されています

{{<img src="./img/2024-11-26-20-14-00.png" width="400" class="popup-image">}}


> [!TIP] Appフォルダ内のブックを無視する方法
>
> App/bookstore.lua の M.bookignored テーブルにフォルダ名を追加してください
>
> {{<img src="./img/2024-11-19-11-42-14.png" width="600" class="popup-image">}}

### コンポーネントビュー

レイヤー名はレイヤーのテーブルビューに一覧表示されます。その上にあるタブ行で、ページのどのコンポーネントテーブル（`Layer`, `Audio`, `Group`, `Timer`, `Var`, `Joint`）を表示するかを選択できます。

{{<img src="./img/component-view-layer-table.png" width="960" class="popup-image">}}

レイヤー名を選択して、アニメーションやボタンなどの設定を行うことができます。選択されたレイヤーはテーブル内で緑色に表示され、そのレイヤーに既に適用されているクラスは、名前の横にある小さなアイコンで確認できます。

#### リニアアニメーション

1. Candice レイヤーを選択

{{<img src="./img/2024-11-26-20-17-13.png" width="400" class="popup-image">}}

1. 左側の垂直ツールバーにある**rocket**アイコンをクリックしてください

{{<img src="./img/icons/toolAnimColor_over.png" width="64" class="popup-image">}}

{{<img src="./img/2024-11-17-13-00-26.png" width="400" class="popup-image">}}

1. **linear** アイコンをクリックすると、アニメーションのプロパティが表示され、編集が可能になります。

{{<img src="./img/icons/animLinearColor_over.png" width="64" class="popup-image">}} {{<img src="./img/2024-11-17-13-01-50.png" width="1080" class="popup-image">}}

2. キャンセルするか、保存して終了します

#### Button

1. readMe レイヤーから1つ選択してください

{{<img src="./img/2024-11-26-20-20-22.png" width="250" class="popup-image">}}


1. 左側の垂直ツールバーにある**Arrow**アイコンをクリックしてください

{{<img src="./img/icons/toolInterColor_over.png" width="64" class="popup-image">}}

2. **Button**アイコンをクリックすると、ボタンのプロパティが表示され、編集が可能になります。

{{<img src="./img/icons/intButtonColor_over.png" width="64" class="popup-image">}} {{<img src="./img/2024-11-26-20-22-55.png" width="400" class="popup-image">}}

**_target** はレイヤー名で設定されます。

{{<img src="./img/2024-11-26-20-42-53.png" width="400" class="popup-image">}}

**onTap** プロパティをクリックして、アクションをアタッチできます。

{{<img src="./img/2024-11-26-20-44-31.png" width="400" class="popup-image">}}

#### Action

{{<img src="./img/icons/actionsColor.png" width="64" class="popup-image">}}

1. 上部ツールバーの**action**アイコンをクリックし、**New**を選択します。

    {{<img src="./img/2024-11-17-13-21-08.png" width="1000" class="popup-image">}}

1. アクション名を入力して**Continue**を選択すると、アクション編集パネルが表示されます。

{{<img src="./img/2024-11-17-13-26-02.png" width="1080" class="popup-image">}}

### Assets

{{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}}

Solar2D プロジェクトディレクトリ内の assets フォルダは、オーディオ、パーティクル、スプライトシート、ビデオ、www(html) などのメディアファイルを格納するための場所です。kwik editor では、コンポーネントのプロパティパネルでこのフォルダへのリンクを設定します。

例えば、BGMを再生する場合、まず .mp3 ファイルを assets/audios/long フォルダに手動で入れ、その後 kwik editor > audio を使用して新しいオーディオオブジェクトを作成します。ビデオの差し替えについては、.mp4 ファイルを assets/videos フォルダに入れ、ビデオ差し替えに使用する .mp4 ファイルを選択してください。

> audios/short は短いイベント音用のオーディオです。ファイルサイズが非常に小さいため、ファイル全体をメモリにロードして使用できます。

{{<img src="./img/2024-11-17-13-34-25.png" width="400" class="popup-image">}}


> [!IMPORTANT] オーディオ、スプライトシート、ビデオ、パーティクルなどのためにKwikエディタを使用する前に、メディアファイルをアセットフォルダへ手動でコピーしてください。詳細については、[Component & Assetの次のセクション]({{% relref "/essentials/component_with_asset" %}})をご参照ください。

#### Audio

asset icon > Audio から、そのページで使用するオーディオを選択できます。

{{<img src="./img/2024-11-27-17-06-05.png" width="1080" class="popup-image">}}

  - **autoPlay** が false の場合は、オーディオのプロパティを保存した後に、オーディオを再生するアクションを実行する必要があります。

**Save**ボタンを押すとThunderが保存され、**component view**のオーディオテーブルに表示されます。


> [!IMPORTANT] Asset Table viewには、そのブックのassetsフォルダ内にあるメディアファイルが一覧表示されます。Component Table viewには、ページへのロード準備が整った、設定済みのオーディオやスプライトシートなどが表示されます。 <div style="display: flex;justify-content: space-evenly;width:200px"> {{<img src="./img/icons/toolLayer_over.png" width="48" class="popup-image">}} {{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}} </div>



{{<img src="./img/2024-11-26-20-58-37.png" width="400" class="popup-image">}}

  - アクション > オーディオ > 再生

     {{<img src="./img/icons/actionsColor.png" width="48" class="popup-image">}}


    - *_target* プロパティをクリックしてください。オーディオテーブルが表示され、その中から選択できます。

      click Thunder and save it.

    {{<img src="./img/2024-11-27-17-54-24.png" width="1080" class="popup-image">}}

    Action command **audio.play Thunder** is saved

    {{<img src="./img/2024-11-26-21-16-39.png" width="600" class="popup-image">}}

    Save the action

    The simulator is reloaded, and you see the new action in action table.

    {{<img src="./img/2024-11-26-21-17-50.png" width="200" class="popup-image">}}

  #### タップ時にアクションを実行する編集ボタン

新しいアクションをボタンのonTapイベントに設定できるようになりました。ボタンの**onTap**プロパティをクリックすると、アクション一覧が表示され、そこから選択できます。

コンポーネントを編集するには、**option**キーを押しながら、レイヤーテーブル内のコンポーネント（クラス）名をマウスでクリックしてください。

{{<img src="./img/2024-11-26-21-31-27.png" width="1080" class="popup-image">}}

  1. タップ

       {{<img src="./img/2024-11-26-21-22-42.png" width="200" class="popup-image">}}

  2. audioActionをクリック

      {{<img src="./img/2024-11-27-17-58-36.png" width="400" class="popup-image">}}

  3.  audioAction が設定されました

{{<img src="./img/2024-11-26-21-23-12.png" width="400" class="popup-image">}}

保存ボタン

---


### TODO [ビルドと配布](https://docs.coronalabs.com/guide/distribution/buildSettings/index.html)

> [ライブビルド](https://docs.coronalabs.com/guide/distribution/liveBuild/index.html)、[HTML5](https://forums.solar2d.com/c/beta-testing/html5/96)

- [ ] エディターを無効にする、またはエディターシミュレーターのみを有効にする

  ```
  if ( system.getInfo( "environment" ) == "simulator" ) then
      print( "You're in the Solar2D Simulator." )
  end
  ```

