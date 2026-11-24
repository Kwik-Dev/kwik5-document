---
title: "Group"
chapter: true
weight: 20
---

Toolbar > Group

{{<img src="./img/2024-12-05-14-53-42.png" width="400" class="popup-image">}}

icons

- new group
- trash


## New/Modify

members of a group are chosen from layer table on the left.

- Layer table <- -> Group member table

  use left/right arrow buttons to add/remove between layer table and group-member table.

  - Add/Remove icons

    <div style="display: flex;justify-content: space-evenly;width:100px">
    {{<img src="./img/2024-12-05-14-56-24.png" width="48" class="popup-image">}}
    {{<img src="./img/2024-12-05-14-56-54.png" width="48" class="popup-image">}}
    </div>

  {{<img src="./img/2024-12-05-14-34-15.png" width="1080" class="popup-image">}}


- Group properties

   - name
   - alpha
   - isLuaTable: false

      if true, display.newGroup is not created, a normal lua table is internally created, and you can use it with your external code.

      you can access the group with UI.groups, it can be a displayGroup or a normal lua table which contains the layer names of text string.

      ```
        local myGroup = UI.groups["myGroup"]
      ```

   - rotation
   - xScale
   - yScale

  {{<img src="./img/2024-12-05-14-46-50.png" width="300" class="popup-image">}}

  App/book/components/page/groups/myGroup.lua

  ```lua
  local props = {
    name       = "myGroup",
    members   = {
      "GroupA.SubA.Triangle",
      "GroupA.Ellipse",
    },
    properties = {
      alpha = NIL,
      xScale = NIL,
      yScale = NIL,
      rotation = NIL,
      isLuaTable = false
    }
  }

  if props.properteis.isLuaTable then
    UI.groups[props.name] = props.members
  else
    UI.groups[props.name] = display.newGroup()
    ...
  end

  return require("components.kwik.page_group").set(props)
  ```

- Group Table

  {{<img src="./img/2024-12-05-14-50-54.png" width="300" class="popup-image">}}

  App/book/componets/page/index.lua

  > groups are rendered after layers. There is not GUI to change the order of groups. You may change the order of entries of groups manually in vscode.

  ```lua
  local sceneName = ...
  local model = {
    --name = "",
    components = {
      layers = {
        ...
        ...
      },
      audios = { },
      groups = {
        {myGroup={}}
      },
      timers = {  },
      variables = {  },
      joints    = {  },
      page = {  }
    },
    ...
  ...
  ```

 ## Context Menu (ToDo)

 {{<img src="./img/2024-12-05-15-06-55.png" width="300" class="popup-image">}}

  - New
  - Rename
  - Edit
  - In vscode
  - Copy
  - Paste
  - Delete

## Animation/Interaction
All animations: Linear Blink Bounce Pulse Rotation Tremble Switch Filter Path will work with a group

Interactions: Button, Drag, Pinch, Swipe works with a group.

Layer replacements (spritesheet etc) are not supported
