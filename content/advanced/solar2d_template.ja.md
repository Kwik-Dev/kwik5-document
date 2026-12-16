---
title: Solar2D Template
weight: 8
translation: pending
translation_note: English body; Japanese pending
---

> Project Template

you can check out App/book folder from github instead of using Kwik UXP plugin to publish a book folder.

// TODO github url

The checked out book folder has page1 folder without any *.lua nor image files. If you want to rename the page name, just use Finder or File Explorer, and change the table value in index.lua

- assets/images/page1
- commands/page1
- components/page1

- index.lua

    ```lua
    local scenes = {"page1"}
    return scenes
    ```

- components/page1/index.lua
  > empty layers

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


