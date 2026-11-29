---
title: "Kwik Editor in Solar2D"
chapter: true
weight: 3
---

## Solar2D Project - kwik editor structure Overview

A project which is published with Kwik exporter is organized in the structure of `book`, `page` and `layer`. A collection of psd files is `book', and `page' is a psd file, layer is a layer of a psd file.

- Book > Page  > Layer

The names of your PSD files and layers are used to create matching Lua files.

For example, if you have `Photoshop/book/pageOne.psd`, the page is called "pageOne".

| kwik5 |
|:------|
| App/{bookName}<br> - assets/images/pageOne <br> - components/pageOne <br> - commands/pageOne <br> - components/pageOne/index.lua <br>|

> **Note:** In Kwik4, page names were fixed like page01, page02, etc. In Kwik5, PSD filenames are used directly. Also, "bookshelf" in Kwik4 is now called "bookstore" for multi-book projects.

### New Project Manually

A book can be created by the `kwik` CLI. You don't need Adobe Photoshop and Kwik exporter, you may use other tools or Generative AI to make png/jpeg by your own and to create the code according to Kwik framework/components if you want to use Kwik Editor

```bash
kwik book new MyStory page1 page2 page3
```

`kwik book new` creates the book skeleton with one blank background layer per page —
the job the old `create_book.command` (Mac) and `create_book.bat` (Win) did.

>[!primary] Add Page manually
>  [Kwik Editor > Page View](/kwik_editor/page/#add-page) creates a blank page, or you may use copy page too — or `kwik page add MyStory page4`.


then edit main.lua to set the default book and the page. See [main.lua section](introduction/kwik_editor/#mainlua)

### Usage

```
kwik book new <book_name> [<page>…]
```

Run it in the project folder; `--project <path>` points it at a project elsewhere.

### Parameters

1. **book_name**: The name of your book project (required)
2. **pages**: One or more page names (optional; without them the book gets one page, `page1`)

> The old scripts also took a `destination` (usually `Solar2D`) because they were
> shell scripts writing into one folder. `kwik` works on the project, so there is
> no destination argument: the book lands in `Solar2D/App/<book>`.

### Examples

Create a book named "MyStory" with one page, then with three:

```bash
kwik book new MyStory
kwik book new MyStory page1 page2 page3
```

### Directory Structure

The command will create the following structure under `Solar2D/App/`:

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

### Notes

- The command lays down **code only** — no PSDs, images, audio or video. Copy the
  art in yourself, or let `kwik asset` list what is missing
  (see [Books and pages]({{% relref "/kwik_CLI/book_page" %}})).
- `kwik book` (no arguments) lists the project's books, and `kwik page <book>`
  lists one book's pages — useful for checking what was created.


---

## Using the Kwik Editor in Solar2D

{{<img src="./img/2024-11-22-19-36-23.png" width="600" class="popup-image">}}

The Kwik editor lets you edit your project with little or no code.

- **Page view:**
  Select a book and navigate to a page for editing.

  {{<img src="./img/2024-11-15-14-45-58.png" width="10800" class="popup-image">}}

- **Component view:**
  Add animations, buttons, etc. to layers. The editor updates your Lua code when you save component or event properties.

  The image below shows the Candice layer selected for creating a linear animation.

  {{<img src="./img/2024-11-15-14-51-09.png" width="1080" class="popup-image">}}

  There are three icons to switch between lists:

  <div style="display: flex;justify-content: space-evenly;width:100px">
    {{<img src="./img/toolLayer_over.png" width="48" class="popup-image">}}
    {{<img src="./img/actions_over.png" width="48" class="popup-image">}}
    {{<img src="./img/toolAssets_over.png" width="48" class="popup-image">}}
  </div>

  - **Component icon:** Shows layers in the page. The top bar lists Kwik components like Layer, Audio, Group, Timer, Variable, Joint.
  - **Action icon:** Shows actions. You can create or edit actions.
  - **Asset icon:** Lists files in the App/book/assets folder (audio, video, spritesheets, etc.) for use in your project.

For example, with Group component you can create a group of display.newGroup in Kwik editor

  ```
  groupA
    layer1
    layer2
  ```

Replacement components, a layer image is replaced with the following media

  - imagesheet(spritesheet)
  - video
  - particles
  - web
  - map

Layer can be configured for

  - button
  - animation
  - physics

Other Solar2D components

- audio
  - short (event)
  - long (stream)
  - sync (audio and text)
- timer

---

### Component Icon

{{<img src="./img/toolLayer_over.png" width="48" class="popup-image">}}

Shows the layers in the current page. The top bar includes:

- Layer
- Audio
- Group
- Timer
- Variable
- Joint

{{<img src="./img/2024-11-26-19-15-50.png" width="400" class="popup-image">}}

### Action Icon

{{<img src="./img/actions_over.png" width="48" class="popup-image">}}

Lets you create or edit actions.

{{<img src="./img/2024-11-26-19-28-57.png" width="400" class="popup-image">}}

Click "New" to create a new action.

{{<img src="./img/2024-11-26-19-49-39.png" width="1200" class="popup-image">}}

### Asset Icon

{{<img src="./img/toolAssets_over.png" width="48" class="popup-image">}}

Shows buttons for listing files in the App/book/assets folder.

{{<img src="./img/2024-11-26-19-18-00.png" width="400" class="popup-image">}}

You can select audio, video, spritesheets, etc. from the assets folder to use in your pages at runtime.

---

Sometimes it's faster to edit or add code snippets directly to your `.lua` files. Understanding the code generated by the Kwik editor can help.

---

## main.lua

A Solar2D project is loaded into Solar2D simulator by specifying main.lua file

- [Solar2D Documentation  ▸  Developer Guides  ▸  Getting Started > Chapter 1 — Creating a project](https://docs.coronalabs.com/guide/programming/01/index.html)

  - [Step 3 – Solar2D Simulator > main.lua](introduction/#step-3--solar2d-simulator--mainlua)

  - [Solar2D Welcome Window > Open Project](get_started/step2_editor/)

To load a book project of Kwik, set env.book and env.gotoPage with your default book name and page.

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

Pages are defined in `App/{Book Name}/index.lua`:

```lua
local scenes = {
  "page1",
  "page2",
  "yourPageName"
}
return scenes
```

- You can change the order of pages in the `scenes` table.
- You can add your own (custom) pages.

> **Note:** Kwik4 used `.kwk` XML files for project properties. Kwik5 uses `.lua`.

---

## Page Index – components/page/index.lua

Each page has a file: `App/{bookName}/components/{pageName}/index.lua`

This file contains two main objects:

- `components`
- `commands`

### components > layers

Layers from Photoshop (images) and other resources are listed here.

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

- You can add your own (custom) layers.
- Nested layers are supported:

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

#### Layer class

Animations, buttons, and layer replacements (spritesheet, video, particles, etc.) are defined with **class names** in Kwik5.

For example, the "witch" > "en" layer with a linear animation has the "linear" class attached in `index.lua`:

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

- The file `{{layer}}_{{class}}.lua` should be present in the layers/page/ folder.
- Multiple classes are supported. You can add your own custom class to a layer:

  ```lua
  components = {
    layers = {
      ...
      { title = {}, class = {"animation", "button", "yourClass"} },
    }
  }
  ```

> **Note:** In Kwik4, you had to give each animation a unique name. In Kwik5, animations and buttons are identified by layer and class name—no need to assign a separate name.

#### components > audios, groups, timers, variables, page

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

### Action Commands

Events from buttons or animation completions are defined in the `commands` table.

For example, the `panelOne.OK` event comes from a button in `panelOne`. It triggers the OK event, and the code in `panelOne.OK.lua` in `App/{bookName}/commands/{pageName}` will run.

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

## Component Properties

Properties for animations, buttons, and layer replacements (spritesheet, video, particles) are edited and saved with the Kwik Editor.

These property values are attached as a component class to a layer, so designers can edit without code.

| kwik5 |
|:------|
| In Photoshop, the Kwik exporter publishes `.lua` files with layer properties.<br><br>1. In the Solar2D simulator, the Kwik editor reads these properties directly.<br>2. You can create or modify animations, buttons, etc. with the editor.<br><br>Developers can also edit the `.lua` files directly in a text editor.|

{{<img src="./img/2024-11-15-16-21-45.png" width="400" class="popup-image">}}

- App/{Book Name}/components/{Page}/layers/{Layer}.lua

| kwik5 |
|:------|
| UI.sceneGroup = display.newGroup() |
| local bg = UI.sceneGroup.bg |

Example: `App/lingualSample/components/page1/layers/Candice_linear.lua`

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

> **Note:** Kwik5 is designed to be a low-code tool, making it easy to work with Lua code directly. See the next Lua section for more.

---

## Action Command Properties

- App/{bookName}/commands/{pageName}/{commandName}.lua

{{<img src="./img/2024-11-27-16-38-58.png" width="1080" class="popup-image">}}

Example: `App/book/commands/page1/actionOne.lua`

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

#### Variables

Edit variables in the action command dialog:

- target: LCD
- Value: value..'1'
- type: function

This generates code like:

```lua
UI.setVariable("LCD", function(value) return value..1 end)
```

You can also use `UI.getVariable(varName)` in your own code.

See more in [tutorial/keyboard/]({{% ref "/tutorial/keyboard/" %}} "Keyboard")

---

## Assets

{{<img src="./img/2024-11-22-18-51-06.png" width="1200" class="popup-image">}}

The Kwik editor automatically creates `App/book/assets/model.lua` by reading folders/files under `App/book/assets`.

You can create audio components, layer replacements (video, particles, sync audio & text, spritesheets) by selecting from the asset table.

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

To set a layer for video replacement:

1. Click `_target` in the properties panel.

   {{<img src="./img/2024-11-22-18-53-19.png" width="400" class="popup-image">}}

2. Select a layer for video replacement.

   {{<img src="./img/2024-11-22-18-52-52.png" width="200" class="popup-image">}}

3. You'll see a star set in the `_target` property.

   {{<img src="./img/2024-11-22-18-54-57.png" width="400" class="popup-image">}}

See more in [get_started/component_with_asset/]({{% ref "/get_started/component_with_asset/" %}} "component with asset")

---

## Kwik Project File Locations

Images and Lua files from a PSD are published under the **App** folder by Kwik exporter in Photoshop:

| kwik5 |
|:----------------------------------------------------------------|
| {{project root}} |
| {{project root}}/Photoshop/{{Book Name}}//*.psd |
| {{project root}}/Solar2D |
| {{project root}}/Solar2D/**App**/{{Book Name}}/assets/images |
| {{project root}}/Solar2D/**App**/{{Book Name}}/components/{{Page}} |

{{<img src="./img/2024-11-15-16-15-36.png" width="300" class="popup-image">}}

----

## Photoshop Layers for multiple languages

- normal

  ```
  book1/
    page1.psd
      layer1
        layer1_1
        layer1_2
      layer2
    page2.psd
  ```

  one .psd makes a composer.scene of Solar2D

- lang code

  ```
  book1/
    page1.psd
      layer1
        en
        jp
        sp
      layer2
  ```

  layer is displayed according to language choice of user.

