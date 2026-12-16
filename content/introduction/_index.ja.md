---
title: "インストールとセットアップ"
chapter: true
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: fb41b1b23a225ad5
translated_at: "2026-12-16"
---

Kwikの利用にはAdobe PhotoshopとSolar2Dが必要です。また、推奨されるコードエディタはMicrosoft Visual Studio Codeです。

- [システム要件](introduction/system_requirements/)

**注意：** Android Studioは任意ですが、iOS/Mac向けにアプリをビルドするには**Xcodeが必須**です。

[kwik5-project-template](https://github.com/Kwik-Dev/kwik5-project-template/releases)

- ステップ 1: Kwik Exporter をインストールする
- ステップ 2: プロジェクトフォルダーを使用して Kwik Exporter を設定します - (オプション) ステップ 2-1: `kwik` CLI を使用して Kwik モジュールをインストールします
- ステップ 3: Kwik Exporter によって書き出されたコードを使用して、Solar2D シミュレーターを実行します

## ステップ 1 – Photoshop UXP Plugin (.ccx) をインストールする

Photoshop用Kwik Exporterプラグインは、このリポジトリのreleasesページからダウンロードできます：

  - https://github.com/Kwik-Dev/kwik5-project-template/releases/latest/download/com.kwiksher.kwik5.exporter_PS.ccx

    - `.ccx` ファイルをダウンロードし、ダブルクリックしてインストールしてください。
    - Creative Cloudアプリが起動し、インストールを促すメッセージが表示されます。「インストール」ボタンをクリックしてください。

      <img src="{{< ref-img "./img/2025-03-23-15-47-42.png" >}}" width="800" class="popup-image">

      Click "Yes" if prompted.

      <img src="{{< ref-img "./img/2025-03-23-15-48-24.png" >}}" width="800" class="popup-image">

      Open Photoshop.

      <img src="{{< ref-img "./img/2025-03-23-15-49-01.png" >}}" width="600" class="popup-image">


## ステップ 2 – Photoshop で Kwik Exporter を使用する

Photoshopの`Plugins > Kwik Exporter`からエクスポート機能を開きます。エクスポートの実行には以下の情報が必要です：

  1. 1. プロジェクトのルートディレクトリ（例：`~/Documents/GitHub/kwik5-project-template/`） 2. `.psd`ファイルを格納している`Photoshop/{book}`フォルダ 3. 画像とLuaファイルが書き出される`Solar2D/App/{book}`フォルダ

  <img src="{{< ref-img "./img/2025-03-23-15-59-19.png" >}}" width="600" class="popup-image">

1. 設定タブに移動します

    In "New Project," set your project name and book name.

    <img src="{{< ref-img "./img/2025-07-14-12-46-19.png" >}}" width="600" class="popup-image">

    - 「Create」から「New Kwik Project」をクリックします

      <img src="{{< ref-img "./img/2025-07-14-12-44-43.png" >}}" width="600" class="popup-image">

      Use the "Browse" button to select your destination folder, then click "Export" to create the new project.

   - Finder (Mac) または File Explorer (Windows) でプロジェクトフォルダを開きます

      <img src="{{< ref-img "./img/2025-07-17-11-19-50.png" >}}" width="600" class="popup-image">

      The first time, click "Show Folder" to reveal the folder.

      <img src="{{< ref-img "./img/2025-07-17-11-28-47.png" >}}" width="400" class="popup-image">

      <img src="{{< ref-img "./img/2025-07-14-12-52-36.png" >}}" width="1200" class="popup-image">

      ### (Optional) Install the Kwik modules with the `kwik` CLI

        A fresh project cannot run until `Solar2D/lua_modules/kwiksher/kwik` exists.
        That used to be the job of `update_kwik.sh` (Mac) and `update_kwik.bat`
        (Windows); **those scripts have been retired.** The `kwik` command-line tool
        installs the modules natively:

        ```bash
        kwik install <project>       # asks before it writes; the default answer is no
        kwik update <project>        # or refresh an existing project
        ```

        `kwik install` resolves the release, verifies the plugin asset's sha256, swaps
        `lua_modules/kwiksher`, and installs the four Simulator **skins** into the
        machine-global skins directory. There is no script path — `--installer` was
        removed, and passing it is a usage error.

        See [Kwik CLI]({{% relref "/get_started/kwik_CLI" %}}),
        [Installing kwik]({{% relref "/kwik_CLI/install" %}}) and
        [Utilities]({{% relref "/kwik_CLI/utilities" %}}).

        <img src="{{< ref-img "./img/2025-07-18-10-27-19.png" >}}" width="600" class="popup-image">

        [Solar2D URL scheme](https://github.com/Kwik-Dev/kwik5-project-template/blob/main/README.md)

        You can enter a URL like this in your browser on Windows:

      ```
      solar2d://open?url=file://<PATH_TO_HOME>/Documents/GitHub/kwik5-project-template/Solar2D/main.lua&skin=KwikEditorLandscape
      ```

> Solar2DのURLスキームを使用して、ブラウザから直接シミュレーターを起動できるウェブページを作成することも可能です。

### メニュー

1. メニュータブから Photoshop Files を選択します

    - 「Open」ボタンをクリックして、`.psd` ファイルが含まれているフォルダを選択してください。

      <img src="{{< ref-img "./img/2026-10-27-16-36-10.png" >}}" width="600" class="popup-image">

    - PSD ファイル名をクリックして開きます。

      <img src="{{< ref-img "./img/2026-10-27-16-36-50.png" >}}" width="600" class="popup-image">


詳細は [Kwik Exporter > Menu](kwik_exporter#Menu) をご覧ください。また、Kwik Exporterのページには [Publish Section](kwik_exporter#Publishing) も用意されています。

---

## ステップ 3 – Solar2D Simulator > main.lua

PhotoshopでKwik Exporterを使用してSolar2Dプロジェクトの画像と関連するLuaファイルを書き出した後は、Solar2Dシミュレーターでそのプロジェクトを開くことができます。

Kwik ExporterにはSolar2D simulatorを起動するボタンがあります。ボタンを使用するか、手動でSolar2D simulatorアプリを開いてから `main.lua` ファイルを選択してください。


<img src="{{< ref-img "./img/2024-11-22-19-36-23.png" >}}" width="400" class="popup-image">


### Main.lua

> VS Codeを使用して、以下の設定を編集してください

開発時は、`main.lua`をデベロップメントモードに、`config.lua`をadaptiveに設定してください。プロダクション（デバイスビルド）の場合は、プロダクションモードに切り替え、`config.lua`をletterboxに設定します。プロダクション環境ではKwikエディタは不要なため、デベロップメントモードは使用しないでください。

### config.lua

最終的なデバイスビルド用に、スケールを`"letterbox"`に変更してください。

scale = "adaptive" から "letterbox" へ

```lua
application = {
  content =
  {
    fps = 60,
    width = 320,
    height = 480,
    -- scale = "adaptive",
    scale = "letterbox",
    xAlign = "center",
    yAlign = "center",
```

### main.lua

`env.mode = "development"`を`"production"`に変更します。

> プロダクションモードでは Kwik エディタがロードされません。

`env.props` を編集して、ブック名とページ名をプロジェクトに合わせて更新してください。

> Kwik editor でエラーが発生した場合は、`env.restore = true` を設定して .bak ファイルを使用して復旧を試みてください。復旧後は、設定を false に戻してください。

開発時のデフォルト設定では `turnOffNativeVideo` は `true` に設定されています（動画は再生されません）。動画の再生を有効にするには、これを `false` に設定してください。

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
    turnOffNativeVideo = false
  }
end
--
--
system.setTapDelay(0.2)
--
--
if env.setPlugin(env.mode)  then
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

### Kwikモジュールをアップデートする

`kwik` CLIを使用してください。最新のリリースを取得し、プラグインアセットのsha256を検証した上で、Solar2D内の `lua_modules` フォルダを上書きします。

```bash
kwik update <project>        # add --dry-run to preview, --exporter to also refresh the .ccx
```

`kwik install`については[Utilities]({{% relref "/kwik_CLI/utilities" %}})を、`kwik update`については[Running a project]({{% relref "/kwik_CLI/run" %}})をご参照ください。

<img src="{{< ref-img "./img/2026-04-10-11-41-37.png" >}}" width="600" class="popup-image">

Kwik Editorでどのようなツールが利用できるかの詳細は、[Kwik Editor](kwik_editor) セクションをご覧ください。


### 編集時のデフォルトのブックとページを変更する方法

開発時には `gotoLastBook` が true になります。これには、env.book や env.page を変更した際に、最後に編集したページに固定されてしまうという欠点があります。

Solar2D simulatorで File > Clear Project Sandbox を実行することで解決します。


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

if env.mode == "development" or env.mode == "debug" then
  env.props = {
    name = env.book,
    editor = true,
    gotoPage = env.goPage,
    language = "", -- empty string "" is for a single language project
    position = {x = 0, y = 0},
    gotoLastBook = true,
    unitTest = true,
    httpServer = false,
    showPageName = true,
    turnOffNativeVideo = true
  }
```

<img src="{{< ref-img "./img/2025-08-24-11-18-00.png" >}}" width="600" class="popup-image">