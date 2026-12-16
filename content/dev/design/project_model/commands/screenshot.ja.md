---
title: "screenshot"
chapter: true
weight: 30
translation: pending
translation_note: English body; Japanese pending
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