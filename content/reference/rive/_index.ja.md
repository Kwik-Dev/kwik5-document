---
title: Rive
weight: 30
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 681a5add68bb0c09
translated_at: "2026-12-16"
---

リアルでインタラクティブなUI

- https://www.youtube.com/watch?v=85mR4qEQ-aU
- https://designcourse.com/greenthumb

Framer Figma Midjourney Illustrator Photoshop ClaudeAI UnicornStudio Rive

  1. 1. アイデンティティ・デザイン・プロセス：まず、組み合わせロゴの作成とプロジェクトの配色決定を行います。このステップは、Claude AIによって生成された架空のブリーフに基づいています。 2. Figma UI/UX プロセス：アイデンティティ・デザインのフェーズ完了後、Figmaを使用してランディングページのUIを設計します。 3. Framer & Rive プロセス：UI/UXが確定したら、FramerとRiveを使用して、ブラウザ上で動作する製品の開発へと移行します。 4. Unicorn Studio：オプションとして、ノーコードのWebGLエディタであるUnicorn Studioを使用して、プロジェクトをさらに強化することも可能です。

GUI版GitツールのキャラクターのリグにRiveが使われていました。

  - https://community.rive.app/c/showcase/character-rig

[価格](https://rive.app/pricing)

  - カスタムフォント + オーディオ

2024年のまとめ https://rive.app/blog/rive-s-2024-we-built-we-shipped-we-didn-t-sleep

ロボット https://www.youtube.com/watch?v=r_468Xu6TNA

Figmaプラグイン https://www.figma.com/community/plugin/1473440394171557526/rive-for-figma-beta https://rive.app/community/files/13574-25681-visual-mockups-plugin-prototype/

wix https://www.wix.com/studio/studioxrive


https://rive.app/blog/how-rive-is-powering-a-life-size-stargate-replica

Node-RED と Chataigne https://rive.app/docs/editor/exporting/exporting-for-runtime


Framer
  - [Framer Code Overridesをマスターする — Framer](https://www.youtube.com/playlist?list=PL9p5auxyrwePELwG_WFqfw41pMpyYvSxs)

  - [取得](https://www.framer.com/developers/fetch-examples)

  - https://github.com/yannbellot/free-framer-components


https://rive.app/blog/a-diy-collective-rewrites-the-rules-of-music-promotion https://www.tamango.co/sparviero/

{{<img src="./img/2025-04-24-20-04-29.png" width="600" class="popup-image">}}

- 複製

  ```
  Generate an SVG illustration of a cute cat face with big eyes, whiskers, and a playful expression. The design should be simple and cartoonish.
  ```

"size": "1024x1024", "style": "line_art"

- デモ

クリエイティブ・セッション - TensorFlow + Rive https://www.youtube.com/live/kv23GDUKXNI?si=ynP7w-m_Eb98DWmG&t=3598

DuolingoのAI搭載ビデオ通話機能により、Lilyがより身近な存在に https://rive.app/blog/duolingo-s-ai-powered-video-call-brings-lily-to-life

    - 電話が鳴ります。リリーは受話器を取り、首をかしげながら学習者に挨拶をします。
    - 彼女は耳を傾けます。時には身を乗り出して聞き入れたり、考え込んで眉をひそめたりすることもあります。
    - 処理に遅延が発生しても、彼女は首をかしげたり考え込んだりといった自然な反応を見せるため、待ち時間が機械的なものではなく、意図的なもののように感じられます。
    - 彼女が困惑しているときは、目を細めたり、首を横に振ったりすることがあります。
    - 彼女が感銘を受けたなら、眉をひそめて満足げに頷くかもしれません。
    - レッスンが終わると、リリーはいつもの皮肉を交えた言葉を残して電話を切ります。


    https://onimotion.jp/interaction
    Rive.appを使用したインタラクションの実績

    https://www.schoolofmotion.com/blog/rive

    Guido Rosso, Rive’s CEO, pitches Rive as the next step in vector graphics and interactive design, a tool easy to pick up for After Effects veterans and powerful enough to dominate interaction design.

- https://rive.app/blog/rive-as-a-lottie-alternative

FramerとStudioの比較表 https://yamashitayuichiro.jp/website/framer/comparison-with-studio

    https://note.com/imaiyoshihito/n/n8272a13255d9
    エディタの動作が軽い

- https://twosigmaventures.com/blog/article/rives-twin-founders-are-bridging-twin-functions-design-and-development/

- https://rive.app/docs/editor/fundamentals/importing-assets#photoshop

Photoshopからエクスポートする際は、必ずベクターレイヤーのみを使用してください。ラスタライズや結合は行わないでください。

- https://rive.app/docs/runtimes/choose-a-renderer/overview


| ランタイム | デフォルトのレンダラー | オプション |
|--------------|------------------------------------------|--------------------------------------------------|
| Android | Rive | Rive / Canvas / Skia (v10.0.0で削除) |
| Apple | Rive | Rive / Core Graphics / Skia (v6.0.0で非推奨) |
| React Native | Rive | AppleおよびAndroidについてはこちらをご覧ください |
| Web (Canvas) | Canvas2D | Canvas2D |
| Web (WebGL) | Skia | Skia |
| Web (WebGL2) | Rive | Rive |
| Flutter | Skia (その他), Impeller (iOS) | Skia / Impeller |
​


https://zenn.dev/dely_jp/articles/a04e110c5383a2

最適なアプローチは？

- モバイルゲーム向け：最高のパフォーマンスを実現するネイティブプラグインを構築しましょう。
- 迅速なプロトタイピングには、インタラクティブ性が最小限である場合にWebViewを使用してください。
- 静的なアニメーションの場合、スプライトシートを使用することも可能ですが、Riveの利点が失われてしまいます。

---

Solar2D (旧 Corona SDK) と **Rive** は、どちらもランタイム環境ですが、その目的は大きく異なり、最適化されているユースケースも異なります。主な違いは以下の通りです。

---

### **1. 目的とコア機能**
- **Solar2D Runtime** - iOS、Android、デスクトップなど、マルチプラットフォーム向けのモバイルゲームやアプリ開発に特化した**2Dゲームエンジン**です。 - ゲームロジックには**Luaスクリプト**を使用します。 - グラフィックス、物理演算（Box2D）、オーディオ、入力処理などのAPIを提供します。 - **リアルタイムレンダリング**とゲームループに重点を置いています。

- **Rive Runtime** - **ベクターアニメーションとインタラクティブなモーショングラフィックス**のためのランタイムです。 - **UIアニメーション、インタラクティブなボタン、複雑なモーションデザイン**（アニメーションアイコンやマイクロインタラクションなど）向けに設計されています。 - Riveエディターから書き出された**Rive独自の 애니메이션形式**を使用します。 - **ステートマシン、スケルタルアニメーション、リアルタイムのインタラクティブ性**をサポートしています。

---

### **2. レンダリングとアニメーション**
- **Solar2D** - **スプライト、シェイプ、テクスチャ**をリアルタイムで描画します。 - 従来のフレーム単位のアニメーション（スプライトシート経由）をサポートしています。 - 物理演算ベースのアニメーション（衝突判定や重力など）が可能です。 - **ベクターベースのUIアニメーション**には最適化されていません。

- **Rive** - **滑らかでベクターベースのアニメーション**に特化しています。 - **メッシュ変形、ボーン、およびインバースキネマティクス（IK）**をサポートしています。 - アニメーションの**実行時操作**（ブレンドや速度制御など）が可能です。 - ゲームロジック全体よりも、**UI/UXアニメーション**に最適化されています。

---

### **3. ワークフローとツール**
- **Solar2D** - ゲームの挙動を定義するために **Lua code** を記述します。 - **external tools**（マップ作成用の Tiled やスプライト作成用の Aseprite など）を使用します。 - 内蔵のアニメーションエディタはありません（スプライトシートまたはサードパーティ製ツールを使用します）。

- **Rive** - **Rive Editor**（ウェブ版またはデスクトップ版）を使用して、アニメーションを視覚的にデザインします。 - アニメーションを `.riv` ファイルとして書き出し、ランタイムで再生します。 - コーディングは最小限で済み、アニメーションは**データ駆動型**（トリガーによる制御）です。

---

### **4. 連携**
- **Solar2D** - スタンドアロンエンジン（プラグインとしてRiveを組み込むことは可能ですが、ネイティブには対応していません）。 - **フルゲーム開発**に最適です。

- **Rive** - 他のアプリやゲーム（Flutter、Unity、web、プラグイン経由のSolar2Dなど）への**組み込み**を前提に設計されています。 - ゲームそのものを作るのではなく、**UI/UXの向上**を目的に使用されます。

---

### **5. パフォーマンスに関する考慮事項**
- **Solar2D** - **高速な2Dゲームレンダリング**に最適化されています（OpenGL/Vulkanバックエンド）。 - **複雑なベクターアニメーション**の処理には不向きな場合があります（ビットマップベースのゲームに適しています）。

- **Rive** - **60 FPSのベクターアニメーション**に最適化されています。 - UIには効率的ですが、**物理演算が多用されるものや大規模なゲームワールド**向けには設計されていません。

---

### **使い分けについて**
- **2Dゲーム**（プラットフォーマー、パズル、アーケードなど）を制作する場合は、**Solar2D**を使用してください。
- インタラクティブなUIアニメーション（アニメーション付きのボタン、ローダー、キャラクターの表情など）が必要な場合は、**Rive**を使用してください。
- プラグインを使用してRiveアニメーションをSolar2Dゲーム内に埋め込むことで、**両方を組み合わせる**ことができます。

Solar2DとRiveを統合する方法について、詳細をご希望ですか？

----

## 生成AI
はい！**Rive Editor**で**生成AIを活用したグラフィックス**を作成するのに役立つブログやチュートリアル、リソースがいくつか用意されています。以下に、厳選した便利な資料のリストをご紹介します。

---

### **1. Rive 公式リソース**
- **Rive Blog**: Rive公式ブログでは、インタラクティブなアニメーション制作におけるケーススタディやチュートリアル、生成技術を含む最新情報をお届けしています。
- **Rive YouTube Channel**: アニメーションのワークフロー、ステートマシン、およびランタイム統合に関するステップバイステップのチュートリアルを公開しています。

---

### **2. コミュニティによるチュートリアルとコース**
- **Flutter + Rive**: - *"Flutter Web and Rive Animation Tutorial"* – FlutterアプリにRiveアニメーションを組み込むための、初級から中級者向けのガイドです。 - *"Rive Flutter Animation: Best Approach for Animation in 2023"* – コードによって制御されるダイナミックなアニメーションについて解説しています。
- **React/Web**: - *"State MachineによるWeb UIのアニメーション"* – Riveのステートマシンを活用し、ジェネレーティブのようなインタラクティブな体験を実現する方法を解説します。 - *"TensorFlow + Rive"* – AIモデル（ハンドトラッキングなど）を使用してRiveのアニメーションをトリガーする方法についてのチュートリアルです。

---

### **3. 生成AI統合ガイド**
- **AIを活用したアニメーション**: - **Stable Diffusion**（アセット生成用）などのツールとRiveのエディタを組み合わせることで、ダイナミックなグラフィックをデザインできます。例えば、外部で生成したAIアートをRiveにインポートし、ステートマシンを使用してアニメーションさせるといった使い方が可能です。 - *"コンセプトからコードへ：Riveがいかにデザインの実装を加速させたか"* – AI生成アセットとRiveのインタラクティブ性を融合させる方法についてのケーススタディ

---

### **4. インタラクティブなデザインワークフロー**
- **ステートマシン**: Riveのステートマシンを使用すると、ランダムな遷移など、ジェネレーティブのような挙動を実現できます。*"Getting Mischievous with Rive"* などのチュートリアルでは、プロシージャル・アニメーションの手法について解説しています。
- **ゲームデザイン**: *Rive GameKit* のドキュメントには、ゲーム向けのジェネレーティブなメカニクス（パーティクルシステムなど）の例が含まれています。

---

### **5. 外部の生成AIツール**
- **OpenArt** または **Designs.ai** を使用して AI 生成のベクターアセットを作成し、それを Rive にインポートしてアニメーションを作成します。
- 「How to Make Generative Art」（Digital Arts Blog）では、Riveのプロジェクトにも活用できる基礎的なテクニックを紹介しています。

---

### **主なポイント**
- **初心者の方へ**: まずはRiveの公式チュートリアルと、Flutter/Reactとの統合方法から始めましょう。
- **上級者向け**: AI生成アセットと、Riveのランタイム制御（TensorFlowやカスタムスクリプト経由など）を活用しましょう。
- **コミュニティ**: RiveのDiscordやフォーラムに参加して、生成アートの共同プロジェクトに参加しましょう。

特定のワークフロー（例：AI + ステートマシン）について詳しく知りたい場合は、ぜひお知らせください！


-----

### Riveにおけるラスタ形式

Rive Editorにインポートする際、ラスタレイヤーとベクターレイヤーの主な違いは、その構成にあります。

1. **ラスタレイヤー**: - ピクセルで構成されているため、解像度に依存します。 - Rive内でサイズを変更すると、品質が低下し、画像がぼやけたり粗くなったりする場合があります。 - 通常、詳細な画像や写真のようなグラフィックに使用されますが、スケーリングや精密な編集には適していません。

2. **ベクターレイヤー**: - 数学的な曲線と図形で構成されているため、どのようなサイズに拡大しても品質が維持されます。 - 精度の高いスケーリングや編集が可能で、画質を損なうことがないため、Riveでのアニメーション制作に最適です。 - Riveはベクターベースであるため、これらのレイヤーを使用することで、より互換性が高く効率的なアニメーション制作が可能になります。

ベクターレイヤーを活用することで、解像度に依存しないスケーラブルなグラフィックスを作成できるRiveの機能を最大限に引き出すことができます。一方で、豊かな質感やフォトリアルなコンポーネントが必要な場合には、ラスターレイヤーも依然として有効です。何か特定の用途でPSDのインポートを試されているのでしょうか？ 🌱

Riveにレイヤーをインポートする際、ワークフローをよりスムーズにするためのベストプラクティスをいくつかご紹介します。

1. **レイヤーの最適化を維持する**: - PNGやJPGなどのラスタ形式のアセットについては、適切に圧縮し、適切なサイズに設定してください。画像サイズが大きすぎると、メモリ消費量やパフォーマンスに影響を与える可能性があります。

2. **ベクターレイヤーでの作業**: Riveはベクターグラフィックス向けに設計されているため、ベクターレイヤーを使用することで、より優れたスケーラビリティと精度が得られます。

3. **継続的なアセットテスト**: 特定のデバイスやプラットフォーム向けにアニメーションを作成している場合は、スムーズなパフォーマンスを維持するために定期的なテストを行ってください。

4. **インポートするファイル形式を適切に選択しましょう**: RiveはSVG、PSD、JSONファイルをサポートしています。ファイルサイズを小さくするために、ラスタ形式の画像（PNGなど）はWebPに変換することをお勧めします。

5. **レイヤー名は分かりやすく**: - レイヤーに明確な命名規則を持たせることで、アニメーション制作中のレイヤーの検索や編集がスムーズになります。

このアドバイスは、あなたのクリエイティブな活動の助けになりますか？ 🍄

----

Duolingoにおける生成AIとRiveの活用方法

https://www.linkedin.com/posts/guidorosso_how-duolingo-uses-gen-ai-rive-to-enhance-activity-7184327833496825856-0rk6/