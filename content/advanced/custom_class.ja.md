---
title: "カスタムクラス"
chapter: true
weight: 12
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 23680328584fbb7a
translated_at: "2026-12-16"
---

> カスタムクラス

独自のクラスの Lua ファイルを commoncomponents/custom フォルダに配置してください

{{<img src="./img/2023-06-03-13-41-23.png" width="200" class="popup-image">}}

App/bookX/pageX/index.lua 内のレイヤーに対して、classname を設定してください

  ```lua
  local sceneName = ...
  --
  local scene = require('controller.scene').new(sceneName, {
      name = "page1",
      components = {
        layers = {
              {  bg={ } },
              {  gotoBtn={ } },
              {  title={ class={"myClass"} } },
        },
        audios = {},
        groups = {},
        timers = {},
        variables = {},
        page = { }
      },
      commands = { },
      onInit = function(scene) print("onInit") end
  })
  --
  return scene
  ```

myClass.lua は、特定のレイヤーに関連付けられたディスプレイ画像オブジェクトとともに呼び出されます。

```lua
  local yourLibrary = require("lib.yourLibrary")
  --
  --
  local M = {}

  --
  function M:init(UI)
  end
  --
  function M:create(UI)
    local obj = UI.sceneGroup[self.name]
  end
  --
  function M:didShow(UI)
  end
  --
  function M:didHide(UI)
  end
  --
  function M:destroy(UI)
  end

  M.set = function(instance)
    return setmetatable(instance, {__index=M})
  end
  --
  return M

```

プロパティは App/bookX/pageX/components/layers/layerX_myClass.lua で定義できます。

{{<img src="./img/2023-06-03-13-23-36.png" width="300" class="popup-image">}}

```lua
M.params={
  mytext = "hello my class",
}
...
...
return M
```

---
## 名前空間としてのclass

クラス名を名前空間として使用できます

例えば、transition2.lua はカスタムクラスであり、"to"、"from"、"moveBy" といった関数を持っています。

{{<img src="./img/2023-06-03-13-42-21.png" width="200" class="popup-image">}}

App/bookX/components/pageX/index.lua 内で、classoption として "." を含む関数名を指定できます。

- 構文は className.classOption です

  ```lua
  local sceneName = ...
  --
  local scene = require('controller.scene').new(sceneName, {
      name = "page1",
      components = {
        layers = {
              {  title={ class={"transition2.to"} } },
        },
         ...
         ...
  })
  --
  return scene
  ```

- title レイヤーは現在 transition2 クラスを使用しています。独自のクラスを作成して components/common フォルダ内にコードを記述することも可能です。例えば、

  - components/custom/transition2.lua

> classOption に "to" が含まれています

    ```lua
    local parent,root, M = newModule(...)
    --
    local transition2 = require("extlib.transition2")

    local _layerProps = {
      name = M.name,
      text = "hello my class",
    }
    --
    function M:init(UI)
    end
    --
    function M:create(UI)
    end
    --
    function M:didShow(UI)
      local classOption = self.classOption or "to"
      local obj = UI.sceneGroup[self.name]
      if obj then
        self.transition_id = transition2[classOption](obj, self.params or {x=10})
      end
    end
    --
    function M:didHide(UI)
      --transtiion2.cancel(self.transition_id)
    end
    --
    function M:destroy(UI)
    end
    --
    function M:new(props)
      return self:newInstance(props, _layerProps)
    end
    --
    return M
    ```

-  transition2.lua の self.params は、App/bookX/pageX/layers/title_transiton2.lua 内で定義する必要があります。

{{<img src="./img/2023-06-03-12-47-20.png" width="300" class="popup-image">}}

 ```lua
  M.params ={
    {x = 260, delay = 400},
    {y = 260, xScale = -0.8, delay = 800},
    {xScale = -1, yScale = 1, delay = 400},
    {x = 60, xScale = -0.6, yScale = 0.6, delay = 1200},
    {rotation = 135, delay = 400},
    {x = 260, y = 60, alpha = 0, delay = 400},
    {rotation = 0, alpha = 1, delay = 800},
    {x = 60, delay = 400},
    {xScale = 0.8, yScale = 0.8, delay = 400}
  }
```

### インポートされたクラス用

M.props 内の transition2 に対して、"to" などのオプション値を指定して classOption を使用します。

```lua
local M={
  path = "bookTest.components.page2.layers.three.index",
  name = "three",
}
M.props = {
   five_transition2 = {classOption="to"},
}
return require("components.kwik.importer").new(M)
```

---
## 汎用エディタ

ToDo
- ツールバーにカスタムクラス追加ボタンを追加 - components/custom フォルダ内の lfs から利用可能なカスタムクラスの一覧を表示します
- selectLayer でカスタムクラスもリストに表示します。カスタムクラス名を選択すると、編集用の popsTable が表示されます。

{{<img src="./img/2023-06-03-13-52-35.png" width="400" class="popup-image">}}



### REST httpYac

```
### selectLayer with class if exists or not
GET /bookFree/page1/title/?class=transition2.to

###
POST /bookFree/page1/title/?class=transition2.to
Content-Type: application/lua

{
	{x = 260, delay = 400},
	{y = 260, xScale = -0.8, delay = 800},
	{xScale = -1, yScale = 1, delay = 400},
	{x = 60, xScale = -0.6, yScale = 0.6, delay = 1200},
	{rotation = 135, delay = 400},
	{x = 260, y = 60, alpha = 0, delay = 400},
	{rotation = 0, alpha = 1, delay = 800},
	{x = 60, delay = 400},
	{xScale = 0.8, yScale = 0.8, delay = 400}
}
```