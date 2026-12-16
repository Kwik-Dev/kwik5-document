---
title: Kwik Editor Screen Orientation
weight: 6
translation: pending
translation_note: English body; Japanese pending
---


controller/scene.lua -- sceneGroup is translated to the center

```lua
function scene:create(event)
  if self.UI.props.appName == nil then
    self.calssType = event.params.sceneProps.classType
    self.UI = event.params.sceneProps.UI
    self.model = event.params.sceneProps.model
    self.getCommands = event.params.sceneProps.getCommands
    self.app = event.params.sceneProps.app
  end
  --
  -- local sceneGroup = self.view -- this comes from composer
  --self.UI.sceneGroup = self.view
  --
    self.UI.sceneGroup.x = display.contentCenterX
    self.UI.sceneGroup.y = display.contentCenterY
    self.UI.sceneGroup.anchorX = .5
    self.UI.sceneGroup.anchorY = .5
    self.view:insert(self.UI.sceneGroup)

```

## build.setting with landscape

{{<img src="../dev/img/2023-11-26-11-17-07.png" width="400" class="popup-image">}}

## build.setting with portrait

{{<img src="../dev/img/2023-11-25-19-06-19.png" width="600" class="popup-image">}}

The editable tables for spritesheet, and sync text&audio looks like this

{{<img src="../dev/img/2023-11-26-12-14-23.png" width="600" class="popup-image">}}