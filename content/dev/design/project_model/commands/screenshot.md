---
title: "screenshot"
chapter: true
weight: 30
---

### Screenshot Action Command

action editor > Interactions > screenshot

> //defined in editor.action.model.lua

  ```lua
  M.commands{
    ...
    screenshot = {
      take = {
        ptit = "",
        message = "",
        shutter = true,
        hideLayers = {}
      }
    },
    ```