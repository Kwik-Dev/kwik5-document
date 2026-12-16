---
title: "Content X Structure"
chapter: true
weight: 10
translation: pending
translation_note: English body; Japanese pending
---

### Content X Structure


test/base-proj/Solar2D/editor.template

> obsolete develop/UXP/kwik-exporter/plugin/kwik/base-proj/Solar2D/editor.template


```
.
├── assets
│   ├── audios
│   │   ├── long
│   │   ├── short
│   │   └── sync
│   │       ├── en
│   │       ├── jp
│   ├── fonts
│   ├── images
│   │   └── pageX
│   ├── model.json
│   ├── particles
│   ├── sprites
│   ├── thumbnails
│   ├── videos
│   └── www
├── build.settings
├── commands
│   └── pageX
├── components
│   └── pageX
│       ├── audios
│       ├── layers
│       │    ├── layer_image.lua
│       ├── groups
│       ├── page
│       │   └── controllers
│       ├── timers
│       ├── variables
│       └──index.lua
├── config.lua
├── mediators
├── models

```

example bookFree/page1

```
.
├── assets
│   ├── images
│   │   ├── page1
│   │   │   ├── bg.png
│   │   │   ├── bg@2x.png
│   │   │   ├── bg@4x.png
│   │   │   ├── gotoBtn.png
│   │   │   ├── gotoBtn@2x.png
│   │   │   ├── gotoBtn@4x.png
│   │   │   ├── title.png
│   │   │   ├── title@2x.png
│   │   │   └── title@4x.png
│   │   └── page2
│   └── thumbnails
│       ├── page1.png
│       └── page2.png
├── commands
│   ├── page1
│   │   └── eventOne.lua
│   └── page2
├── components
│   ├── page1
│   │   ├── audios
│   │   ├── layers
│   │   │   ├── bg.lua
│   │   │   ├── gotoBtn.lua
│   │   │   ├── gotoBtn_animation.lua
│   │   │   ├── title.lua
│   │   │   └── title_animation.lua
│   │   ├── groups
│   │   ├── page
│   │   ├── times
│   │   ├── variables
│   │   └── index.lua
│   └── page2
├── main.lua
├── mediators
│   ├── page1Mediator.lua
│   └── page2Mediator.lua
├── models
    ├── page1
    │   ├── bg.json
    │   ├── events
    │   │   └── eventOne.json
    │   ├── gotoBtn.json
    │   ├── gotoBtn_animation.json
    │   ├── index.json
    │   ├── title.json
    │   └── title_animation.json
    └── page2
```