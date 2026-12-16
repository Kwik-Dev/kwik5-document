---
title: "コマンドとイベント"
chapter: true
weight: 11
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c0458a59558a6f12
translated_at: "2026-12-16"
---

> コマンドとイベント

## ブックのページに関するイベントについて

commands/myAction.lua は dispatchEvent 関数によって実行されます

```lua
  UI:dispatchEvent({
    name = "myAction",
    UI = UI
  })
  ```

this myAction は components/pageX/index.lua の commands テーブル内で定義されています。

components/pageX/index.lua 内のボタンを確認すると、buttonOne レイヤーには tap と drag の2つのイベントが設定されています。これらの tap および drag イベントは、commands/buttonOne/tap.lua と commands/buttonOne/drag.lua によって処理されます。

Kwikでは、コマンドはActionと呼ばれます。dispatchEventを使用して、myAction.luaやmyEvents.testHandler.luaへパラメータと共にイベントを送信できます。

```lua
{
    name = "kwik4_1280x1920",
    layers = {
          {  bg={} },
          {  buttonOne={ events = {tap, drag}} },

    },
    components = {
      audios = { },
      groups = {  },
      timers = {  },
      variables = {  },
      others = { }
     },
    commands = { "myAction", "myEvents.testHandler" },
    onInit = function(scene) print("onInit") end
}
```

関連するLuaファイルはcommandsフォルダ内にあります。

- editor.template/commands/pageX - buttonOne
    - tap.lua
    - drag.lua - myAction.lua - myEvents/testHandler.lua

---

## ブックの一般的なアクション

例として、commands/common ディレクトリ内に Lua コマンドを作成します。

- commands/common/myEvent.lua


  ```lua
  local instance = require("commands.kwik.baseCommand").new(
    function (params)
      local UI    = params.UI
      print("myEvent")
    end)
  return instance
  ```

{{<img src="./img/2022-07-26-15-33-26.png" width="200" class="popup-image">}}

main.lua の bootstrap 関数の引数として渡してください

```lua
local common = {commands = {"myEvent"}, components = {myComponent={}}}

require("controller.index").bootstrap({
  name="book", sceneIndex = 1, position = {x=0, y=0},
  common =common
})

```

controller/ApplicationContext.lua の init 関数によって自動的に追加されます

このコンテキストの初期化は、シーンがロードされるたびに実行されます。以下のようにイベントをディスパッチして myEvent.lua を実行できます。

  ```lua
  UI:dispatchEvent({
    name = "common.myEvent",
    UI = UI
  })
  ```
