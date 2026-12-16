---
title: PSD Screen Size Orientation
weight: 30
aliases:
  - "/get_started/screen_size_orientation/"
translation: pending
translation_note: English body; Japanese pending
---


## Kwik Actions .atn

  In Photoshop/book folder, you find .atn files for Photoshop Actions

  {{<img src="./img/2024-11-16-22-49-34.png" width="300" class="popup-image">}}

  {{<img src="./img/2024-04-12-15-05-38.png" width="300" class="popup-image">}}

  you can install it from Actions panel's sub menu (Hamburger icon) > Load Actions

  {{<img src="./img/2024-11-16-22-53-59.png" width="600" class="popup-image">}}

### 1024x768 to iPhone(2776x1440)

Step1. Show Safe Area 1920x1280
  - select All the layers, and expand them
Step2. Show 2776 x 1440
  - Select the background layer
  - Transform to cover the rect of 2776x1440

  {{<img src="./img/2025-08-04-13-48-00.png" width="600" class="popup-image">}}

  {{<img src="./img/2025-08-04-13-55-44.png" width="600" class="popup-image">}}


>[!TIP] Use even width/height
> images width/height should be even number, it enables to use bilinear interpolation

- [ ] TODO Images with odd width/height are automatically resized and then Kwik generates the images for smaller devices.

---

## Solar2D

## config.lua

```
width = 320,
height = 480,
scale = "letterBox"
```

- https://forums.solar2d.com/t/content-positioning/355677/11

- https://forums.solar2d.com/t/image-scaling/150116/10

  width 1080, height 1620

- https://coronalabs.com/blog/2018/08/08/understanding-content-scaling-in-corona/

- https://forums.solar2d.com/t/from-the-blog-understanding-content-scaling-in-corona/348296

  config.lua is always written assuming a portrait orientation

- https://forums.solar2d.com/t/image-scaling/150116/

  The 1.5 is a subtle change, but instead of waiting until you have a 2160 to use the 2x images, you use them starting at 1620px screens

- https://github.com/SpyricGames/Solar2D-Plugins-Public

  Screen


## build.settings

### Default Landscape

#### landscape.psd

- iPad Air 1536 x 2048

  {{<img src="./img/2023-11-24-12-03-50.png" width="300" class="popup-image">}}

    => landscape to portrait

  {{<img src="./img/2023-11-24-12-04-20.png" width="200" class="popup-image">}}

  > User can see display objects at the center only when the device is rotated to portrait mode

- iPhone X 1125x2436

  {{<img src="./img/2023-11-24-12-03-02.png" width="400" class="popup-image">}}

  => landscape to portrait

  {{<img src="./img/2023-11-24-12-09-25.png" width="200" class="popup-image">}}


    #### portrait.psd
    {{<img src="./img/2023-11-24-12-21-34.png" width="400" class="popup-image">}}

    => landscape to portrait

    {{<img src="./img/2023-11-24-12-19-44.png" width="200" class="popup-image">}}

---
### Default Portrait

#### portrait.psd


- iPad  1536 x 2048

  {{<img src="./img/2023-11-23-21-14-09.png" width="300" class="popup-image">}}

    => portrait to landscape

    {{<img src="./img/2023-11-23-21-15-17.png" width="300" class="popup-image">}}

  > > User can see the resized display objects and the black area both side



- iPhone X 1125x2436

  {{<img src="./img/2023-11-23-20-44-57.png" width="240" class="popup-image">}}

    => portrait to landscape

  {{<img src="./img/2023-11-24-12-14-51.png" width="500" class="popup-image">}}

  #### landscape.psd

  {{<img src="./img/2023-11-24-12-26-16.png" width="300" class="popup-image">}}

  => portrait to landscape

  {{<img src="./img/2023-11-24-12-17-14.png" width="600" class="popup-image">}}