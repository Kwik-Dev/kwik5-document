---
title: "AI"
chapter: true
weight: 2
translation: pending
translation_note: English body; Japanese pending
---

## [AI workflow](../ai/workflow_example)
- [ ] Dialogue Proto repository
    - [ ] linear sample
    - [ ] BTree sample
- [ ] merge ↑ to kwik
-  audio services
  -  voice overs
    - [ ]  ElevenLabs
    - [ ]  Play.ht
    - [ ]  Amazon Polly
    - [ ]  Google Wavenet
  - SFX
    - [ ] Freesound.org
    - [ ] Unity Asset Store
    - [ ] Humble Bundle SFX packs
    - [ ] Audo.ai
  - Music
    - [ ] YouTube Audio Library
    - [ ] Pixabay Music
    - [ ] AIVA
    - [ ] Soundraw
    - [ ] Mubert

- fountain script

     1. conversion to model

         ```lua
         local model = {
           name = "cabinScene",
           components = {
             layers = {
               "bg_cabin.png",
               "elara_neutral.png",
               "elara_scared.png",
               "elara_determined.png",
               "elara_happy.png",
               "lumin_seed_normal.png",
               "lumin_seed_glowing.png",
               "lumin_seed_dim.png",
               "lumin_seed_pulsing.png",
               "door_open.png",
               "door_closed.png",
               "door_broken.png",
               "chest_locked.png",
               "chest_unlocked.png",
               "chest_open.png",
               "chest_empty.png"
             },
             audios = {
               long = {},
               short = {
                 "door_rattle",
                 "door_creak",
                 "key_turn",
                 "chest_open",
                 "door_slam"
               }
             },
             groups = {},
             timers = {},
             variables = {
               "hasKey",
               "hasMagicKey",
               "chestLooted"
             },
             joints = {},
             page = {}
           },
           -- Actions only
           commands = {
             "setHasKey",
           },
         }
         ```
     2. conversion to dialogue

         ```lua
         local sceneDialogue = {
             { type = "narration", text = "You stand before an old cabin in the woods." },
             { type = "show", what = "cabin_door" },
             { type = "object_state", object = "cabin_door", state = "closed" },

             { type = "narration", text = "The door is firmly closed. You try the handle..." },
             { type = "sfx", sound = "door_rattle" },

             -- Conditional: Door opens only if player has a key (string reference)
             { type = "object_state_conditional", object = "cabin_door", state = "open", condition = "hasKey" },
             { type = "sfx", sound = "door_creak" },

             { type = "narration", text = "The door creaks open, revealing a dark interior." },
             { type = "show", what = "elara" },
             { type = "emotion", character = "elara", state = "determined" },

             { type = "narration", text = "On a dusty table, you spot the Lumin Seed." },
             { type = "show", what = "lumin_seed" },
             { type = "object_state", object = "lumin_seed", state = "glowing" },

             { type = "narration", text = "In the corner, an old chest catches your eye." },
             { type = "show", what = "chest" },
             { type = "object_state", object = "chest", state = "locked" },

             { type = "narration", text = "The chest is locked. You search for a key..." },

             -- Set flag when key is found (string reference)
             { type = "custom", action = "setHasKey" },

             { type = "sfx", sound = "key_turn" },
             { type = "object_state", object = "chest", state = "unlocked" },
             { type = "sfx", sound = "chest_open" },

             -- Conditional: chest state depends on whether it was already looted (string reference)
             { type = "object_state_conditional", object = "chest", state = "open", condition = "chestNotLooted" },

             { type = "narration", text = "The chest is empty! Someone got here first." },
             { type = "emotion", character = "elara", state = "scared" },
             { type = "object_state", object = "chest", state = "empty" },

             { type = "sfx", sound = "door_slam" },
             { type = "object_state", object = "cabin_door", state = "closed" },
             { type = "narration", text = "The door slams shut behind you! You're trapped!" },

             { type = "choice", options = {
                 "Try to force the door open",
                 "Search for another way out",
                 "Investigate the strange markings"
             }}
         }
       ```

### Spec1 - assets generation

  images/audio/videos are created by the model, the prompts for generative AI to create files are also generated from the fountain script

  - Photoshop
  - generative AI
    - firefly
    - ElevenLabs
    - nano banana/sara etc

### Spec2 - composition
  - initial states
    - App/{BOOk}/components/index.lua

        - object states are implemented as animations or can be as spritesheet
        - sfx is to play audio
        -
    - App/{BOOk}/components/{PAGE}/layers/*.lua
    - App/{BOOk}/commands/{PAGE}/*.lua

  - sceneDialog triggers animations or sprites:play() or play audio etc

### Spec3 - more interactions/animaions/replacements or physics?

   should we add a type: button to dialogue?
   ```
   { type = "object_buttone", object = "chest", action = "onTap" },
   ```

   it means index.lua 's layer have a button class

   ```
    {chest={class={"button, "animation"}}}
   ```

   each entry of dialogue can be matched to one of kwik components

   - object(image) + class(animation, button, spritesheet, physics body)

   so a class with props is a pattern?

### Spec4 narration flows as a key frame

    each narration brings new states to objects or sfx(audio) etc

    object states can be changed by an action which calls objett's class function ex animation:play(), sprites:play()

### Spec5 model.md

  ```
  create a model document that extracts all the necessary technical elements from the Fountain script for implementation purposes.
  ```

  Key Sections:

  1. Backgrounds - All scene locations needed

  2. Characters - Elara with all her emotional states and required sprite images

  3. Props/Objects - Detailed specifications for:

     - Lumin Seed (with glowing state)
     - Cabin Door (locked, open, sealed states)
     - Iron Key & Brass Key
     - Old Chest (locked, unlocked, open states)
     - Boarded Window
     - Arcane Markings

  4. Sound Effects - All SFX with file names and triggers

  5. Music/Ambience - Background audio tracks

  6. Game Flags/Variables - Boolean flags for game logic

  7. Dialogue/Voice-Over Lines - All of Elara's lines with file names and triggers

  8. Scene Flow - Step-by-step event sequence

  9. Player Choices - Three ending options with next scene references

  10. Implementation Notes - Technical suggestions for effects and transitions

  This document bridges the creative screenplay (Fountain) with the technical implementation (Lua), providing everything a developer or artist needs to build the scene while keeping the narrative separate from the technical specifications.

### Spec6 Behavior Tree

  https://github.com/0xabad/behavior_tree
  ```
  ->
  |    [Show cabin exterior]
  |    [Elara approaches]
  |    ->
  |    |    [Try cabin door]
  |    |    ?
  |    |    |    ->
  |    |    |    |    (has iron key)
  |    |    |    |    [Use iron key on door]
  |    |    |    |    [Play door creak SFX]
  |    |    |    |    [Open door]
  |    |    |    ->
  |    |    |    |    !(has iron key)
  |    |    |    |    [Play door rattle SFX]
  |    |    |    |    ?
  |    |    |    |    |    ->
  |    |    |    |    |    |    (key visible near doorstep)
  |    |    |    |    |    |    [Highlight iron key]
  |    |    |    |    |    |    [Find iron key]
  |    |    |    |    |    |    [Set has iron key]
  |    |    |    |    |    ->
  |    |    |    |    |    |    !(key visible near doorstep)
  |    |    |    |    |    |    [Search near door]
  |    |    |    |    |    |    [Reveal iron key]
  |    ->
  |    |    (is door open)
  |    |    [Transition to cabin interior]
  |    |    [Play ambient cabin music]
  |    |    [Show lumin seed glowing]
  |    |    [Elara: "The Lumin Seed... I found it."]
  |    ->
  |    |    [Show chest in corner]
  |    |    [Try chest]
  |    |    ?
  |    |    |    ->
  |    |    |    |    (has brass key)
  |    |    |    |    [Use brass key on chest]
  |    |    |    |    [Play lock click SFX]
  |    |    |    |    [Play chest creak SFX]
  |    |    |    |    [Open chest]
  |    |    |    ->
  |    |    |    |    !(has brass key)
  |    |    |    |    [Elara: "There has to be a key somewhere around here..."]
  |    |    |    |    ?
  |    |    |    |    |    ->
  |    |    |    |    |    |    (searched floorboard)
  |    |    |    |    |    |    [Highlight loose floorboard]
  |    |    |    |    |    ->
  |    |    |    |    |    |    !(searched floorboard)
  |    |    |    |    |    |    [Search room]
  |    |    |    |    |    |    [Find loose floorboard]
  |    |    |    |    |    |    [Reveal brass key]
  |    |    |    |    |    |    [Pick up brass key]
  |    |    |    |    |    |    [Set has brass key]
  |    ->
  |    |    (is chest open)
  |    |    [Reveal empty chest]
  |    |    [Elara change to shocked state]
  |    |    [Elara: "No... it can't be!"]
  |    |    [Elara: "Someone got here first."]
  |    ->
  |    |    [Play door slam SFX]
  |    |    [Door slams shut]
  |    |    [Seal door]
  |    |    [Set is trapped]
  |    |    [Screen shake effect]
  |    |    [Play tension music]
  |    |    [Elara change to panicking state]
  |    |    [Elara: "What?! No!"]
  |    ->
  |    |    [Elara tries door]
  |    |    [Door won't open]
  |    |    [Elara surveys room]
  |    |    ?
  |    |    |    ->
  |    |    |    |    (player choice force door)
  |    |    |    |    [Focus on cabin door]
  |    |    |    |    [Present choice: "Try to force the door open"]
  |    |    |    |    [Go to force door scene]
  |    |    |    ->
  |    |    |    |    (player choice window)
  |    |    |    |    [Focus on boarded window]
  |    |    |    |    [Present choice: "Search for another way out"]
  |    |    |    |    [Go to window escape scene]
  |    |    |    ->
  |    |    |    |    (player choice markings)
  |    |    |    |    [Focus on arcane markings]
  |    |    |    |    [Present choice: "Investigate the strange markings"]
  |    |    |    |    [Go to arcane markings scene]
  ```

  {{<img src="./img/2025-10-10-21-17-36.png" width="1600" class="popup-image">}}

---

## Creating assets

https://deepai.org/api-docs

## Adobe

[PS generative fill](https://twitter.com/nathanlands/status/1662881442651869184?s=61&t=r6W7iMMxbzPz9msRokTL2A)

[Express Add On](https://blog.developer.adobe.com/adobe-express-introduces-add-ons-for-developers-24ca166a5614) ⭐️

https://firefly.adobe.com/

Pr
- https://creativecloud.adobe.com/cc/discover/article/convert-speech-to-text?locale=en

Podcast

- https://podcast.adobe.com/ ⭐️

----
## Audio

Misc
- Podcast talk

  https://wavve.co/ ⭐️

- audacity 47% audition 33.3

  https://twitter.com/MomochiYorozu/status/1660251437644017664?t=QD6pQBMi5VPy_-Ik0JYhiw&s=19

Text to audio
- https://huggingface.co/spaces/haoheliu/audioldm-text-to-audio-generation
- https://text-to-audio.github.io/
- https://github.com/suno-ai/bark

    https://www.suno.ai/

  - https://huggingface.co/spaces/suno/bark
  - https://kurokumasoft.com/2023/06/06/bark-ai/

Free Sound Effects
- https://soundbible.com/ ⭐️

Adobe Audition
- https://helpx.adobe.com/audition/using/text-to-speeech.html
- https://www.adobe.com/products/audition/offers/AdobeAuditionDLCSFX.html

How to organize

- https://producer.musicradiocreative.com/how-to-best-organize-your-sound-effects-music-in-adobe-audition/

- https://blog.prosoundeffects.com/how-to-find-the-right-sound-effects

- https://blog.prosoundeffects.com/how-to-use-sound-effects
  - prosoundeffects.com
  - SoundQ software  ⭐️

Whisper

- https://community.openai.com/t/whisper-api-a-timecodes-b-how-good-is-open-source-vs-api/163882/5

- https://github.com/m-bain/whisperX

    >https://huggingface.co/spaces/openai/whisper/discussions/71


---
## Video

[RunwayML Gen2](https://runwayml.com/) ⭐️
- https://generativeai.pub/gen-1-an-amazing-new-generative-ai-video-technology-bb776f5fe8cc
- https://thebridge.jp/2023/06/runway-triples-valuation-in-150-days
  - https://techcrunch.com/2023/06/09/runways-gen-2-shows-the-limitations-of-todays-text-to-video-tech/

---
## Stable Diffusion
- https://chmod774.com/draw-things-stable-diffusion/

- [Photoshopの画像生成AIがすごい　ついに商用利用もスタートへ](https://ascii.jp/elem/000/004/140/4140454/2/)

    人物を切り抜いて、背景だけを生成させた場合は、AdobeFireflyの方が圧倒的に自然

- https://k-tai.watch.impress.co.jp/docs/column/stapa/1497045.html

  - 「DiffusionBee」　Macで手軽にStable Diffusion
  - DreamStudio SD開発元であるStability AIが提供するAI画像生成サービス

Automatic1111

- [【超初心者向け】Stable Diffusionのインストール方法（Automatic1111）](https://blogcake.net/stable-diffusion-automatic1111/)

- https://ascii.jp/elem/000/004/142/4142488/

    Linuxの場合、16GBのVRAMを搭載した互換性のあるAMD製グラフィックボード

[DreamStudio](https://github.com/Stability-AI/StableStudio/blob/main/packages/stablestudio-plugin/README.md)

  - [Stability for Photoshop](https://platform.stability.ai/docs/integrations/photoshop)
  - [Price](https://platform.stability.ai/docs/getting-started/credits-and-billing)


- [LoRA](https://stable-diffusion-art.com/lora/)
  - https://huggingface.co/blog/lora

    Low-Rank Adaptation of Large Language Models

    https://freeblog-video.com/stable-diffusion_lora/

- Eagle

    https://eagle.cool/

    https://github.com/bbc-mc/sdweb-eagle-pnginfo/blob/master/README.ja.md

### ControlNet

https://github.com/Mikubill/sd-webui-controlnet

- [ControlNetのScribbleでキャラデザ](https://twitter.com/TDS_95514874/status/1664385833754038272?t=S06hW7-1FgLVgf4cDvEFww&s=19)

- [輪郭やポーズから思い通りの絵](https://www.ultra-noob.com/blog/2023/14/)

- [ラフ画から詳細な線画、カラーイラスト画像](https://www.ipentec.com/document/software-stable-diffusion-create-detail-image-rough-image)

### Cloud Providers

- https://softwarekeep.com/help-center/best-cloud-provider-for-stable-diffusion

  - Google Colab Pro
  - RunPod
  - Vast.ai
  - RunDiffusion
  - AWS

- [画像生成モデルを使ったゲーム - vast.ai](https://hackmd.io/@mt-caret/SkiVsWNfs)

- https://www.reddit.com/r/StableDiffusion/comments/13i7yel/anyone_with_experience_running_sd_on_colab_runpod/

- https://www.reddit.com/r/StableDiffusion/comments/xl8lsn/best_way_cheapest_way_to_run_stable_diffusion_in/

  - https://pencilcase.ai/

    ONE PAYMENT FOR 24 HOURS

- [Azure HPC VMでStable Diffusionする](https://rio.st/2023/03/05/azure-hpc-vm%E3%81%A7stable-diffusion%E3%81%99%E3%82%8B%E3%81%A8%E9%80%9F%E3%81%84%E3%81%AE%E3%81%8B%EF%BC%9F%EF%BC%88%E7%B5%90%E8%AB%96%EF%BC%9A%E3%81%99%E3%81%92%E3%81%88%E9%80%9F%E3%81%8B%E3%81%A3/)

  - 200円/時間ぐらい
  - Mac Studioで描かせると、7分55秒 Azure VMだと 16秒

## Machine Specs

- [画像生成AIに2度目の革命を起こした「ControlNet」](https://ascii.jp/elem/000/004/137/4137393/4/)

  - 512x768ドットをアップスケールして2倍の1024x1536ドットで出力する場合、
  - 1枚当たりの生成時間は、以前「画像生成AI 速いマシンは世界が違う」で紹介した
  - DAIVのNVIDIA GeForce RTX4090（VRAM 24GB）搭載機で1分22秒。VRAMの使用率は約65%

- https://zenn.dev/karaage0703/articles/bf86fe4946417b

    - CPU	Intel Core i 7
    - メモリ	32GB
    - GPU	NVIDIA RTX3060(12GB)
    - WindowsでもNVIDIA Dockerを入れたら動きました

- [Stable Diffusionなどの画像生成AI、84,800円（税込）のMac miniがコスパ最強](https://ai-matome.jp/geforce%E3%81%AB%E6%BF%80%E9%9C%87%E3%80%81stable-diffusion%E3%81%AA%E3%81%A9%E3%81%AE%E7%94%BB%E5%83%8F%E7%94%9F%E6%88%90ai%E3%80%8184800%E5%86%86%EF%BC%88%E7%A8%8E%E8%BE%BC%EF%BC%89%E3%81%AEmac-mi-2/)

  - 内蔵GPUで爆速動作するよ
  - アップルが公式移植している
  - 当然ながらGeForce RTX 4090なんかと比べれば劇遅だけど、コスパと消費電力では圧倒している。

    mac mini16GBでautomatic1111動かして512x512の画像で１枚40秒

    現状3060のほうが断然速いよ　RTX3060で4秒なので約10倍


- https://note.com/nice_ixia735/n/nc623d9583357
  - M2 Macbook Pro 14inc
  - だいたい１分弱で画像が生成

- [AMDのRadeon系GPU搭載のゲーミングミニPCでAIイラストが生成できる](https://jyounetsu.site/2023/06/08/%E3%80%90%E3%83%9F%E3%83%8Bpc%E3%80%91amd%E3%81%AEradeon%E7%B3%BBgpu%E6%90%AD%E8%BC%89%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%9F%E3%83%B3%E3%82%B0%E3%83%9F%E3%83%8Bpc%E3%81%A7ai%E3%82%A4%E3%83%A9%E3%82%B9/)

  - Radeon系GPU 約10万円 ゲーミングミニPCの「HX80G」
  - 約24秒

- [ASUS Zenbook Pro 14 OLED](https://thehikaku.net/pc/asus/23Zenbook-Pro-14-OLED.html)

  10枚のイラスト生成にかかった時間は148秒

- [タブレットPCをパワーアップ──最強の外付けGPUユニット「ROG XG Mobile GC33Y」を試す](https://news.infoseek.co.jp/article/itmedia_pcuser_20230608111/?p=4)
  - [ROG Flow Z13](https://kakaku.com/item/K0001521539/)
  - [ROG XG Mobile](https://kakaku.com/item/K0001524012/)


- [Jetson AGX Orin](https://www.switch-science.com/products/8093)

  - https://forums.developer.nvidia.com/t/stable-diffusion-on-jetson-agx-orin-and-xavier/229800
