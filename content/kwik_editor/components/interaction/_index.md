---
title: "Interaction Tool"
chapter: true
weight: 4
---

Classes

| Name | Icon | Description |
|------|------|-------------|
| Button | <img src="{{< ref-img "./img/icons/intButtonColor_over.png" >}}" width="48" class="popup-image"> | Interactive element that triggers actions when tapped or clicked |
| Canvas | <img src="{{< ref-img "./img/icons/intCanvasColor_over.png" >}}" width="48" class="popup-image"> | Drawing area that allows free-form content creation and manipulation |
| Drag | <img src="{{< ref-img "./img/icons/intDragColor_over.png" >}}" width="48" class="popup-image"> | Enables objects to be moved around the screen with touch/mouse input |
| Parallax | <img src="{{< ref-img "./img/icons/intParallaxColor_over.png" >}}" width="48" class="popup-image"> | Creates depth illusion by moving layers at different speeds during scrolling |
| Pinch | <img src="{{< ref-img "./img/icons/intPinchColor_over.png" >}}" width="48" class="popup-image"> | Allows scaling objects larger or smaller using two-finger pinch gestures |
| Scroll | <img src="{{< ref-img "./img/icons/intScrollColor_over.png" >}}" width="48" class="popup-image"> | Creates scrollable content areas that extend beyond the visible screen |
| Shake | <img src="{{< ref-img "./img/icons/intShakeColor_over.png" >}}" width="48" class="popup-image"> | Detects device shaking motion to trigger interactions |
| Spin | <img src="{{< ref-img "./img/icons/intSpinColor_over.png" >}}" width="48" class="popup-image"> | Enables rotation of objects through circular finger/mouse movements |
| Swipe | <img src="{{< ref-img "./img/icons/intSwipeColor_over.png" >}}" width="48" class="popup-image"> | Detects directional swipe gestures to navigate or trigger actions |

## Additional Settings

- useStrinctBounds

  ```lua
    if dmc.useStrictBounds then
        local bounds = obj.contentBounds
        xDelta = checkBounds( event.x, { bounds.xMin, bounds.xMax } ) - event.xStart
        yDelta = checkBounds( event.y, { bounds.yMin, bounds.yMax } ) - event.yStart
    else
        xDelta = event.x - event.xStart
        yDelta = event.y - event.yStart
    end
  ```

-----

https://docs.coronalabs.com/guide/media/imageMask/index.html
- Hit Masking

interactins/book.psd will be published with each button of ReadMe layer group in the psd file

- layer group: ReadMe
  - sp
  - pt
  - ja
  - en

<img src="{{< ref-img "./img/2025-01-28-15-49-09.png" >}}" width="1600" class="popup-image">

In Kwik exporter panel > Layer Groups
 - Unmerge

    children of a layer group are exported

  - Cancel

    one image of a layer group is exported

 - Refresh

    it refreshes the current export settings of layer groups


kwikmask layer is used to specify a button area of kwkwitch where user is able to touch it

<img src="{{< ref-img "./img/2025-01-28-15-54-37.png" >}}" width="300" class="popup-image">