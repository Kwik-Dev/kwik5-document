---
title: Multi-lingual sample
weight: 30
---

- [ ] Fix to retrive font name to kwik editor's textProps

## Page2

### Photoshop
{{<img src="./img/icons/setLangColor_over.png" width="48">}}

Before using multi-Language feature in kwik editor, it is necessary for kwik exporter in Photoshop publishes images for each langauge.

1. create  a layer group, and create layers nameed with languiage codes
2. select a layer group and use kwik exporter: Layer Groups > Unmerge

For example, lingualSample/page2.psd has four layer groups:father, flyOver, fly and which. All of them have "en", "jp", "sp" and "pt" layer


   {{<img src="./img/2025-02-27-11-14-48.png" width="1600">}}


   {{<img src="./img/2025-02-27-11-18-53.png" width="800">}}

### Asset files for sync audio and text

When you publish, page2.psd with kwik exporter, you can get contents of text layers from Photoshop in the following lua files. You can extract them manually by copy&paste to another applications like text2 speech service

- App/lingualSample/components/page2/layers/father/en.lua
- App/lingualSample/components/page2/layers/father/ja.lua
- App/lingualSample/components/page2/layers/father/sp.lua
- App/lingualSample/components/page2/layers/father/pt.lua

  ```lua
  local layerProps = {
    blendMode = "normal",
    height    =  530 - 454,
    width     = 1046 - 495 ,
    kind      = text,
    name      = "father/en",
    type      = "png",
    x         = 1046 + (495 -1046)/2,
    y         = 454 + (530 - 454)/2,
    alpha     = 100/100,
    infinity = {
    },
    -- text properties
    contents =  "My father is nice!",  <============= Here!
    font =  "MyriadPro-Regular",
    fontSize =  80,
    alignment =  "left",
    color    =  { 255, 255, 255, 1 },
    orientation = "horizontal",
  }
  ```

- Create .mp3 and .txt of time codes, and put thme into App/lingalSample/assets/audios/sync folder

  > use 3rd parties tools or AI to create audio(mp3, wav etc) or timecodes, and put them into App/{book}/assets/audios folder

  you can find some tools like text2audio services on web, Audacity are available to create .mp3 or time codes text

  - [Audacity](../get_started/tools/audacity.md)

    record a narration of a storyteller, and then put a recorded audio file into Audacity, then manually create time codes.

  - [Fountain script > eSpeak NG](../reference/ai/audio/espeak-ng.md)

    from a fountain script, lib/timecodes.lua calcurates timecodes. eSpeak NG is a compact open source software text-to-speech synthesizer

  - [Online services](../reference/ai/audio/_index.md)

    - https://elevenlabs.io/text-to-speech

    - https://ttsmaker.com/#google_vignette



    {{<img src="./img/2025-02-27-16-37-49.png" width="400" class="popup-image">}}

----

### Kwik Editor in Solar2D
#### language

In kwik editor, select **fathe**r layer then click Language icon

- langClassDeleget: true

  if you set it false, you can assign each layer in a layer group, different animation or buttons etc. If true, you can set a class to the 1-st children of layer group, and then kwik appilies the class to the rest of chidlren.

  {{<img src="./img/2025-02-27-11-20-59.png" width="600">}}

Save it. And only the layer according to the language code (default is set in main.lua) is displayed in the simulator.

  {{<img src="./img/2025-02-27-11-24-56.png" width="600">}}

Set the rest of witch, fly and flyOver **langauge** class of kwik as same as father layer. Then it looks like this


{{<img src="./img/2025-02-27-12-23-02.png" width="600">}}

#### main.lua

Set the language property as "en", this is default langauge and if langClassDelegete is used, the class(components like animation, button ..) is delegated from the class set to the default layer.

```lua
require("controller.index").bootstrap{
  name="lingualSample",
  editing = true,
  goPage = "page2",
  language = "en", -- empty string "" is for a single language project
  position = {x=0, y=0},
  common = common} -- scenes.index

```

For example, the animation set to  **witch > en** will be applied to witch > jp, sp and et as well


{{<img src="./img/2025-02-27-12-27-45.png" width="1600">}}


A short demo in Youtube

 [{{<img src="./img/2025-02-27-12-29-29.png" width="600">}}](https://www.youtube.com/watch?v=yVGF3s3GTn0)