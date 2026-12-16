---
translation: machine
translated_model: gemma4:26b-mlx
source_hash: cbea6109e1b08382
translated_at: "2026-12-16"
---
Sora
- https://help.openai.com/en/articles/9957612-generating-videos-on-sora

  - Re-cut - 新しいストーリーボードでこのビデオをトリミングまたは延長します - Remix - 生成された内容に基づいて変更内容を記述し、新しいビデオを作成します - Blend - このビデオと別のビデオの要素をブレンド（遷移）させます - Loop - ビデオの任意の箇所からシームレスなループを作成します - 現在、SoraへのAPIアクセスは提供されていません。

- [OpenAIの動画生成AI「Sora」の機能・料金・使い方を解説します](https://philipptarohiltl.com/openai-sora-ai-video-generator-guide/)


Gemini

- https://aistudio.google.com/generate-video

  - https://developers.googleblog.com/en/gemini-2-5-video-understanding/

- [Veo 2 を使用して Gemini と Whisk で動画を生成する](https://blog.google/products/gemini/video-generation/)

  - https://medium.com/data-science-collective/getting-started-with-veo-2-a3e6e02508c7

    1. Gemini アプリ
    1. Google Labs > VideoFX または Whisk
    1. Google AI Studio

    [Vertex AI Studio > Media Studio](https://medium.com/google-cloud/fashion-with-imagen-veo-part-1-ad21fe468d14) ⭐️

      - https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_Veo.ipynb

    https://developers.googleblog.com/en/veo-2-video-generation-now-generally-available/

    - https://alpha-wave.ai/
    - https://www.trakto.io/



  - https://kartaca.com/en/google-whisk-visualizing-and-remixing-ideas-through-image-based-ai/

  - https://note.com/npaka/n/n73421df25552

    - https://medium.com/@davidlfliang/guide-getting-started-with-google-gemini-2-0-image-generation-bf97cd15a9cf

  - テキスト描画機能付き画像生成 - マルチシーン画像生成 - 画像編集
    - オブジェクトの挿入
    - オブジェクト削除
    - 背景の置換
    - スタイル・タイプ変換
    - 顔の編集
    - キャラクターの置換
    - ピクチャー・イン・ピクチャー

画像をコード（p5js）に変換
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

言語: TypeScript / Python ライブラリ: React, Tailwind CSS UIテンプレート: shadcn/ui フレームワーク: Next.js / React Native バックエンド: Supabase


MCPで次々とジェネレーティブコンテンツを生成し、その中から良質なものを厳選して、ヒット作へと育て上げます。

kwik5には擬似的なREST APIが組み込まれているため、MCP (REST API) を適切に構築すれば実現可能ではないかと考えています。現在はSoraやGeminiの画像生成などを扱っていますが、生成AIで素材を作り、Riveエディタでリグ・アニメーションを作成することで、デザイナーやクリエイターがアニメーションエンジニアとして生成AIの世界でも生き残っていけるのではないかと感じています。

https://withloveapp.substack.com/p/the-power-of-functions-in-rive-learn

Riveを使ってロボットの顔や操作UIを作成するのも一つの手です。Riveのruntimeはオープンソースなので、Solar2D用のpluginを作成するのも面白いかもしれません。withloveappのface/rigのようなステートマシンベースのアニメーションは、今後AIアバターの分野でも普及していくでしょう。そのため、「写真をアップロードするだけで、（Riveベースの）自分専用のAIアバターが作成できる」といったSaaSには、大きな可能性があると考えています。

Riveで作成されたこのような音楽プロモーションも新しいスタイルですので、すでに藤川さんには紹介済みです。

https://rive.app/blog/a-diy-collective-rewrites-the-rules-of-music-promotion

Riveはノーコードツールなので、Kwik 5とプロンプトだけでリグアニメーションができるようになると理想的ですが、MCPによってそのあたりの機能が補完されることを期待しています。

----


## 機能比較：Gemini 2.0 Image、OpenAI Sora、およびGrok

| 機能 | Gemini 2.0 Image | OpenAI Sora | Grok (Aurora) |
|-----------------------------------|---------------------------------|-----------------------|----------------------------------|
| **テキスト描画を含む画像** | はい、高い精度[4]を実現しています | はい（Soraは主に動画を対象としていますが、DALL·EのようなOpenAIのモデルは画像内のテキスト生成に優れています）[4] | はい、ただし信頼性は低く、細部の描写に苦戦することがあります[4] |
| **マルチシーン画像生成** | はい、マルチターンメモリとフォローアップ編集[4]に対応しています。 | はい（Soraはマルチシーンのビデオ向けに設計されているため、画像についても同様にサポートされている可能性が高いです） | コンセプトを組み合わせることは可能ですが、シーンのトランジションの制御は制限されます[4] |
| **画像編集** |  |  |  |
| オブジェクトの挿入 | はい、正確かつ文脈を維持します[4][6] | はい（DALL·EおよびSoraの機能に基づいています） | はい。ただし、意図しない変更やアーティファクトが発生する可能性があります[4][6] |
| オブジェクト削除 | はい、高い忠実度で[4][6] | はい | はい、ただし、時として画像内の他の部分まで変化させてしまうことがあります[4][6] |
| 背景の置換 | はい、被写体の整合性を維持します[6] | はい | はい、ただし被写体の細部に影響を与える可能性があります[6] |
| スタイル・タイプ変換 | はい、プロンプトによるスタイルやタイプの変更に対応しています[4][6] | はい | はい、ただし一貫性に欠ける場合があり、より独創的で予測不可能なものになります[4][5] |
| 顔の編集 | はい、顔の特徴やポーズを維持します[5] | はい (DALL·E/Sora) | はい、ただしポーズが変わったり、不自然な変化が生じたりする可能性があります[5] |
| キャラクターの置換 | はい、一貫した結果が得られます[5] | はい | はい。ただし、無関係な機能（ポーズや顔など）が変化してしまう可能性があります[5] |
| ピクチャー・イン・ピクチャー | はい、コンポジション編集[4]に対応しています。 | はい | はい、ただし構図のコントロール機能は少なくなります[4] |

---

### 機能別の詳細

**テキスト描画を含む画像**
- Gemini 2.0とOpenAI (DALL·E/Sora)は、どちらも画像内に読みやすく正確なテキストを描画することに長けています[4]。
- Grokはテキストを描画できますが、忠実性に欠けることがあり、不自然だったり洗練されていない結果が出力されたりする可能性があります[4]。

**マルチシーン画像生成**
- Gemini 2.0はマルチターンおよびメモリベースの編集をサポートしており、段階的なシーン変更が可能です[4]。
- 動画モデルであるSoraは、マルチシーンの生成を目的に設計されており、静止画についても同様の機能がサポートされている可能性が高いです。
- Grokは複数のコンセプトを含む画像を生成できますが、遷移の微調整や、連続した編集を行うためのメモリ機能には欠けています[4]。

**画像編集**
- Gemini 2.0とGrokはどちらもオブジェクトの挿入・削除、背景の入れ替え、スタイルの変更が可能ですが、Geminiの方がより高い一貫性と忠実度を維持できます[4][5][6]。
- Grokはよりクリエイティブですが、予測可能性は低いため、意図せず他の画像要素が変化してしまう可能性があります[5][6]。
- Geminiでは顔やキャラクターの編集がより安定していますが、Grokではポーズや顔の特徴が意図せず変化してしまう可能性があります[5]。
- ピクチャー・イン・ピクチャーや構図の編集はすべてでサポートされていますが、Geminiを使用するとより精密なコントロールが可能です[4]。

**OpenAI Sora**
- Soraは主に動画生成モデルですが、OpenAIの画像モデル（DALL·E 3やChatGPT-4oなど）は、テキストのレンダリング、マルチシーン、高度な編集機能において業界をリードしています[4]。
- Soraの主な機能は静止画の編集ではないため、その能力はOpenAIのより広範なエコシステムから推測されるものです。

---

## 概要

- **Gemini 2.0**: 精度の高い、一貫性のある高品質な画像編集に最適です。特に、連続した編集やコンテキストの維持が必要な場合に真価を発揮します[4][5][6]。
- **OpenAI Sora**: マルチシーンの生成やテキストレンダリングに優れています。静止画編集における強みは、これらのタスクにおける業界リーダーであるDALL·EやChatGPT-4oと同様です[4]。
- **Grok**: クリエイティブで制約の少ない編集には強いですが、プロフェッショナルな用途や高度に制御された画像編集においては信頼性に欠ける場合があり、予期しない変更が加えられる可能性があります[4][5][6]。

プロフェッショナルで信頼性の高い画像編集やテキスト処理が必要な場合は、Gemini 2.0やOpenAIのツールが優れています。一方で、スピード重視でクリエイティブな、SNS向けの編集を行いたいのであれば、予測可能性や洗練さには欠けるものの、Grokも有力な選択肢となります。

引用: [1] https://www.tomsguide.com/ai/ai-image-video/i-put-grok-against-gemini-in-a-7-round-image-face-off-heres-the-winner [2] https://techpoint.africa/guide/grok-3-vs-chatgpt-vs-gemini/ [3] https://www.youtube.com/watch?v=riA2-swfrtk [4] https://www.cohorte.co/letters/i-compared-chatgpt-gemini-and-grok--heres-what-each-one-actually-does-best [5] https://www.plivo.com/blog/grok-3-vs-gemini-2-0-ai-image-editing-capabilities/ [6] https://www.youtube.com/watch?v=hlSHVexitm0 [7] https://www.linkedin.com/posts/haiphunghiem_comparing-10-different-models-including-activity-7275693130060865536-jBFq [8] https://www.youtube.com/watch?v=PRTaCisH45s&vl=fr-CH

---
Perplexityからの回答: https://www.perplexity.ai/search/compare-the-following-features-0ul33zLfRiqwGvIVOvtHfw?utm_source=copy_output




vibe drawing は coding よりも流行っていますね。現在 Sora と Gemini 2.0 image を試しているところです。目的は Rive editor 用の素材作りなのですが、Firefly で作成した画像をもとに、Sora と Gemini であくびをしている猫を作っています。

- オリジナル

  <img src="{{< ref-img "./img/Firefly 20250508172607.png" >}}" width="600">



Yawning Cat Stretch Remix：足で立ち上がり、あくびをしながら体を伸ばす猫

- Solar2D

  <img src="{{< ref-img "./img/Sora_20250508_1842_Yawning Cat Stretch_remix_01jtqmc62efbcaqffybz4hb2z1.png" >}}" width="600">

- Gemini


  <img src="{{< ref-img "./img/2025-05-10-11-21-53.png" >}}" width="600" class="popup-image">

プロンプトを修正しました
  ```
   a simple illustrative cartoon of a white cat, sleepy, just woken up, and yawning, with slant eyes, feet, and tail
  ```
  <img src="{{< ref-img "./img/Gemini_Generated_Image_rayjcrrayjcrrayj.jpeg" >}}" width="600">