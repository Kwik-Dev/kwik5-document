---
title: "ページビュー"
chapter: true
weight: 1
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f1f73d979c9c73d1
translated_at: "2026-12-16"
---

## ブックテーブル

editingをtrueにしてSolar2D/main.luaをロードすると、bookとpageのテーブルが表示されます。

<img src="{{< ref-img "./img/2025-08-06-12-31-42.png" >}}" width="800" class="popup-image">

ブックは Solar2D > App フォルダ内にリストされています

  <img src="{{< ref-img "./img/2024-12-04-20-36-36.png" >}}" width="400" class="popup-image">


リストから特定のブックを除外したい場合は、**App/bookstore.lua**を編集してください。

```lua
local M = {
  bookignored = {"book1", "mybook", "kwikTheCat"}
}
```

## main.lua とアイコン

### main.lua

テキストラベルをクリックすると、Visual Studio Code(vscode)でmain.luaが開きます。

 <img src="{{< ref-img "./img/2025-08-06-12-49-59.png" >}}" width="300" class="popup-image">
  <img src="{{< ref-img "./img/2025-08-06-12-48-47.png" >}}" width="600" class="popup-image">

### アイコン

<div style="display: flex;justify-content: space-evenly;width:200px">
<img src="{{< ref-img "img/lockPageColor_over.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "img/newPageColor_over.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "img/trash_over.png" >}}" width="48" class="popup-image">
</div>

<img src="{{< ref-img "./img/2025-08-06-12-32-41.png" >}}" width="800" class="popup-image">

### ページのロック

<img src="{{< ref-img "img/lockPageColor_over.png" >}}" width="48" class="popup-image">

ページテーブル上部のロックアイコンをクリックできます。シミュレーターをリロードした際、ロックされたページが編集対象として自動的に開かれます。

- ロックされていません

  <img src="{{< ref-img "./img/2024-12-04-20-03-56.png" >}}" width="1080" class="popup-image">

- ロックされています

  <img src="{{< ref-img "./img/2024-12-04-20-04-14.png" >}}" width="1080" class="popup-image">

## ページを追加
<img src="{{< ref-img "img/newPageColor_over.png" >}}" width="48" class="popup-image">

- ページ名を入力

  <img src="{{< ref-img "./img/2024-12-04-20-13-28.png" >}}" width="600" class="popup-image">

App/book/index.lua にページテーブルのリストが含まれています

  ```lua
  local scenes = {
    "page1",
    "page2",
    "page3",
    "page4",
    "myNewPage",
  }
  return scenes
  ```

## ゴミ箱

<img src="{{< ref-img "img/trash_over.png" >}}" width="48" class="popup-image">

現在のページは削除されます。

## コンテキストメニュー

### ブック名

- 名前を変更
- 削除
- VS Codeで

<img src="{{< ref-img "./img/2025-08-06-12-45-37.png" >}}" width="600" class="popup-image">

### ページ名

ページテーブル内のページを右クリックすると、コンテキストメニューが表示されます。

<img src="{{< ref-img "./img/2025-08-06-12-47-04.png" >}}" width="300" class="popup-image">

- 新着

新しいページを追加します

- 名前を変更

現在のページの名前を変更します

- 編集

(TODO) ページプロパティを編集する

- VS Codeで

index.lua が表示されます。

- コピー

現在のページをコピーします

- 貼り付け

page_copied が作成されました。名前を変更するには **Rename** を使用してください。

- 削除

ページを削除します

### VS Codeで

index.lua が Visual Studio Code で開かれています。VS Code で Alt + ↑/↓ キーを使用すると、レイヤーの行を上下に移動させて、レイヤーの順序を変更できます。

- App/book/components/index.lua

  ```lua
  local sceneName = ...
  --
  local scene =
    require("controller.scene").new(
    sceneName,
    {
      --name = "landscape",
      components = {
        layers = {
          {
            background = {
              class = {}
            }
          },
          {
            bg = {
              class = {}
            }
          },
          {
            copyright = {
              class = {}
            }
          },
          {
            GroupA = {
              class = {}
            }
          },
          {
            star = {
              class = {}
            }
          },
          {
            hello = {
              class = {}
            }
          }
        },
        audios = {},
        groups = {},
        timers = {},
        variables = {},
        joints = {},
        page = {}
      },
      commands = {},
      onInit = function(scene)
        --print("onInit")
      end
    }
  )
  --
  return scene
  ```