---
title: (TODO) Video
weight: 50
translation: pending
translation_note: English body; Japanese pending
---

how to get a video file


- [x] bug main.lua from kwik exporter
- [ ] bug 'App.LULU.assets.model' not found:
- [ ] bug  assets are not displayed for selecting another book
- [x] kwik editor portrait in installer shell
- [x] bug url is empty when selecting a video from asset table
    - [ ] model.properties.filename = "sprites/"..asset.name
- [ ] bug save.lua:69: bad argument #1 to 'pairs' (table expected, got nil)
- [x] bug select action for button onTap not working?
- [x] bug? create button default is touch?

## 1. Generative Process

- input: images, text for prompts to LLM
- output: generated .png/.mp4 files

### Original

  {{IMG}}

### Sora - head orientation

```
Change the girl's head orientation so she is looking straight at the camera. Her eyes should look directly forward with a soft, gentle expression, maintaining the orginal hat and face.
```

  {{IMG}}



### Photoshop natural filter super zoom

  {{IMG}}


### Photoshop generative expand & inpainting

```
full body shot of a 19 centrtury europian red long dressed chidlren
```

generative expand and in painting with "Long sleeves"

  {{IMG}}


"Long sleeves with a white globe"

  {{IMG}}


### Replicate framepack

```
A white ball is shining brightly and a girl smile with surprise
```

  {{IMG}}


### Final Selection for  Kwik5 Demo

  {{IMG}}


```
A girl pets her kitten
```

  {{IMG}}


----

## 2. Level Design Process in Photoshop - Kwik Exporter

  - input: .psd files
  - output: .png and .lua files for Solar2D


  {{IMG}}


### Layout

  - safearea (1920x1280)  iPhoneX 2776x1440
  - cat layer

  {{IMG}}


### Kwik Exporter

  {{IMG}}


## 3. Code in Solar2D simulator - Kwik editor

  - input:  .lua, .png, .mp3, .mp4 etc
  - output: iOS/Android app

  {{IMG}}

----

Appendix

- [Creative Cloud for individual plans](https://helpx.adobe.com/firefly/get-set-up/learn-the-basics/generative-credits-faq.html#monthly-generative-credits)



  - Creative Cloud Single App => Standard 500 credits/mo

    https://www.adobe.com/products/firefly/plans.html

- Replicate > framepack default 3 seconds,  $0.42 to run on Replicate

  https://replicate.com/zsxkib/framepack?prediction=v82r69jz35rj20cqrf2ac0y37g

  37 + 38 = 75 seconds (about 1 minute and 15 seconds) to complete both sections.

  > As of now, Replicate.com's public models do not support inpainting with a reference image as the fill source.

----

https://replicate.com/zsxkib/mimic-motion?prediction=6awct52449rj60cqx4cak9tarw