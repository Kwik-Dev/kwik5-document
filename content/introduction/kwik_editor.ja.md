---
title: "Solar2DにおけるKwik Editor"
chapter: true
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: cb62fa1011d51228
translated_at: "2026-12-16"
---

## Solar2D プロジェクト - kwik editor の構造の概要

Kwik Exporterで書き出されたプロジェクトは、`book`、`page`、および`layer`の構造で構成されます。PSDファイルのコレクションが`book', and `であり、1つのページはPSDファイル、レイヤーはそのPSDファイル内のレイヤーを指します。

- ブック > ページ > レイヤー

PSDファイルのファイル名とレイヤー名は、対応するLuaファイルの作成に使用されます。

例えば、`Photoshop/book/pageOne.psd` がある場合、そのページは "pageOne" と呼ばれます。

| kwik5 |
|:------|
| App/{bookName}<br> - assets/images/pageOne <br> - components/pageOne <br> - commands/pageOne <br> - components/pageOne/index.lua <br> |

> **注意：** Kwik4では、ページ名はpage01、page02のように固定されていました。Kwik5では、PSDのファイル名が直接使用されます。また、Kwik4の「bookshelf」は、マルチブックプロジェクト向けに「bookstore」へと名称が変更されました。

### 新規プロジェクトを手動で作成

`kwik` CLIを使用すれば、ブックを作成できます。Adobe PhotoshopやKwik Exporterは必要ありません。他のツールや生成AIを使用して独自のPNG/JPEGを作成し、Kwik Editorを使用したい場合は、Kwikのフレームワークやコンポーネントに従ってコードを作成することも可能です。

```bash
kwik book new MyStory page1 page2 page3
```

`kwik book new`は、各ページに空白の背景レイヤーを1枚ずつ配置したブックのスケルトンを作成します。これは、従来の`create_book.command` (Mac) や`create_book.bat` (Win) が行っていた作業と同じです。

> [!primary] ページを手動で追加 [Kwik Editor > Page View](/kwik_editor/page/#add-page) で空白のページを作成するか、ページのコピー機能、または `kwik page add MyStory page4` を使用することもできます。


次に、main.lua を編集してデフォルトのブックとページを設定します。詳細は [main.lua section](introduction/kwik_editor/#mainlua) を参照してください。

### 使い方

```
kwik book new <book_name> [<page>…]
```

プロジェクトフォルダ内で実行してください。`--project <path>`を使用すると、別の場所にあるプロジェクトを指定できます。

### パラメーター

1. **book_name**: ブックプロジェクトの名前（必須）
2. **pages**: 1つ以上のページ名（任意。指定しない場合、ブックには1ページ（`page1`）が作成されます）

> 従来のスクリプトは、単一のフォルダに書き込むシェルスクリプトであったため、`destination`（通常は`Solar2D`）が必要でした。`kwik`はプロジェクト内で動作するため、出力先の引数は不要です。ブックは`Solar2D/App/<book>`に保存されます。

### 活用例

1ページのみの「MyStory」という名前のブックを作成し、次に3ページで作成します。

```bash
kwik book new MyStory
kwik book new MyStory page1 page2 page3
```

### ディレクトリ構造

このコマンドを実行すると、`Solar2D/App/` の下に以下の構造が作成されます：

```
Solar2D/
└── App/
    └── MyStory/
        ├── assets/
        │   ├── images/
        │   │   └── page1/
        │   └── model.lua
        ├── commands/
        │   └── page1/
        ├── components/
        │   └── page1/
        │       ├── audios/
        │       ├── groups/
        │       ├── layers/
        │       │   └── bg.lua
        │       ├── page/
        │       ├── timers/
        │       ├── variables/
        │       ├── joints/
        │       └── index.lua
        ├── models/
        │   └── page1/
        ├── page1.lua
        └── index.lua
```

### 備考

- このコマンドは**コードのみ**を出力します。PSD、画像、オーディオ、ビデオは含まれません。アセットはご自身でコピーしていただくか、`kwik asset` に不足しているものをリストアップさせてください（[Books and pages]({{% relref "/kwik_CLI/book_page" %}}) を参照）。
- `kwik book` (引数なし) はプロジェクト内のブックを一覧表示し、`kwik page <book>` は特定のブックのページを一覧表示します。作成された内容を確認する際に便利です。


---

## Solar2DでのKwik Editorの使用方法

{{<img src="./img/2024-11-22-19-36-23.png" width="600" class="popup-image">}}

Kwik editorを使用すると、コードをほとんど、あるいは全く書かずにプロジェクトを編集できます。

- **ページ表示:** ブックを選択し、編集したいページに移動します。

{{<img src="./img/2024-11-15-14-45-58.png" width="10800" class="popup-image">}}

- **コンポーネントビュー:** レイヤーにアニメーションやボタンなどを追加できます。コンポーネントやイベントのプロパティを保存すると、エディタがLuaコードを自動的に更新します。

以下の画像は、線形アニメーションを作成するために Candice レイヤーを選択している状態を示しています。

{{<img src="./img/2024-11-15-14-51-09.png" width="1080" class="popup-image">}}

リストを切り替えるための3つのアイコンがあります：

  <div style="display: flex;justify-content: space-evenly;width:100px">
    {{<img src="./img/toolLayer_over.png" width="48" class="popup-image">}}
    {{<img src="./img/actions_over.png" width="48" class="popup-image">}}
    {{<img src="./img/toolAssets_over.png" width="48" class="popup-image">}}
  </div>

  - - **コンポーネントアイコン:** ページ内のレイヤーを表示します。上部のバーには、Layer、Audio、Group、Timer、Variable、JointなどのKwikコンポーネントがリストアップされます。 - **アクションアイコン:** アクションを表示します。アクションの作成や編集が可能です。 - **アセットアイコン:** プロジェクトで使用するApp/book/assetsフォルダ内のファイル（オーディオ、ビデオ、スプライトシートなど）をリスト表示します。

例えば、Groupコンポーネントを使用すると、Kwik editor内でdisplay.newGroupのグループを作成できます。

  ```
  groupA
    layer1
    layer2
  ```

置換コンポーネント：レイヤー画像が以下のメディアに置き換わります

  - imagesheet(spritesheet) - ビデオ - パーティクル - ウェブ - マップ

レイヤーの設定項目：

  - ボタン - アニメーション - フィジックス

その他の Solar2D コンポーネント

- オーディオ - 短音（イベント） - 長音（ストリーム） - 同期（オーディオとテキスト）
- タイマー

---

### コンポーネントアイコン

{{<img src="./img/toolLayer_over.png" width="48" class="popup-image">}}

現在のページのレイヤーを表示します。上部のバーには以下が含まれます：

- レイヤー
- オーディオ
- グループ
- タイマー
- 変数
- ジョイント

{{<img src="./img/2024-11-26-19-15-50.png" width="400" class="popup-image">}}

### アクションアイコン

{{<img src="./img/actions_over.png" width="48" class="popup-image">}}

アクションの作成や編集が可能です。

{{<img src="./img/2024-11-26-19-28-57.png" width="400" class="popup-image">}}

「New」をクリックして、新しいアクションを作成します。

{{<img src="./img/2024-11-26-19-49-39.png" width="1200" class="popup-image">}}

### アセットアイコン

{{<img src="./img/toolAssets_over.png" width="48" class="popup-image">}}

App/book/assets フォルダ内のファイル一覧を表示するボタンを表示します。

{{<img src="./img/2024-11-26-19-18-00.png" width="400" class="popup-image">}}

アセットフォルダからオーディオ、ビデオ、スプライトシートなどを選択して、実行時のページ内で使用できます。

---

`.lua` ファイルにコードスニペットを直接追加したり編集したりする方が、作業が早い場合があります。Kwik editor が生成するコードを理解しておくと、作業の効率化に役立ちます。

---

## main.lua

main.lua ファイルを指定することで、Solar2D プロジェクトが Solar2D simulator に読み込まれます。

- [Solar2D Documentation ▸ Developer Guides ▸ Getting Started > 第1章 — プロジェクトの作成](https://docs.coronalabs.com/guide/programming/01/index.html)

  - [ステップ 3 – Solar2D Simulator > main.lua](introduction/#step-3--solar2d-simulator--mainlua)

  - [Solar2D ウェルカムウィンドウ > プロジェクトを開く](get_started/step2_editor/)

Kwikのブックプロジェクトをロードするには、env.bookにデフォルトのブック名、env.gotoPageにページを設定してください。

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
```

---

## App/book/index.lua

ページは `App/{Book Name}/index.lua` で定義されています：

```lua
local scenes = {
  "page1",
  "page2",
  "yourPageName"
}
return scenes
```

- `scenes`テーブル内でページの順序を変更できます。
- 独自の（カスタム）ページを追加することもできます。

> **注意：** Kwik4ではプロジェクトのプロパティに`.kwk` XMLファイルを使用していましたが、Kwik5では`.lua`を使用します。

---

## ページインデックス – components/page/index.lua

各ページには以下のファイルが含まれています： `App/{bookName}/components/{pageName}/index.lua`

このファイルには、主に2つのオブジェクトが含まれています。

- `components`
- `commands`

### コンポーネント > レイヤー

Photoshopのレイヤー（画像）やその他のリソースがここにリストされます。

```lua
page sceneName = ...
--
local scene = require('controller.scene'page(sceneName, {
    name = "page1",
    components = {
      layers = {
          {  bg={} },
          {  gotoBtn={} },
          {  title={} },
          {  customLayerName={} },
       },
      audios = {  },
      groups = {  },
      timers = {  },
      variables = {  },
      page = { }
    },
    commnands = {  },
    onInit = function(scene) print("onInit") end
})
--
return scene
```

{{<img src="./img/2024-11-22-19-46-38.png" width="300" class="popup-image">}}

- 独自の（カスタム）レイヤーを追加できます。
- 入れ子構造のレイヤーに対応しています：

  ```lua
  layers = {
    ...
    { title = {}},
    {
      customLayerTop = {
        {panelOne = {}},
        {panelTwo = { {buttonOne = {}}, {buttonTwo = {}} }}
      }
    }
  }
  ```

#### Layerクラス

Kwik5では、アニメーション、ボタン、およびレイヤーの置換（スプライトシート、ビデオ、パーティクルなど）は**クラス名**で定義されます。

例えば、線形アニメーションが設定された "witch" > "en" レイヤーには、`index.lua` で "linear" クラスが付与されています。

```lua
components = {
  layers = {
    ...
    witch = {
      en = {
        class = { "linear" }
      }
    }
  }
}
```

{{<img src="./img/2024-11-22-19-50-46.png" width="300" class="popup-image">}}

- `{{layer}}_{{class}}.lua` ファイルは layers/page/ フォルダ内に存在する必要があります。
- 複数のクラスをサポートしています。レイヤーに独自のカスタムクラスを追加できます。

  ```lua
  components = {
    layers = {
      ...
      { title = {}, class = {"animation", "button", "yourClass"} },
    }
  }
  ```

> **注意：** Kwik4では、各アニメーションに一意の名前を付ける必要がありました。Kwik5では、アニメーションとボタンはレイヤー名とクラス名によって識別されるため、個別に名前を割り当てる必要はありません。

#### コンポーネント > オーディオ、グループ、タイマー、変数、ページ

```lua
components = {
  ...
  audios = {
    long  = {"longOne", "longTwo"},
    short = {"shortOne", "shortTwo"},
    sync  = {"syncOne", "syncTwo"}
  },
  groups = {"groupOne", "groupTwo"},
  timers = {"timerOne", "timerTwo"},
  variables = {"varOne", "varTwo"},
}
```

{{<img src="./img/2024-11-22-19-56-19.png" width="300" class="popup-image">}}

---

### アクションコマンド

ボタンのクリックやアニメーションの完了によるイベントは、`commands` テーブルで定義されます。

例えば、`panelOne.OK` イベントは `panelOne` 内のボタンから発生します。これにより OK イベントがトリガーされ、`App/{bookName}/commands/{pageName}` 内の `panelOne.OK.lua` のコードが実行されます。

```lua
page sceneName = ...
--
local scene = require('controller.scene'page(sceneName, {
    name = "page1",
    layers = {
          {  bg={} },
    ...
    },
    components = {
    ...
    },
    commnands = {
      "panelOne.OK",
      "panelOne.Cancel",
      "timerOne",
      "actionOne",
      },
    onInit = function(scene) print("onInit") end
})
--
return scene
```

{{<img src="./img/2024-11-22-19-57-31.png" width="300" class="popup-image">}}

---

## コンポーネントのプロパティ

アニメーション、ボタン、およびレイヤーの置換（スプライトシート、ビデオ、パーティクル）のプロパティは、Kwik Editorで編集および保存できます。

これらのプロパティ値はコンポーネントクラスとしてレイヤーにアタッチされているため、デザイナーはコードを書かずに編集を行うことができます。

| kwik5 |
|:------|
| Photoshopでは、Kwik Exporterを使用することでレイヤーのプロパティを含む`.lua`ファイルを書き出せます。<br><br>1. Solar2Dシミュレーターでは、Kwik editorがこれらのプロパティを直接読み取ります。<br>2. エディターを使用すれば、アニメーションやボタンなどの作成・修正が可能です。<br><br>また、開発者はテキストエディターで`.lua`ファイルを直接編集することもできます。 |

{{<img src="./img/2024-11-15-16-21-45.png" width="400" class="popup-image">}}

- App/{Book Name}/components/{Page}/layers/{Layer}.lua

| kwik5 |
|:------|
| UI.sceneGroup = display.newGroup() |
| local bg = UI.sceneGroup.bg |

例：`App/lingualSample/components/page1/layers/Candice_linear.lua`

```lua
local parent,root = newModule(...)

local M = {
  name = "Candice",
  class = "linear", -- "Dissolve" "Path" "Linear" "Pulse" "Rotation" "Tremble" "Bounce" "Blink"
}

M.obj = require(parent.."en").obj

M.layerOptions = {
  referencePoint = "Center", -- "Center" "TopLeft" "TopCenter" "TopRight" "CenterLeft" "CenterRight" "BottomLeft" "BottomLeft" "BottomRight" for text
  deltaX         = 0,
  deltaY         = 0,
}
-- animationProps
M.properties = {
  type    = "", -- group, page, sprite
  target = "witch/en",
  autoPlay = true,
  delay    = 0,
  duration = 2000,
  loop     = 1,
  reverse  = false,
  resetAtEnd  = false,
  --
  easing   = "inCircular", -- 'Linear' 'inOutExpo' 'inOutQuad' 'outExpo' 'outQuad' 'inExpo' 'inQuad' 'inBounce' 'outBounce' 'inOutBounce' 'inElastic' 'outElastic' 'inOutElastic' 'inBack' 'outBack' 'inOutBack'
  -- flip
  xSwipe   = nil,
  ySwipe   = nil,
}
--

M.to = {
  x     = -180,
  y     = -100,
  alpha = 1,
  yScale   = 1.5,
  xScale   = 1.5,
  rotation = 30,
}
-- more option

-- action at the end of animation
M.actions = { onComplete = "" }
...
...
```

> **注意:** Kwik5はローコードツールとして設計されているため、Luaコードを直接簡単に扱うことができます。詳細は次項のLuaセクションをご覧ください。

---

## アクションコマンドのプロパティ

- App/{bookName}/commands/{pageName}/{commandName}.lua

{{<img src="./img/2024-11-27-16-38-58.png" width="1080" class="popup-image">}}

例：`App/book/commands/page1/actionOne.lua`

```lua
local ActionCommand = {}
local AC           = require("commands.kwik.actionCommand")
--
function ActionCommand:new()
  local command = {}
  function command:execute(params)
    local UI         = params.UI
    local sceneGroup = UI.sceneGroup
    local layers     = UI.layers
    local obj        = params.obj

    -- local conditions = require("App." .. UI.book..".common.conditions")
    -- local expressions = require("App." .. UI.book.."common.expressions")

    -- target layer :sceneGroup[layerName]
    -- target animation : layer.animations[index]
    obj = UI:getAnimation("witch/en_linear")
    AC.Animation:play(obj)
  end
  return setmetatable(command, {__index=AC})
end
--
ActionCommand.model = [[
{"name":"flyAnim","actions":[{"command":".animation.play","params":{"target":"witch/en_linear"}}]}
]]
--
return ActionCommand
```

#### 変数

アクションコマンドダイアログで変数を編集：

- ターゲット: LCD
- 値: value..'1'
- タイプ: 関数

以下のようなコードが生成されます：

```lua
UI.setVariable("LCD", function(value) return value..1 end)
```

独自のコード内で `UI.getVariable(varName)` を使用することも可能です。

[tutorial/keyboard/]({{% ref "/tutorial/keyboard/" %}} "Keyboard") で詳細を見る

---

## アセット

{{<img src="./img/2024-11-22-18-51-06.png" width="1200" class="popup-image">}}

Kwik editorは、`App/book/assets`内のフォルダやファイルを読み取ることで、自動的に`App/book/assets/model.lua`を作成します。

アセットテーブルから選択することで、オーディオコンポーネントやレイヤーの置換（ビデオ、パーティクル、オーディオとテキストの同期、スプライトシート）を作成できます。

```lua
{
    audios = {
      {
        name = "click.mp3",
        path = "audios/short",
        links = {{page = "page1"}}
      }
    },
    videos = {
      {
        name = "videoA.mp4",
        path = "videos",
        links = {{page= "page01", layers = {"imageOne"}}}
      },
      {
        name = "videoB.mp4",
        path = "videos",
        links = {
          {page= "page01", layers = {"imageTwo"}}
        }
      }
    },
    sprites = {}
  }
```

ビデオ置換用のレイヤーを設定するには：

1. プロパティパネルの `_target` をクリックします。

{{<img src="./img/2024-11-22-18-53-19.png" width="400" class="popup-image">}}

2. ビデオの置換を行うレイヤーを選択してください。

{{<img src="./img/2024-11-22-18-52-52.png" width="200" class="popup-image">}}

3. `_target` プロパティに星が表示されます。

{{<img src="./img/2024-11-22-18-54-57.png" width="400" class="popup-image">}}

[essentials/component_with_asset/]({{% ref "/essentials/component_with_asset/" %}} "component with asset") で詳細を見る

---

## Kwikプロジェクトファイルの保存場所

PhotoshopのKwik Exporterによって、PSD内の画像とLuaファイルは**App**フォルダ内に書き出されます：

| kwik5 |
|:----------------------------------------------------------------|
| {{project root}} |
| {{project root}}/Photoshop/{{Book Name}}//*.psd |
| {{project root}}/Solar2D |
| {{project root}}/Solar2D/**App**/{{Book Name}}/assets/images |
| {{project root}}/Solar2D/**App**/{{Book Name}}/components/{{Page}} |

{{<img src="./img/2024-11-15-16-15-36.png" width="300" class="popup-image">}}

----

## 多言語対応のPhotoshopレイヤー

- 標準

  ```
  book1/
    page1.psd
      layer1
        layer1_1
        layer1_2
      layer2
    page2.psd
  ```

1つの PSD から Solar2D の composer.scene を作成します

- 言語コード

  ```
  book1/
    page1.psd
      layer1
        en
        jp
        sp
      layer2
  ```

レイヤーはユーザーが選択した言語に従って表示されます。

