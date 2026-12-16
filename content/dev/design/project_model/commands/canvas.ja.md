---
title: "canvas"
chapter: true
weight: 30
translation: pending
translation_note: English body; Japanese pending
---

### Canvas Action Command

{{<img src="./img/2023-04-23-17-04-58.png" width="400" class="popup-image">}}

action editor > Interactions > Canvas

> //defined in editor.action.model.lua

  ```lua
  M.commands{
    ...
    canvas = {
      brush = {
        size = {size = 10, alpha = 1},
        color = {0,0,0,1}
      },
      erase = {},
      undo  = {},
      redo = {}
    },
    ...
    ```