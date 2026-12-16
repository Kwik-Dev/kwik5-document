---
title: Solar2D テンプレート
weight: 8
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5c70da7e28f7aead
translated_at: "2026-12-16"
---

> プロジェクトテンプレート

ブックフォルダを公開する際、Kwik UXP pluginを使用する代わりに、GitHubからApp/bookフォルダを確認することも可能です。

// TODO github url

チェックアウトしたブックのフォルダ内にある page1 フォルダには、*.lua ファイルや画像ファイルが含まれていません。ページ名を変更したい場合は、Finder または File Explorer を使用して名前を変更し、index.lua 内のテーブルの値を書き換えてください。

- assets/images/page1
- コマンド/ページ1
- components/page1

- index.lua

    ```lua
    local scenes = {"page1"}
    return scenes
    ```

- components/page1/index.lua > 空のレイヤー

  ```lua
  local sceneName = ...
    --
    local scene = require('controller.scene').new(sceneName, {
        components = {
          layers = {},
          audios = {
              long={ },
              short={ }
          },
          groups = { },
          timers = { },
          variables = { },
          page = { }
        },
        commands = { },
        onInit = function(scene) print("onInit") end
    })
    --
    return scene
    ```

{{<img src="./img/2023-06-16-13-12-30.png" width="600" class="popup-image">}}


