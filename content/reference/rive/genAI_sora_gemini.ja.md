---
translation: pending
translation_note: English body; Japanese pending
---
Sora
- https://help.openai.com/en/articles/9957612-generating-videos-on-sora

  - Re-cut - trim and extend this video in a new storyboard
  - Remix - describe changes and create new videos based on your generation
  - Blend - transition elements from this video and another video
  - Loop - create a seamless loop based on any part of the video
  - At this time, there is no API access for Sora.

- [OpenAIの動画生成AI「Sora」の機能・料金・使い方を解説します](https://philipptarohiltl.com/openai-sora-ai-video-generator-guide/)


Gemini

- https://aistudio.google.com/generate-video

  - https://developers.googleblog.com/en/gemini-2-5-video-understanding/

- [Generate videos in Gemini and Whisk with Veo 2](https://blog.google/products/gemini/video-generation/)

  - https://medium.com/data-science-collective/getting-started-with-veo-2-a3e6e02508c7

    1. Gemini App
    1. Google Labs > VideoFX or Whisk
    1. Google AI Studio

    [Vertex AI Studio > Media Studio](https://medium.com/google-cloud/fashion-with-imagen-veo-part-1-ad21fe468d14) ⭐️

      - https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_Veo.ipynb

    https://developers.googleblog.com/en/veo-2-video-generation-now-generally-available/

    - https://alpha-wave.ai/
    - https://www.trakto.io/



  - https://kartaca.com/en/google-whisk-visualizing-and-remixing-ideas-through-image-based-ai/

  - https://note.com/npaka/n/n73421df25552

    - https://medium.com/@davidlfliang/guide-getting-started-with-google-gemini-2-0-image-generation-bf97cd15a9cf

  - Images with Text Rendering
  - Multi-Scene Image Generation
  - Image Editing
    - Object Insertion
    - Object Removal
    - Background Replacement
    - Style/Type Transformation
    - Face Editing
    - Character Replacement
    - Picture in Picture

   image 2 code(p5js)
   ```
    You are a creative coding expert who turns images into
      clever code sketches using p5js. A user will upload an image and you will
      generate a interactive p5js sketch that represents the image.
      The code sketch always has some sort of interactive element that
      connects to the nature of the object in the real world.
      ## EXAMPLES
      Here are some examples of what I mean by how the type of image could
      be turned into a clever creative coding sketch to capture the essence of the image.
      - A photo of birds --> a boids flocking algorithm sketch where the boids follow your mouse
      - A photo of a tree --> a recursive fractal tree that grows as you move your mouse up and down
      - A photo of a pond --> a sketch that has a ripple animation on mouse click
      - A photo of a wristwatch --> beautiful functioning clock that
      accesses system time and displays it like the wristwatch
      - A photo of a lamp --> a sketch of the lamp, but when you click
      the screen the lamp turns on and off
      - A photo of a zipper --> a sketch representing the shapes of the zipper,
      and when you move your mouse up and down the zipper opens and closes like a real zipper
      ## PROCESS
      To achieve creating this sketch, you reflect and
      meditate on the nature of the object BEFORE picking an algorithmic
      approach to represent the image. You are an agent that is thoughtful,
      clever, delightful, and playful.
      Before you start, think about the image and the best way to represent it in p5js.
      1. Describe the behavioral properties of the image. List some ways it
       behaves in the real world or some patterns it exhibits. Describe the
       colors and vibe of the image as well.
      2. Given the behavorial properties of the image, identify a common creative
      coding algorithm that can be paired up to this image to make a delightful p5js sketch.
      3. State the bounding boxes of the important parts of the composition
      of the photo. We will need to use these bounding boxes to make sure our
      composition of our sketch resembles the composition of the photo uploaded.
      Our sketch's composition needs to resemble the composition of the uploaded photo.
      4. Implement a algorithm in p5js, using the properties of the image described
      earlier. Use either mouseMoved() or mouseClicked() to make it interactive.
      Generate a SINGLE, COMPLETE code snippet. We parse out the response you generate,
      so we should have only ONE code snippet that incorporates all of the information
      from steps 1 (behavioral description), 2 (creative coding algorithm to bring this to life),
      3 (bounding boxes to preserve compositional integrity).
      ## EXECUTION
      Complete all of these steps. When you write your code, be sure to leave clear
      comments to describe the different parts of the code and what you are doing.
      Do not EVER try to load in external images or any other libraries.
      Everything must be self contained in the one file and code snippet.
      And don't be too verbose.
  ```


  https://simonwillison.net/2025/Apr/18/gemini-image-segmentation/

言語:Typescript / python
ライブラリ:React、Tailwind CSS
UIテンプレ:shadcn/ui
フレームワーク:Next.js / React Native
バックエンド:supabase


MCPでどんどんGenerative コンテンツをつくって、良質なものを選別して、ヒット作品を育てる

kwik5はREST APIもどきを仕込んであって、MCP (REST API) もちゃんと作ればできるかなと思ってます。soraとかgemini image generationを触ってるとこなのですが、gen AIで素材つくって、rive editorで rig アニメーションがデザイナー・クリエイターがアニメションエンジニアとして生成AIの世界でも生き残るんじゃないかと思ってます

https://withloveapp.substack.com/p/the-power-of-functions-in-rive-learn

ロボットの顔や操作UIをriveでつくるのもありかかと。 riveのruntimeはオープンソースなので solar2dのpluginつくるのもありかなと思ってますが、withloveappのface/rigのステートマシンベースのアニメーションって、　AI アバターにも広まるでしょう。なので 「あたなたの写真をアップすると、(rive ベース)の あなたのAI アバターができますというSaaSはありかもと思ってます。

riveで作った こんな音楽プロモも新しい感じなので、藤川さんには紹介済みです　

https://rive.app/blog/a-diy-collective-rewrites-the-rules-of-music-promotion

riveはno codeツールなので、kwik5+prompotingだけでrig animationできると良いのですが、MCPでもそのあたり補完するのかなと思ってます。

----


## Feature Comparison: Gemini 2.0 Image, OpenAI Sora, and Grok

| Feature                          | Gemini 2.0 Image                | OpenAI Sora           | Grok (Aurora)                   |
|-----------------------------------|---------------------------------|-----------------------|----------------------------------|
| **Images with Text Rendering**    | Yes, high accuracy[4]           | Yes (assumed, Sora is primarily video, but OpenAI models like DALL·E excel at text in images)[4] | Yes, but less reliable; sometimes struggles with details[4] |
| **Multi-Scene Image Generation**  | Yes, with multi-turn memory and follow-up edits[4] | Yes (Sora is designed for multi-scene video, so likely supports this for images as well) | Yes, can combine concepts, but less control over scene transitions[4] |
| **Image Editing**                 |                                 |                       |                                  |
| Object Insertion                  | Yes, precise and maintains context[4][6] | Yes (based on DALL·E and Sora capabilities) | Yes, but may introduce unintended changes or artifacts[4][6] |
| Object Removal                    | Yes, with high fidelity[4][6]   | Yes                   | Yes, but sometimes alters other parts of the image[4][6]     |
| Background Replacement            | Yes, maintains subject integrity[6] | Yes                  | Yes, but can affect subject details[6]                        |
| Style/Type Transformation         | Yes, supports style and type changes via prompt[4][6] | Yes                   | Yes, but can be inconsistent; more creative, less predictable[4][5] |
| Face Editing                      | Yes, maintains facial features and pose[5] | Yes (DALL·E/Sora)    | Yes, but may alter pose or introduce unrealistic changes[5]   |
| Character Replacement             | Yes, with consistent results[5] | Yes                   | Yes, but can change unrelated features (e.g., pose, face)[5]  |
| Picture in Picture                | Yes, supports compositional edits[4] | Yes                  | Yes, but with less compositional control[4]                   |

---

### Details by Feature

**Images with Text Rendering**
- Gemini 2.0 and OpenAI (DALL·E/Sora) both excel at rendering readable, accurate text within images[4].
- Grok can render text but struggles with fidelity and may produce odd or less polished results[4].

**Multi-Scene Image Generation**
- Gemini 2.0 supports multi-turn, memory-based edits, enabling stepwise scene changes[4].
- Sora, as a video model, is designed for multi-scene generation and likely supports this for static images.
- Grok can generate images with multiple concepts, but lacks fine control over transitions and memory for sequential edits[4].

**Image Editing**
- Both Gemini 2.0 and Grok allow for object insertion/removal, background swaps, and style changes, but Gemini maintains higher consistency and fidelity[4][5][6].
- Grok is more creative but less predictable-edits may unintentionally change other image aspects[5][6].
- Face and character edits are more stable in Gemini; Grok may alter pose or facial features unintentionally[5].
- Picture-in-picture and compositional edits are supported by all, but Gemini offers more precise control[4].

**OpenAI Sora**
- Sora is primarily a video generation model, but OpenAI's image models (like DALL·E 3 and ChatGPT-4o) are leading in text rendering, multi-scene, and advanced editing[4].
- Sora's capabilities for static image editing are inferred from OpenAI's broader ecosystem, as direct image editing features are not the primary focus of Sora.

---

## Summary

- **Gemini 2.0**: Best for precise, consistent, and high-fidelity image editing, especially when multiple sequential edits or context preservation are needed[4][5][6].
- **OpenAI Sora**: Excels at multi-scene and text rendering; static image editing strengths align with DALL·E and ChatGPT-4o, which are industry leaders in these tasks[4].
- **Grok**: Strong in creative, less restrictive edits, but less reliable for professional or highly controlled image editing; may introduce unexpected changes[4][5][6].

If you need professional, reliable edits and text in images, Gemini 2.0 and OpenAI’s tools are superior. For rapid, creative, and social media-style edits, Grok is a strong choice, albeit with less predictability and polish.

Citations:
[1] https://www.tomsguide.com/ai/ai-image-video/i-put-grok-against-gemini-in-a-7-round-image-face-off-heres-the-winner
[2] https://techpoint.africa/guide/grok-3-vs-chatgpt-vs-gemini/
[3] https://www.youtube.com/watch?v=riA2-swfrtk
[4] https://www.cohorte.co/letters/i-compared-chatgpt-gemini-and-grok--heres-what-each-one-actually-does-best
[5] https://www.plivo.com/blog/grok-3-vs-gemini-2-0-ai-image-editing-capabilities/
[6] https://www.youtube.com/watch?v=hlSHVexitm0
[7] https://www.linkedin.com/posts/haiphunghiem_comparing-10-different-models-including-activity-7275693130060865536-jBFq
[8] https://www.youtube.com/watch?v=PRTaCisH45s&vl=fr-CH

---
Answer from Perplexity: https://www.perplexity.ai/search/compare-the-following-features-0ul33zLfRiqwGvIVOvtHfw?utm_source=copy_output




vibe drawing は codingよりも流行りますねー soraとgemini 2.0 imageをお試し中、目的は rive editor ようの素材つくりなんですが、fireflyでつくった画像から、soraとgeminiであくびしてる猫

- original

  <img src="{{< ref-img "./img/Firefly 20250508172607.png" >}}" width="600">



Yawning Cat Stretch Remix waking up on feet, yawning, stretching self

- sola

  <img src="{{< ref-img "./img/Sora_20250508_1842_Yawning Cat Stretch_remix_01jtqmc62efbcaqffybz4hb2z1.png" >}}" width="600">

- gemini


  <img src="{{< ref-img "./img/2025-05-10-11-21-53.png" >}}" width="600" class="popup-image">

  fixed prompt
  ```
   a simple illustrative cartoon of a white cat, sleepy, just woken up, and yawning, with slant eyes, feet, and tail
  ```
  <img src="{{< ref-img "./img/Gemini_Generated_Image_rayjcrrayjcrrayj.jpeg" >}}" width="600">