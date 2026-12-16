---
title: "Template structure"
chapter: true
weight: 40
translation: pending
translation_note: English body; Japanese pending
---

### template structure

```
├── App
    ├── contentX
        ├── assets
        │   ├── audios
        │   │   ├── short
        │   │   ├── long
        │   │   └── sync
        │   ├── images
        │   └── model.json
        ├── commands
        │   └── pageX
        ├── components
        │   ├── pageX
        │   │   ├── audios
        │       │── layers
        │       │    ├── animations
        │       │    ├── images
        │       │    ├── interactions
        │       │    ├── physics
        │       │    └── replacements
        │       ├── groups
        │       ├── page
        │       ├── timers
        │       ├── variables
        │       └── index.lua
        │
        ├── defaults
        │   ├── audio_properties.xml
        │   ├── layer_properties.xml
        │   ├── linear_anim_properties.xml
        │   └── spritesheet_properties.xml
        ├── models
            ├── assets
            │   ├── audios
            │   │   ├── short
            │   │   ├── long
            │   │   └── sync
            │   ├── index.json
            │   ├── particles
            │   ├── sprites
            │   ├── videos
            │   └── www
            ├── lproj
            └── pageX
                ├── components
                │   ├── audios
                │   ├── layers
                │   ├── groups
                │   ├── page
                │   ├── timers
                │   └── variables
                ├── commands
                ├── index.json
 ```
