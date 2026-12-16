---
title: "Layer Properties"
chapter: true
weight: 1
---

- [ ] properties
  - [ ] infinity
    - [ ] orientation
  - [ ] layerAsBg
  - [ ] rendering as jpeg
  - [ ] alignment
  - [ ] blendMdde
- [x] language
- [ ] addCode

## Properties

<img src="{{< ref-img "./img/icons/layerPropColor_over.png" >}}" width="48" class="popup-image">

<div style="display: flex;">
  <div style="width: 50%;">
    The following properties can be set for each layer:
    <img src="{{< ref-img "./img/2025-02-26-18-53-59.png" >}}" width="600" class="popup-image">
  </div>
  <div style="width: 50%; padding-left: 20px;">

  ```lua
  M.properties = {
    {{#properties}}
    blendMode = "{{blendMode}}",
    height    = {{height}},
    width     = {{width}} ,
    kind      = "{{kind}}",
    name      = "{{name}}",
    type      = "{{type}}",
    x         = {{x}},
    y         = {{y}},
    alpha     = {{alpha}},
    --
    align       = "{{align}}",
    randXStart  = {{randXStart}},
    randXEnd    = {{randXEnd}},
    randYStart  = {{randYStart}},
    randYEnd    = {{randYEnd}},
    --,
    xScale     = {{xScale}},
    yScale     = {{yScale}},
    rotation   = {{rotation}},
    --,
    ---
    {{/properties}}
  }
  ```
  </div>
</div>

- mX, mY: coordinate in the simulator, (x,y) is coordinate from photoshop layer properties

## Language

<img src="{{< ref-img "./img/icons/setLangColor_over.png" >}}" width="48" class="popup-image">

Before using multi-Language feature in kwik editor, it is necessary for kwik exporter in Photoshop to publish images for each language.

1. create  a layer group, and create layers named with language codes
2. select a layer group and use kwik exporter: Layer Groups > Unmerge

For example, lingualSample/page2.psd has four layer groups:father, flyOver, fly and which. All of them have "en", "jp", "sp" and "pt" layer


   <img src="{{< ref-img "./img/2025-02-27-11-14-48.png" >}}" width="1600" class="popup-image">


   <img src="{{< ref-img "./img/2025-02-27-11-18-53.png" >}}" width="600" class="popup-image">

In kwik editor, select father layer then click Language icon

- langClassDeleget: true

  if you set it false, you can assign each layer in a layer group, different animation or buttons etc. If true, you can set a class to the 1-st children of layer group, and then kwik applies the class to the rest of children.

  <img src="{{< ref-img "./img/2025-02-27-11-20-59.png" >}}" width="600" class="popup-image">

Save it. And only the layer according to the language code (default is set in main.lua) is displayed in the simulator.

  <img src="{{< ref-img "./img/2025-02-27-11-24-56.png" >}}" width="600" class="popup-image">

## Add Code

<img src="{{< ref-img "./img/icons/addCodeColor_over.png" >}}" width="48" class="popup-image">
