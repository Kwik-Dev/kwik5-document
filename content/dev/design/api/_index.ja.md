---
title: "REST API"
chapter: true
weight: 10
translation: pending
translation_note: English body; Japanese pending
---

## Tools

Exporter plugin for PS, XD

  - UXP

    - export images
    - export source code
      1. traverse photoshop layers

          components/pageX/layers/**/*.lua

          > kwik-exporter\src\photoshop\publishCode.ts

      1. traverse App/contentX/
         - commands/pageX/ for events
         - components/pageX for components such as audios,groups ..
         - components/pageX/layers from Photoshop and attached animation, button

          > generate_scene_index\generate_models.lua

      1. merge the both results to output components/pageX/index.lua ⭐️


          ```lua
          local sceneName = ...
          --
          local scene = require('controller.scene').new(sceneName, {
              name = "page01",
              components = {
                  layers = {{bg = {}}, {layerX = {class={button}}}},
                  audios = {},
                  groups = {},
                  others = {},
                  timers = {},
                  variables = {}
              },
              commands = {"bg.clickLayer"},
              onInit = function(scene) print("onInit") end
          })

          return scene
          ```

  - develop/UXP/kwik-exporter

     A layer set is exported as one single image if assets/images/pageX has the folder with the same name of the layer set.

    - export images

    - export props
      -  output .json/.lua

      develop\UXP\kwik-exporter\plugin\kwik\templates\components\

      - layer_image.json
      - layer_image.lua

      (TODO) Update develop\Solar2D\template to sync with the two files.

      (TODO) UXP/plugin/kwik/template is a clone of template/App/contentX

  ```
  ├─Solar2D
  │  ├─robotlegs
  │  │  ├─App
  │  │  │  ├─book
  │  │  │  │  ├─assets
  │  │  │  │  │  ├─images
  │  │  │  │  │  │  └─page01
  │  │  │  │  ├─commands
  │  │  │  │  │  └─page01
  │  │  │  │  │      └─layers
  │  │  │  │  ├─components
  │  │  │  │  │  └─page01
  │  │  │  │  ├──models
  │  │  │  │      └─page01
  │  ├─template
  │  │  ├─App
  │  │  │  └─contentX
  │  │  │      ├─assets
  │  │  │      ├─commands
  │  │  │      │  └─pageX
  │  │  │      ├─components
  │  │  │      │  ├─pageX
  │  │  │      │  │  ├─audios
  │  │  │      │  │  ├─layers
  │  │  │      │  │  │   ├─animations
  │  │  │      │  │  │   ├─images
  │  │  │      │  │  │   ├─interactions
  │  │  │      │  │  │   ├─physics
  │  │  │      │  │  │   └─replacements
  │  │  │      │  │  │       ├─particles
  │  │  │      │  │  │       ├─sprites
  │  │  │      │  │  │       ├─syncAudioText
  │  │  │      │  │  │       ├─videos
  │  │  │      │  │  │       └─www
  │  │  │      │  │  ├─groups
  │  │  │      │  │  ├─page
  │  │  │      │  │  │  ├─controls
  │  │  │      │  │  ├─timers
  │  │  │      │  │  └─variables
  │  │  │      │  └─store ?
  │  │  │      ├─models
  │  │  │      │  └─pageX
  │  │  │      │      ├─commands
  │  │  │      │      └─components
  │  └─tools
  │      ├─kwik-editor
  └─UXP
      └─kwik-exporter
          ├─plugin
          │  ├─icons
          │  └─kwik
          │      ├─templates
          │      │  ├─components
          │      │  │  └─kwik
          │      │  ├─model
          │      │  │  ├─components
          │      │  │  ├─events
          │      │  │  └─layers
          │      │  └─scenes

  ```


Editor

  - Solar2D Desktop App

    - /develop/Solar2D/tools/kwik-editor

  - (Maybe) Web App (React)

REST Server

  - receives Props and Commands and then renders .lua/.json

    /develop/Solar2D/tools/pegasus-harness

    /develop/Solar2D/tools/pegasus-launcher


Utilities

  - generating scene/pageX/index.lua

    the table in the index.lua is created by iterating files in editor.template/components and template/commands

  - scaffolding (optional)

    it outputs .lua files to components and commands folder by reading scene/pageX/index.lua

    /develop/Solar2D/tools/generate_scene_index