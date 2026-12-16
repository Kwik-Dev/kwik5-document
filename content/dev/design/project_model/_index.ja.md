---
title: "Kwik Project Model"
chapter: true
weight: 10
translation: pending
translation_note: English body; Japanese pending
---

## Project Model

test/base-proj/

- Photoshop/bookshop

  ```
  ├── bookFree
  │   ├── page1.psd
  │   ├── page2.psd
  ├── bookOne
      ├── page1.psd
      └── page2.psd
  ```
- Solar2D

> TODO add a layer group

```
.
├── AndroidResources
├── App
│   ├── bookFree
│       ├── assets
│       │   ├── images
│       │   │   ├── page1
│       │   │   │   ├── bg.png
│       │   │   │   ├── bg@2x.png
│       │   │   │   ├── bg@4x.png
│       │   │   │   ├── gotoBtn.png
│       │   │   │   ├── gotoBtn@2x.png
│       │   │   │   ├── gotoBtn@4x.png
│       │   │   │   ├── title.png
│       │   │   │   ├── title@2x.png
│       │   │   │   └── title@4x.png
│       │   │   ├── page2
│       │   └── thumbnails
│       ├── commands
│       │   ├── page1
│       │   │   ├── eventOne.lua
│       │   │   └── eventTwo.lua
│       │   └── page2
│       ├── components
│       │   ├── page1
│       │   │   ├── audios
│       |   |   ├── layers
│       |   |   │   ├── bg.lua
│       |   |   │   ├── gotoBtn.lua
│       |   |   │   ├── gotoBtn_animation.lua
│       |   |   │   ├── index.lua
│       |   |   │   ├── title.lua
│       |   |   │   └── title_animation.lua
│       │   │   ├── groups
│       │   │   ├── page
│       │   │   ├── times
│       │   │   └── variables
│       |   ├── page2
│       │   └── index.lua
│       ├── models
│           ├── page1
│           │   ├── audios
│           │   ├── layers
│           │   ├── groups
│           │   ├── page
│           │   ├── times
│           │   ├── variables
│           │   ├── bg.json
│           │   ├── commands
│           │   │   └── eventOne.json
│           │   ├── gotoBtn.json
│           │   ├── gotoBtn_animation.json
│           │   ├── index.json
│           │   ├── title.json
│           │   └── title_animation.json
│           └── page2
│  
├── Images.xcassets
├── LaunchScreen.storyboardc
├── assets
├── build.settings
├── commands
│   ├── app
│   ├── common
│   │   └── myEvent.lua
│   └── kwik
├── components
│   ├── bookstore
│   ├── common
│   │   ├── bookstoreNavigation.lua
│   │   ├── index.lua
│   │   ├── keyboardNavigation.lua
│   │   ├── myComponent.lua
│   │   └── thumbnailNavigation.lua
│   ├── editor
│   └── kwik
├── config.lua
├── controller
├── en.lproj
├── extlib
├── lib
├── mySplashScreen.png
└── main.lua

```

