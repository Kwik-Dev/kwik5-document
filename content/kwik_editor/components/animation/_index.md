---
title: "Animation Tool"
chapter: true
weight: 3
---

Classes

| Name | Icon | Description |
|---|---|---|
| Linear |  <img src="{{< ref-img "./img/icons/animLinearColor_over.png" >}}" width="48" class="popup-image"> |  Creates a smooth, direct animation from one point to another. |
| Blink | <img src="{{< ref-img "./img/icons/animBlinkColor_over.png" >}}" width="48" class="popup-image"> | Makes an object appear and disappear repeatedly. |
| Bounce | <img src="{{< ref-img "./img/icons/animBounceColor_over.png" >}}" width="48" class="popup-image"> | Simulates a bouncing effect. |
| Filter | <img src="{{< ref-img "./img/icons/animFilterColor_over.png" >}}" width="48" class="popup-image"> | Applies animated visual filters to an object. |
| Path | <img src="{{< ref-img "./img/icons/animPathColor_over.png" >}}" width="48" class="popup-image"> | Animates an object along a defined path. |
| Pulse | <img src="{{< ref-img "./img/icons/animPulseColor_over.png" >}}" width="48" class="popup-image"> | Creates a growing and shrinking effect. |
| Rotation | <img src="{{< ref-img "./img/icons/animRotationColor_over.png" >}}" width="48" class="popup-image"> | Rotates an object. |
| Shake | <img src="{{< ref-img "./img/icons/animShakeColor_over.png" >}}" width="48" class="popup-image"> | Simulates a shaking motion. |
| Switch | <img src="{{< ref-img "./img/icons/animSwitchColor_over.png" >}}" width="48" class="popup-image"> | Switches between different states or images. |

## Layer Animation

## Group Animation

group animation and layer animation to member of a group works together.

for instance, you can create a rotation animation to a layer as member of a group, and create  a linear animation to a group which moves the group position

### Animation to a layer

for instance a red triangle will rotate 720 degree.
- To
  - x, y: nil
  - rotation: 720
  - scale: 0.2

  <img src="{{< ref-img "./img/2024-12-24-21-20-02.png" >}}" width="1600" class="popup-image">

### Animation to a group

group0 position will move to (200, 0)

- group0_linear.lua
  ```lua
  M.to = {
    x     = 200,
    y     = 0,
    --
    alpha = 1,
    yScale   = 1,
    xScale   = 1,
    rotation = 0,
  }
  ```

  <img src="{{< ref-img "./img/2024-12-25-14-54-20.png" >}}" width="1600" class="popup-image">

### Path Animation

- Photoshop/animation/path.psd

  <img src="{{< ref-img "./img/2025-01-26-15-37-52.png" >}}" width="1600" class="popup-image">

  <img src="{{< ref-img "./img/2025-01-26-15-38-38.png" >}}" width="300" class="popup-image">

  - PathSnow closed
  - PathStar open

- Solar2D/animation/path

  <img src="{{< ref-img "./img/2025-01-26-17-37-16.png" >}}" width="1600" class="popup-image">

  select a path json file that has been generated with Kwik exporter in Photoshop. You can find it the image folder of images generated

  - App/book/assets/images/{page name}/
