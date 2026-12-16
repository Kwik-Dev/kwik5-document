---
title: "コンポーネント"
chapter: true
weight: 9
translation: machine
translated_model: gemma4:26b-mlx
source_hash: eb44393a0c8573bb
translated_at: "2026-12-16"
---

> コンポーネント

例えば、components/pageX/page/swip.lua はページ遷移を可能にし、components/pageX/audios フォルダには short/audioOne.lua や long/audioTwo.lua といった複数のオーディオ Lua ファイルを格納できます。short のオーディオファイルは audio.loadSound() でメモリにロードされ、long のオーディオファイルは audio.loadStream() でストリーミング再生されます。


```lua
local sceneName = ...
--
local scene = require('controller.scene').new(sceneName, {
    name = "pageX",
    components = {
      layers = {
          {  bg={} },
      },
      audios = { short = {"audioOne"}, long= {"audioTwo" },
      groups = {  },
      timers = {  },
      variables = {  },
      page = { "controllers.swipe" }
     },
    commands = { },
    onInit = function(scene) print("onInit") end
})
--
return scene

```

{{<img src="./img/2022-12-01-18-31-03.png" width="300" class="popup-image">}}

### ページ

- 共通
- コントローラー - スワイプ - キーボード

### オーディオ

### グループ

### タイマー


---
## 共通コンポーネント

共通コンポーネントは components/common ディレクトリに追加できます。

{{<img src="./img/2022-07-26-15-46-42.png" width="240" class="popup-image">}}

main.lua の bootstrap 関数の引数として渡してください

```lua
local common = {commands = {"myEvent"}, components = {"myComponent"}}

require("controller.index").bootstrap({
  name="book", sceneIndex = 1, position = {x=0, y=0},
  common =common
})

```

共通コンポーネントは、シーン内のすべてのレイヤーコンポーネントがレンダリングされた後に実行されます。そのため、UI.layersテーブルを使用してレイヤーコンポーネントにアクセスできます。

例えば、以下の myComponent.lua はタップリスナーをアタッチします

```lua

local M = {}

local function listener(event)
      print("bg is tapped")
end

function M:init(UI)
end
--
function M:create(UI)
end

function _M:didShow(UI)
  local sceneGroup = UI.scene.view
  UI.layers.bg:addEventListener("tap", listener)
end

function M:didHide(UI)
  local sceneGroup = UI.scene.view
  UI.layers.bg:removeEventListener("tap", listener)
end
--
function M:destroy()
end
--
return M

```

## component/layers Lua

App/{book}/components/{page}/layers/{layer}.lua の Lua ファイルを custom/components にコピーできます。

例えば、App/snowMan/components/page1/layers/ground.lua を custom/components フォルダにコピーする場合

main.lua で指定できます。

```lua
...
...
local common = {commands = {"myEvent"}, components = {"ground"}}
...
...
```

次に、custom/components/hat.lua 内の isSharedAsset プロパティを true に設定します。これにより、snowMan ブックのすべてのページで hat が呼び出されるようになります。カスタムコンポーネントは各レイヤーモジュールの呼び出し後に実行されるため、hat は最前面に表示されます。

```lua
...
...
local layerProps = {
 ...
 ...
-- Set isSharedAsset = true, and then set a common module. See kwikTheCatCommon.lua
--
M.isSharedAsset = true
M.imagePath   = "page1/hat.png"

function M:init(UI)
  --local sceneGroup = UI.scene.view
	if not self.isSharedAsset then
    self.imagePath = UI.page ..self.imageName
  end
end
--
function M:create(UI)
	if not self.isSharedAsset then
    self.imagePath = UI.page ..self.imageName
  end
  local obj = self:createImage(UI)
  UI.layers[#UI.layers] = obj
  self.obj = obj

end
...
...
```