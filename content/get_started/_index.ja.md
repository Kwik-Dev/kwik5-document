---
title: "はじめに"
chapter: true
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 8cbf7c5b842dad21
translated_at: "2026-12-16"
---

- [x] Kwik Plugin のアップデート
- [x] TODO: exporter_20241111-2115.zipではなく、Releaseから.ccxをダウンロードするように変更
- [ ] バージョン番号はどこで確認できますか？

## Kwik Tools の概要

- **Photoshop用 Kwik Exporter 拡張機能**
  
  1. Kwik Exporter extension を次から開きます：Plugin > Kwik Exporter 2. プロジェクト設定：{path to a kwik project}/kwik5-project-template 3. Photoshop ファイルを開く：{path to a kwik project}/Photoshop/book

  <img src="{{< ref-img "./img/2026-10-27-16-23-33.png" >}}" width="1600" class="popup-image">

- **Kwik Editor搭載のSolar2Dシミュレーター**

  1. Solar2D オープンプロジェクト: {path to a kwik project}/Solar2D/main.lua 2. スキンを開く Window > View As > Kwik Editor Landscape から

  <img src="{{< ref-img "./img/2026-10-27-16-25-36.png" >}}" width="1600" class="popup-image">

```mermaid
graph TB

subgraph Solar2D

  subgraph App
    src[[source <br> Lua files]]
    subgraph Assets
      media[(media  <br>  .mp3 .wav  <br> .mp4 .mov )]
      images
    end
  end
  subgraph KwikEditor
     anim(animation tool)
     button(button tool)
     audio(audio tool)
     video(video tool)
     etc( phsics, timer, var ..)
  end
end

subgraph Photoshop
  PSD[[PSD files]]
  Kwik((extension <br>Kwik Exporter))
end

PSD -.-> Kwik
Kwik -.-> images
Kwik -.-> src
```

- [kwik5 プロジェクトテンプレート](https://github.com/Kwik-Dev/kwik5-project-template/releases)

Kwik Exporterを使用すると、プロジェクトのテンプレートをスキャフォールディング（雛形作成）できます。詳細は [introduction/#step-2--using-the-kwik-exporter-in-photoshop](introduction/#step-2--using-the-kwik-exporter-in-photoshop) をご覧ください。

| 名前 | 概要 | パス | 備考 |
|:------|:------|:------|:------|
| PSDファイル | フォルダ内のPhotoshopファイル | Photoshop/book/landscape.psd<br>Photoshop/book/portrait.psd | **Kwik Exporter extension panel**からPSDファイルを開きます |
| Solar2Dプロジェクト | Kwik framework 用の Solar2D プロジェクト | Solar2D | **Solar2D Simulator** で Solar2D フォルダ内の main.lua を開きます |

- **kwik5 プロジェクトテンプレートのフォルダ構造:**

  <img src="{{< ref-img "./img/2026-11-29-16-18-14.png" >}}" width="300" class="popup-image">

-----

## ダウンロード可能なアイテム

Photoshop用プラグイン `com.kwiksher.kwik5.exporter_PS.ccx` は、リリース・タブから入手可能です。こちらからダウンロードしてください：

- https://github.com/Kwik-Dev/kwik5-project-template/releases/latest/download/com.kwiksher.kwik5.exporter_PS.ccx

> [!TIP] 開発者の方へ：**`kwik` CLI** を使用して `lua_modules/kwiksher/kwik` などのセットアップを行うことができます — `kwik install <project>`
(または `kwik update <project>`)。従来の `update_kwik.sh` / `update_kwik.bat` スクリプトは
> 廃止されました。詳細は [Utilities]({{% relref "/kwik_CLI/utilities" %}}) をご覧ください。

### Kwik5 プロジェクト形式

一般的な Kwik プロジェクトには、以下のファイルとフォルダが含まれています。

```
Photoshop
  book
    landscape.psd
    portrait.psd
  icon
    desktop
    icon_splash_launch-assets
    icon_splash_launch.psd
Solar2D
  App/book
  main.lua
  build.settings
  config.lua
  ...
.kwik/
  project.json      # the manifest `kwik` reads and writes
```

- **build.settings**

Kwik Exporterがプロジェクトの雛形を作成する際に、ポートレート（縦向き）またはランドスケープ（横向き）が設定されます。詳細は [introduction/#step-2--using-the-kwik-exporter-in-photoshop](introduction/#step-2--using-the-kwik-exporter-in-photoshop) をご覧ください。

- **main.lua**

デバイスビルド用に `env.mode = "development"` を `"production"` に変更してください。

[introduction/#mainlua] をご覧ください

- **config.lua**

デバイスビルド用に `adaptive` を `letterbox` に変更してください。

[introduction/#configlua](introduction/#configlua) をご覧ください

- **Photoshop/ブック**

Photoshop/bookにおける`portrait.psd`と`landscape.psd`については、[Photoshop > PSD Screen Size Orientation]({{% ref "/Photoshop/screen_size_orientation/" %}} "PSD Screen Size Orientation")で説明しています。

- **Photoshopアイコン**

このフォルダには、iOS、Android、macOS、およびWin32向けのアプリアイコン作成用サンプルPSDとファイルが含まれています。詳細は [Essentials > App Icon Launch/Splash image]({{% ref "/essentials/app_icon_launch_splash/" %}} "App Icons") をご覧ください。

- **Solar2Dプロジェクト**

#### ツールのアップデート方法

**Kwik Editor** で **`kwik` CLI** を使用してください。`kwik update <project>` によって最新のリリースが取得され、プラグインアセットの sha256 が検証された後、`lua_modules/kwiksher/kwik` と関連モジュールが上書きされます。従来の `update_kwik.sh` / `update_kwik.bat` スクリプトは廃止されました。詳細は [Utilities]({{% relref "/kwik_CLI/utilities" %}}) を参照してください。


Photoshop用の**Kwik Exporter extension**の最新の .ccx ファイルをダウンロードし、ダブルクリックしてください。お使いのコンピュータで Adobe Creative Cloud アプリが起動します。

`com.kwiksher.kwik5.exporter-ps_PS.ccx`が更新されると、最新のモジュールを使用して新しいKwikプロジェクトを作成できます。新しいバージョンの Kwik Exporter から既存の Solar2D プロジェクトへ画像やスクリプトを公開する場合は、Solar2D プロジェクト側も更新する必要があります。

#### ヒント

PhotoshopやSolar2D/Appフォルダ内にある「book」という名前を、「game」や「myBook」といったより分かりやすい名前に変更してから、そこにPSDファイルを保存することも可能です。

```
├── BookServer
├── Photoshop
│   └── book
│       ├── landscape.psd
│       └── portrait.psd
├── Solar2D
│   ├── App
│   │   └── book   <==== published images/lua files go here
│   ├── LaunchScreen.storyboardc
│   ├── Images.xcassets
│   ├── jp.lproj
│   ├── plugin
│   │   ├── assets
│   │   ├── extlib
│   │   ├── installer
│   │   ├── commands
│   │   ├── controller
│   │   ├── components
│   │   ├── editor
│   │   ├── en.lproj
│   │   ├── template
│   │   ├── test
│   │   └── server
│   ├── build.settings
│   ├── config.lua
│   ├── Icon-osx.icns
│   ├── Icon-win32.ico
│   ├── LaunchScreen.storyboardc
│   ├── main.lua
│   ├── main.lua.debug
│   └── mySplashScreen.png
```

- **bookstore.lua**

`bookstore.lua`において、無視するブックのフォルダー名を指定できます。

> kwik5tmplt リポジトリには、以下のブックフォルダが存在します：

  <img src="{{< ref-img "./img/2025-01-18-16-45-08.png" >}}" width="400" class="popup-image">

  ```lua
  local M = {
    bookignored = {"animation", "asset", "interaction", "keyboard", "lingualSample", "mybook", "page", "physics", "replacement", "shape"}
  }
  ```
