---
title: "コンポーネントとアセット"
chapter: true
weight: 1
aliases:
  - "/get_started/component_with_asset/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 3837308a898f7743
translated_at: "2026-12-16"
---

まず、App/book/assets 内の各フォルダにメディアファイルを配置する必要があります。Mac の場合は Finder、Windows の場合は File Explorer を使用して、作成済みのファイルを各フォルダにコピー＆ペーストしてください。App/book/assets 内のフォルダ名は Kwik editor が使用するために固定されているため、変更しないでください。

- アプリ/ブック/アセット

> Kwik editorは、App/book/assetsフォルダ内のメディアファイルをリスト表示します

{{<img src="./img/2024-11-22-18-33-01.png" width="400" class="popup-image">}}


videosフォルダ内に「myvideo」などのサブフォルダを作成することも可能です。

    {{<img src="./img/2024-11-22-19-18-21.png" width="400" class="popup-image">}}

    {{<img src="./img/2024-11-22-19-19-29.png" width="300" class="popup-image">}}

- Kwik editor > アセットビュー

kwik editor > Asset Icon をクリックすると、一覧から選択できます。

{{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}}

次に、以下の形式のアセットが表示されます。

    - オーディオ
    - パーティクル
    - Sprites
    - Synctext
    - ビデオ

{{<img src="./img/2024-11-22-18-30-55.png" width="400" class="popup-image">}}

リストに表示された後、それらはすべて同じように動作するわけではありません。

| タイプ | 仕組みについて |
|---|---|
| **オーディオ** | **アクション** — サウンドはレイヤー上に描画されるものではないため、アクションコマンド（`audio.play`, `audio.fade`, …）が実行されるか、あるいはそのサウンド自身の`autoPlay`がオンにならない限り、再生されることはありません。 |
| **パーティクル** | **レイヤーの置換** — エミッターがレイヤーを制御します |
| **スプライト** | **レイヤーの置換** — シートがレイヤーの内容を上書きします |
| **Synctext** | **レイヤーによる置換** — ナレーションの再生に合わせて、その言葉がレイヤー上に描画されます |
| **ビデオ** | **レイヤー置換** — レイヤーの位置にクリップが描画されます |

> [!NOTE] この2つの単語はKwik独自の**Action**を指します。Actionとは、1つのページに属するコマンドの名称付きリストであり、`App/<Book>/models/<page>/commands/<action>.json`に保存されます。ボタンのタップ、ページのロード、タイマーによって実行されるもので、エディタのアクションパネルで編集可能です。実行可能なコマンドの詳細は[Actions](../kwik_editor/actions/_index.md)に記載されています。
>
> **レイヤーの置換** — レイヤーの画像をメディアに置き換えるレイヤー用のクラスです。レイヤーの位置、サイズ、およびクラスは維持されますが、代わりにシート、エミッター、またはビデオがそこに描画され、レイヤー自体の画像は `alpha = 0` に設定されます。このクラスを指定しない場合、ファイルは単なる `assets/` として扱われます。そのため、アセットテーブルにシートが存在していても、何も実行されない状態になります。

各アセットタイプについては、[Assets](../kwik_editor/assets/_index.md) 内の [audio](../kwik_editor/assets/audio.md)、[sprites](../kwik_editor/assets/spritesheet.md)、[particles](../kwik_editor/assets/particles.md)、[sync text](../kwik_editor/assets/sync.md)、[video](../kwik_editor/assets/video.md) にそれぞれのリファレンスがあります。このページでは、ページ作成においてほぼ必ず必要となる2つの要素、すなわちオーディオ・ベッドと、レイヤー上のスプライトシートの作成手順について解説します。

## オーディオ

{{<img src="./img/2024-11-22-19-21-29.png" width="400" class="popup-image">}}

  1. App/book/assets/audios/long/GentleRain.mp3

  2. App/book/components/page3/index.lua

      ```lua
      local sceneName = ...
      --
      local scene = require('controller.scene').new(sceneName, {
          name = "page3",
          components = {
            layers = { },
            audios = {
              long  = {"GentleRain", "Tranquility" },
              short ={} ,
            },
            groups = {},
            timers = {},
            variables = {},
            page = { }
          },
          commands = { "onComplete", "play" },
          onInit = function(scene) print("onInit") end
      })
      --
      return scene
      ```

  3. App/book/components/page3/audios/long/GentelRain.lua

      ```lua
      local name = ...

      local props = {
        name     = "GentleRain",
        type     = "stream",
        autoPlay = false,
        channel  = 1,
        folder   = nil,
        filename = "GentleRain.mp3",
      }

      local M = {
        -- name        = {{aname}},
        -- type        = {{atype}},
        -- language    = nil  -- or {"en", "jp"},
        -- filename    = "{{fileName}}",
        -- folder      = nil
        -- allowRepeat = false,
        -- autoPlay    = {{aplay}},
        -- deplay      = {{adelay}},
        -- volume      = {{avol}},
        -- channel     = {{achannel}}
        -- loops       = {{aloop}},
        -- fadein      = {{tofade}},
        -- retain      = {{akeep}}
      }
      -- you can play it with UI.audios[self.name]:play()

      return require("components.kwik.page_audio").set(props)
      ```

プロパティの詳細は [Assets → Audio](../kwik_editor/assets/audio.md) に記載されています。再生に使用するコマンドは [audio action commands](../kwik_editor/actions/Audio/_index.md) です。

## スプライトシート

アセットテーブル内のシートは、単なるファイルに過ぎません。それを再生可能にするのは**レイヤーの置換**です。つまり、レイヤーに `sprite` クラスを適用することで、そのレイヤーの画像をシートへと入れ替えます。この2つの要素は、クラスのプロパティである `filename`（`.png`）と `sheetInfo`（`.lua`）によって結びつけられます。したがって、以下の手順は単にファイルを選択するだけでなく、その結びつきを設定するためのものです。

- **アセットテーブル**はライブラリとして機能します。`assets/sprites/`内のファイルごとに1行のデータが作成されます。どのレイヤーからも参照されていないシートであっても、テーブル上には表示され、機能しない状態で残ります。
- 実行されるのは**replacement class**です。レイヤーが選択されている状態で行をタップすると、そのレイヤー上に作成されます。`assetTableListener.lua` がアセットと `isNew = true` を含む `editor.selector.selectTool` をディスパッチし、その瞬間にファイルがコンポーネントになります。
- 実行時に `layer_spritesheet.lua` は レイヤーのポジションに `display.newSprite(sheet, sequenceData)` を構築し、そのレイヤー自身の画像を `alpha = 0` に設定します。レイヤーの配置とサイズは維持されますが、見た目はスプライトシートが制御するようになります。このプロセスが、ここでの「replacement（置換）」の意味です。

`sprites`は、エディタがグループ化する**リプレイスメント**の一つです。テキスト、ダイナミックテキスト、入力テキスト、マップ、マスク、パーティクル、シンク、ビデオ、ウェブ、カウンター、マルチプライヤー、およびベクター（`../kwik_editor/components/replacement/`）と同様に、これらはすべて共通の仕組みに従っています。まずアセットがメディアを提供し、次にリプレイスメントがその名称を定義して、レイヤーが何になるかを決定します。これは上記のオーディオについても同様で、オーディオクラスがリプレイスメントとなり、`filename`がサウンドの名前を指定します。

クラスそのものについて — 2種類のスプライトの開始方法（`_target` / `_filename`）やその他の機能については、[Replacement → Spritesheet](../kwik_editor/components/replacement/spritesheet.md) に記載されています。

1. アセットアイコン > スプライト

プロパティはデフォルト設定になっています。スプライトシート画像に合わせて適切な値を設定してください。

     {{<img src="./img/2024-11-25-19-08-54.png" width="1080" class="popup-image">}}

2. **sheetInfo** プロパティをクリックした後、assetTable 内にあるシート画像のファイル名（.png）を**もう一度**クリックしてください。

    Kwik will look for .lua with the same name, and read the frames properties

     {{<img src="./img/2024-11-25-19-20-58.png" width="300" class="popup-image">}}

    A spritesheet consists of a pair of an imagesheet png and sheetInfo lua in assets/sprites folder, properties like sequence data are defined in the sheetInfo lua.

    - [画像シート](https://docs.coronalabs.com/guide/media/imageSheets/index.html)

     - [Texture Packer - CodeAndWeb](https://www.codeandweb.com/texturepacker/tutorials/how-to-create-sprite-sheets-and-animations-with-solar2d)

3.  **default** スプライトを選択し、正しいフレーム数を設定する必要があります。例えば、uma.png の場合は 8 フレームです。

    {{<img src="./img/2024-11-25-19-29-18.png" width="600" class="popup-image">}}

フレームテーブルと、そのクラスが保持する `sequenceData` の一対のファイルについては、[Assets → Sprites](../kwik_editor/assets/spritesheet.md) で説明しています。

  #### Luaコード

  -  App/book/assets/sprites/imagesheet.png

      spritesheet.lua in the same folder has the sheetInfo properties.

  -  App/book/components/index.lua

      ```lua
      local scene = require('controller.scene').new(sceneName, {
          name = "page1",
          components = {
            layers = {
                  {  bg={} },
                  {  layerA={class={"sprite"}} },
            },
            audios = {},
            groups = {},
            timers = {},
            variables = {},
            page = {}
          },
          commands = {},
          onInit = function(scene) print("onInit") end
      })
      ```

  - App/book/components/layers/layerA.lua

      ```lua
        -- layer properties
        local Props = {
          blendMode = "normal",
          height    = 100,
          width     = 100,
          kind      = pixel,
          name      = "layerA",
          x         = display.contentCenterX,
          y         = display.contentCenterY,
          alpha     = 100/100,
        }
      ```

  - App/book/components/layers/layerA_sprite.lua

> sheetInfo "spritesheet" は、同じフォルダ内にある spritesheet.lua を読み込みます。

        ```lua
          local M = {
          name = "spritesheet",
          class = "spritesheet",
          type  = "uniform-sized", -- TexturePacker, Animate
          properties = {
            sheetType  = "uniform-sized", -- TexturePacker, Animate
            filename = "imagesheet.png",
            sheetInfo = NIL,
            sheetContentWidth  = 376, -- same size or loaded from sheetInfo
            sheetContentHeight = 188, -- same size or loaded from sheetInfo
            numFrames          = 2,   -- same size or loaded from sheetInfo
            width              = 188, -- same size, disable for TP, Aniamte
            height             = 188, -- same size, disable for TP, Animate
           },
          sequenceData = {
            {
                name = "default",
                count = 2,
                loopCount = 0,
                loopDirection = "forward", -- reverse after last frame
                pause = false,
                start = 1,
                time = 1000,
            },
            {
              name = "test",
              frames = {1,2},
              loopCount = 0,
              loopDirection = "forward", -- reverse after last frame
              pause = false,
              time = 1000,
            }
          },
        }
        ```
