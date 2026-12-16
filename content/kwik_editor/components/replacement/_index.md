---
title: "Replacement Tool"
chapter: true
weight: 2
---

Classes
| Icon                                                         | Name        | Asset            | Icon                                                     | Name   | Asset              |
|--------------------------------------------------------------|-------------|------------------|----------------------------------------------------------|--------|--------------------|
| <img src="{{< ref-img "img/icons/repCounterColor_over.png" >}}" width="48" class="popup-image">    | Counter     |                  | <img src="{{< ref-img "img/icons/repSpriteColor_over.png" >}}" width="48" class="popup-image"> | Sprite | assets/sprites     |
| <img src="{{< ref-img "img/icons/repDynColor_over.png" >}}" width="48" class="popup-image">        | DynamicText |                  | <img src="{{< ref-img "img/icons/repSyncColor_over.png" >}}" width="48" class="popup-image">   | Sync   | assets/audios/sync |
| <img src="{{< ref-img "img/icons/repInputColor_over.png" >}}" width="48" class="popup-image">      | InputText   |                  | <img src="{{< ref-img "img/icons/repTextColor_over.png" >}}" width="48" class="popup-image">   | Text   |                    |
| <img src="{{< ref-img "img/icons/repMapColor_over.png" >}}" width="48" class="popup-image">        | Map         |                  | <img src="{{< ref-img "img/icons/repVectorColor_over.png" >}}" width="48" class="popup-image"> | Vector |                    |
| <img src="{{< ref-img "img/icons/repMaskColor_over.png" >}}" width="48" class="popup-image">       | Mask        | assets/images    | <img src="{{< ref-img "img/icons/repVideoColor_over.png" >}}" width="48" class="popup-image">  | Video  | assets/videos      |
| <img src="{{< ref-img "img/icons/repMultiplierColor_over.png" >}}" width="48" class="popup-image"> | Multiplier  |                  | <img src="{{< ref-img "img/icons/repWebColor_over.png" >}}" width="48" class="popup-image">    | Web    | assets/wwww        |
| <img src="{{< ref-img "img/icons/repParticlesColor_over.png" >}}" width="48" class="popup-image">  | Particles   | assets/particles |                                                          |        |                    |



<img src="{{< ref-img "./img/2025-02-10-11-43-24.png" >}}" width="400" class="popup-image">


## Mask

- [ ] TODO When a mask is created, animation should be applied to the mask object

  ```lua
  function M:didShow(UI)
    local obj = UI.sceneGroup[self.properties.target]
    timer.performWithDelay(1000, function()
      obj.group.maskScaleX = obj.group.maskScaleX * 1.5
      obj.group.maskScaleY = obj.group.maskScaleY * 1.5
    end, 5)
  end
  ```

  ref /Applications/Corona/SampleCode/Graphics/Flashlight/main.lua

