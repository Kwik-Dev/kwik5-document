---
title: "コンポーネントのレイヤーをインポート"
chapter: true
weight: 13
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 56ba212706cfca76
translated_at: "2026-12-16"
---

page indexのLuaファイルでは、"imported" クラスを使用できます。

  ```lua
  layers = {
    ...
    rectCopied = {class = {"imported"}
    ...
    }
  ```

rectCopied_imported.lua
  - x, y - 色は (1, 1, 0) のイエローです

  ```lua
  local props={
    path = "bookTest.components.parts.layers.buttonGroup.redRect",
    name = "rectCopied",
    class = {"button", "linear"},
    text = "hello importer class",
  }

  local layerProps = {
    x         = display.contentCenterX - 150,
    y         = display.contentCenterY - 100,
    color     = {1, 1, 0}
  }

  props.layerProps = layerProps
  props.classProps = {
    button = {},
    linear = {}
  }
  return require("components.kwik.importer").new(props)
  ```

```mermaid
graph TB

subgraph parts
  bg
  square
  subgraph buttonGroup
    redRect
    greenRect
    blueRect
  end
  subgraph redGroup
   rectCopied
   circleRed
  end
  rectCopied -.import.->  redRect

end

subgraph page1
  bg1[bg]
  square1[square]
  buttonGroup1[buttonGroup]
end
square1 -.import.-> square
buttonGroup1 -.import.-> buttonGroup
```

TODO

- [ ] REST API - layerProps, classProps - プロパティのグループ化

    ```lua
    props = {
      redRect = {layerProps = {x=display.contentCenterX+50, color = {0.5,0,0}}},
      redRect_button = {},
    }
    ```

- [ ] GUI クラス "imported" - selectLayer - プロパティ

----
### 1ページ目
- buttonGroup1 と bouttonGroup2 は parts/buttonGroup からインポートされています

Luaによるページインデックス
    ```lua
    layers = {
      {  bg={} },
      {  buttonGroup1={ class={"imported"} } },
      {  buttonGroup2={ class={"imported"} } },
    ```

    {{<img src="./img/2023-06-12-15-58-10.png" width="300" class="popup-image">}}

コンポーネント/レイヤー

  - bg.lua - square.lua - square_import.lua - buttonGroup1 - buttonGroup1_import.lua - buttonGroup2 - buttonGroup2_import.lua


- page1 buttonGroup1_import.lua

  ```lua
  local M={
    path = "bookTest.components.parts.layers.buttonGroup.index",
    name = "buttonGroup1",
  }

  M.props = {
    redRect = {layerProps = {x=display.contentCenterX+50, color = {0.5,0,0}}},
    redRect_button = {},
    redRect_linear = {},
    -- greenRect = {layerProps = {x=200}},
    greenRect = {layerProps = {x=display.contentCenterX+100, color = {0,0.5, 0}}},
    blueRect = {layerProps = {x=display.contentCenterX+150, color = {0,0,0.5}}},
  }

  return require("components.kwik.importer").new(M)
  ```

- page1 square_imported.lua

  ```lua
  local M={
    path = "bookTest.components.parts.layers.square",
    name = "square",
  }

  return require("components.kwik.importer").new(M)
  ```

----
### パーツ

-  redGroup/rectCopied は buttonGroup/Rect からインポートされています

    ```lua
    local layerProps = {
      x         = display.contentCenterX - 150,
      y         = display.contentCenterY - 100,
      color     = {1, 1, 0}
    }
    ```

- index.lua

  ```lua
  layers = {
    {  bg={} },
    {  buttonGroup={
        {redRect ={class={"button", "linear"}}},
        {greenRect = {}},
        {blueRect = {} }}
    },
    { redGroup= {
        {rectCopied = {class = {"imported"}}},
        {circleRed = {}}
      }
    }
  ```

{{<img src="./img/2023-06-12-15-59-27.png" width="300" class="popup-image">}}

コンポーネント / レイヤーファイル

  - bg.lua - square.lua - square_animation.lua - buttonGroup
    - redRect.lua
    - redRect_button.lua
    - redRect_linear.lua
    - greenRect.lua
    - blueRect.lua - redGroup
    - rectCopied.lua
    - rectCopied_import.lua
    - circleRed.lua

- parts redGroup/rectCopied_imported.lua

  - props.layerProps - props.classProps

    ```lua
    local M={
      path = "bookTest.components.parts.layers.buttonGroup.redRect",
      name = "rectCopied",
      class = {"button", "linear"},
      text = "hello importer class",
    }

    local layerProps = {
      blendMode = "normal",
      height    = 50,
      width     = 50,
      kind      = solidColor,
      name      = "redRect",
      type      = "png",
      x         = display.contentCenterX - 150,
      y         = display.contentCenterY - 100,
      alpha     = 100/100,
      color     = {1, 1, 0}
    }

    props.layerProps = layerProps
    props.classProps = {
      button = {},
      linear = {}
    }

    return require("components.kwik.importer").new(props)
    -- this import need to call redRect.lua, redRect_button.lua redRect_linear.lua
    ```
---
### インスタンス名

構文は {{parent}}.{{name}} です。以下のようにアクセスできます。

- local obj = UI.sceneGroup("three.eight")

> 1つのページ内のすべてのレイヤーにおいて、parent.nameは一意である必要があります。

Application.lua

  ```lua
  function newModule(name)
    local M = {}
    local parent = name:match("(.-)[^%.]+$")
    local root = parent:sub(1, parent:len()-1):match("(.-)[^%.]+$")
    M.name = name:sub(root:len()+1)
    local isLayers = M.name:find("layers.")
    if isLayers then
      M.name = M.name:sub(8)
    end
    M.newInstance = newInstance
    return parent, root, M
  end
  ```


例えば、レイヤーグループ「three」のインスタンスを作成してみましょう。

{{<img src="./img/2023-06-13-14-20-24.png" width="300" class="popup-image">}}

  ```lua
       layers = {
        {one = {}},
        {two={class={"linear"}}},
        {three = {
          { four={}},
          { five={class={"myClass"}}},
          { six={
              { seven = {class={"myClass", "linear"}}},
              { eight = {}}
            }
          }
        }}
      },
  ```

    {{<img src="./img/2023-06-13-12-04-33.png" width="200" class="popup-image">}}

このように、別のページにインポートすることもできます。

   ```lua
   layers = {
      {  bg={} },
      {  three={ class={"imported", "linear"} } },
    },
   ```

   - three_imported.lua

      ```lua
      local M={
          path = "bookTest.components.page2.layers.three",
          name = "three",
        }

        M.props = {
          four={layerProps = {color={1,0,1}}},
          five={layerProps = {color={0,1,0}}},
          five_myClass = {},
          six={
              seven = {layerProps = {color={1,0,0}}},
              seven_myClass = {},
              seven_linear = {},
              eight = {layerProps = {color={1,1,0}}}
            }
        }

      return require("components.kwik.importer").new(M)
      ```

   - three_linear.lua

     ```lua
     function M:didShow(UI)

        local obj =  UI.sceneGroup["six.eight"]
        local linearOne, linearTwo

        linearOne = function()
          transition.to(obj, {xScale = 2, yScale=2, onComplete = linearTwo})
        end

        linearTwo = function()
          transition.to(obj, {xScale = 1, yScale=1, onComplete = linearOne})
        end

        linearOne()
      end

     ```

     {{<img src="./img/2023-06-13-12-37-20.png" width="400" class="popup-image">}}


----

### page index.lua でインポートされたクラス

詳細は [get_started/import_component/] をご覧ください。

page indexのLuaで"imported"クラスを設定する

例えば、components/page1.lua 内で
```lua
layers = {
  ...
  rectCopied = {class = {"imported"}
  ...
  }
```

rectCopied_imported.lua は、props.path で指定されたレイヤーを再利用し、新しい異なるプロパティを割り当てます。

例えば、parts.psd 内に buttonGroup/redRect が存在し、それが page1 index.lua にインポートされている場合などです。

```lua
local props={
  path = "book.components.parts.layers.buttonGroup.redRect",
  name = "rectCopied",
  class = {"button", "linear"},
  text = "hello importer class",
}

local layerProps = {
  x         = display.contentCenterX - 150,
  y         = display.contentCenterY - 100,
  color     = {1, 1, 0}
}

props.layerProps = layerProps
props.classProps = {
  button = {},
  linear = {}
}
return require("components.kwik.importer").new(props)
```
