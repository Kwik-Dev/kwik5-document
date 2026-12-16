---
title: "Commands & Events"
chapter: true
weight: 11
translation: pending
translation_note: English body; Japanese pending
---

> Commands & Events

## For an event for a page in a book

commands/myAction.lua are triggered  with a dispatchEvent function

```lua
  UI:dispatchEvent({
    name = "myAction",
    UI = UI
  })
  ```

this myAction is defined in commands table in components/pageX/index.lua

For a button, you see in components/pageX/index.lua, buttonOne layer has two events. they are tap and drag. These tap and drag events are handled with commands/buttonOne/tap.lua and commands/buttonOne/drag.lua

commands are called as Action in Kwik. You can dispatchEvent with params to myAction.lua, myEvents.testHandler.lua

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

The associated lua files are located in the commands folder

- editor.template/commands/pageX
  - buttonOne
    - tap.lua
    - drag.lua
  - myAction.lua
  - myEvents/testHandler.lua

---

## For a common action for a book

create a command lua in commands/common directory, for example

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

And let it pass in arguments of bootstrap function in main.lua

```lua
local common = {commands = {"myEvent"}, components = {myComponent={}}}

require("controller.index").bootstrap({
  name="book", sceneIndex = 1, position = {x=0, y=0},
  common =common
})

```

context:init function of controller/ApplicationContext.lua automatically adds it

this context init is called everytime when a scene is loaded. You can dispatch an event to execute myEvent.lua like this

  ```lua
  UI:dispatchEvent({
    name = "common.myEvent",
    UI = UI
  })
  ```
