---
title: Rive はじめての方へ
weight: 30
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 67f5ecff05ad9533
translated_at: "2026-12-16"
---

```
  statemachine
     animation per layer
```

https://rive.app/features

[Riveによるプロシージャル・アニメーション：ダイナミックなキャラクターの作り方](https://withloveapp.substack.com/p/procedural-animation-in-rive-how?r=535ifv)

    - [Riveにおける「関数」の力：ワークフローの自動化をマスターしましょう](https://withloveapp.substack.com/p/the-power-of-functions-in-rive-learn)
      1. アニメーション状態間の2つのトランジションを設定し、両方の条件をトリガー入力に設定します。
      1. リスナーをアートボードにターゲットします
      1.  「入力変更」 「リスナーアクション」

      How to Call the ‘Function’
      - ステートマシンのトランジションからイベントを発火させます。
      - ステートマシン内のアニメーションステートからイベントを発火させます。
      - タイムラインからイベントを発火させるためのキーフレームを設定します。

[Rive 101 ](https://www.youtube.com/playlist?list=PLujDTZWVDSsFGonP9kzAnvryowW098-p3)

Riveでインタラクティブなキャラクターを作成しましょう

- https://www.youtube.com/watch?v=-vuQvvFiR8s
- https://www.youtube.com/watch?v=-Z2WvZ78ZO8

Rive ボーンバインディング
- https://qiita.com/ari-chel/items/e0675cb94cbae3ff6fec
- https://www.youtube.com/watch?v=2ShhjWKENvY
- https://www.youtube.com/watch?v=ZXXg-g8g8eM
- https://www.youtube.com/watch?v=JJCQDPrSmvQ

入れ子のアートボード https://www.youtube.com/watch?v=HHGFkbEr_PI

オリジン %

- https://youtu.be/20aS5ZOkNpI?si=vtbp2D5AraEEYjNC&t=221

なぜグループの中にグループを作る必要があるのでしょうか？ユースケース：アニメーションでグループのスケールを変更する場合
   - アニメーション化されたグループ + シェイプ
     the origin is 0,0
   - アニメーションされたグループとシェイプの新しいグループ
     this makes origin for animation is set to the new group, it breaks the animation
   - 原点を再定義する

ラスタ
  - https://www.youtube.com/watch?v=zrK6zMy2uZg

> PSD: Photoshopからエクスポートする際は、ベクターレイヤーのみを使用していることを確認してください。 Illustrator: Riveのプレゼンテーション属性には、ポイント（pt）やミリメートル（mm）によるサイズ指定の概念はありません。 SVG非対応: inherit, stroke-dasharray, mask, filter, skew
.psdをインポート > 各レイヤーをアニメーション化
    - 置換
    - WebP（圧縮）

アニメーションの始め方 - ブック
  - https://www.youtube.com/watch?v=Bzj9FgNaoB0

メッシュ
- https://turndapage.com/animating-with-rive/


クリッピング
  - https://www.youtube.com/watch?v=u8EPxqT3LnM&t=225s

    - 選択した色またはレイヤーの不透明度を0%に設定して非表示にします
    - ストロークはクリッピングには使用できませんが、シェイプを使ってストロークをクリップすることは可能です。
    - 頭の形状に合わせて顔をクリッピングする

ソロ
  - https://rive.app/docs/editor/manipulating-shapes/solos

    - ソロアニメーション
    - 新しいスキンの作成
    - ベースのリグを変更する
    - フレーム単位のアニメーション

ストロークアニメーションおよびダッシュアニメーション用のトリムパス https://rive.app/docs/editor/manipulating-shapes/trim-path


翻訳制約付きジョイスティック - カーソル
  - https://www.youtube.com/watch?v=PvZYDAUnLXE&t=239s

翻訳の制約
    - https://www.youtube.com/watch?v=i6OAPcqcPBw&t=176s
      - Xをコピー、Yをコピー

アニメーション中にジョイスティックを表示し続けるには、タイムラインが必要です。
   - https://youtu.be/PvZYDAUnLXE?si=ATsccdeMvqKYt3-8&t=318

新しいタイムラインを作成する際、デフォルトのキーが自動的に生成されます。アニメーションの対象ではないキーは、手動で削除してください。
  - https://youtu.be/PvZYDAUnLXE?si=LxeHQcB3w5GRpxBC&t=418

制約の対象としてグループを指定
  - https://www.youtube.com/watch?v=8FK5E5WBUpM&t=12s - https://rive.app/docs/editor/constraints/ik-constraint

テキストの実行
  - https://rive.app/docs/editor/text/text-runs

複数の塗り・線スタイルをテスト
  - https://youtu.be/i5HDtWJQ6Ko?si=akod_lGOfX2i8YT5&t=102

バウンシングテキスト用のテキストモディファイア
  - https://youtu.be/V-QzXkhMu20?si=eq82YE7FBzCjd75k&t=78

テキストモディファイアの範囲
    - キャラクター、単語、行
    - パーセントまたはインデックス

制約事項
  - 距離
    - もっと近くに、もっと遠くに、正確に — パス
    - https://youtu.be/9Gp_Kz-ylT4?si=-U6NrUJtkCupIrpI&t=59a
      - distance percent は位置調整に使用されます
      - 開始点となる頂点を選択してください
    - https://youtu.be/9Gp_Kz-ylT4?si=IWCqGz-DeM62wLM_&t=236
      - 異なるパスへジャンプします
      - パスの順序は階層構造と同じです

アニメーション
  - モードを切り替えるには、Tabキーのショートカットを使用してください。 - ショートカット cmd + "." "," - https://youtu.be/4U3er1uSjBw?si=5U9cs9tnaitQFIo6&t=295
    - ループの作業領域
    - オフセットをディレイとして扱うワークエリア

  -   グラフエディタ

描画順序
  - https://rive.app/docs/editor/animate-mode/animating-draw-order - https://youtu.be/9gQkxPVPffs?si=6_CmKswPyGM08PbN&t=101
    - 選択したオブジェクトを、特定のターゲットに対して並べ替えます

ステートマシン
  - Fキーを押すと、グラフの表示位置が中央にリセットされます。

  - 複数のアニメーションをミックスしたり、ステートマシンに追加のインタラクションを加えたい場合は、複数の**レイヤー**を使用できます。

  - **transition** は、**duration**、**conditions**、**events** に基づいて別の 애니메이션 へ移行します。
    - 再生時間 (ms)
    - 終了時刻の割合 (%)

  - トランジションの条件となる**入力**
    - 論理値
    - 番号
    - トリガーは、トランジションを実行するイベントです。

  - **listener** はマウス（ポイント）のターゲットイベントを検知し、以下の動作を実行します。
    - 入力の変更
    - ターゲットを整列
      - **ポイントを移動**させると、ターゲットをドラッグできるようになります。
      - ヒットエリア（リスニングオブジェクト）は透明に設定でき、ターゲットを別のオブジェクトに指定することも可能です。
    - イベントを発生させる

  - あらゆる状態 - 星5つの例
    - https://youtu.be/Saavubzda4Y?si=r0ZT70NKjz69rsVh&t=177

  - シンプルなボタン
    - https://www.youtube.com/watch?v=5-yYkOmyeo8

  - ダブルクリック
    - https://www.youtube.com/watch?v=lZlOMzjgiXU

  - オプションメニュー
    - https://www.youtube.com/watch?v=oyrSorfUgPk

  - ネストされたアートボードの入力を親のアートボードに公開する
    - https://youtu.be/D4IlF5KOeSc?si=ZFx37dTkhUMQ-tzL&t=111

  - タイムラインのキーで入力値が更新されます。補間にはホールドを使用してください。
    - https://youtu.be/03GKdFBUk1g?si=lPrjqrRbEC_i5SvL&t=293

  - 入れ子になったアートボード内のイベント
> [アートボードまたはネストされたアートボードを選択している場合のみ、このアクションが表示されます。](https://rive.app/docs/editor/state-machine/listeners)
    - https://youtu.be/YUZCOyOhGts?si=IfVUa0kDVVpJRsd-&t=75

オーディオ
  - オーディオライブラリ - クリップオーディオパネル - タイムライン上で、再生オーディオまたはトランジションイベントを追加してオーディオ再生を呼び出すか、リスナー（clip1 または clip2 にイベントを発火させる。clip1 と clip2 はオーディオクリップ）を使用します。
      https://youtu.be/62j3fbNgxFY?si=WiECVmoHR-G7ZVZH&t=468
  - 共有のための電源ボタンの回避策

レイアウト
  - ハグ
    - [8.3 テキスト入力付きのダイナミックボタン（実行）](https://youtu.be/dx63jfWJtLQ?si=imwj1Avg228S296N) - ビューポート(row) > コンテンツ(column)
    - **Fill**を使用するには、絶対配置（absolute position）をオフにしてください。
    - 固定pt、固定%、Hug、Fill
      - fill内の各要素の充填率

  - [8.4 要素のフィット](https://youtu.be/eOGfPV7zBbQ?si=900WgvP132_XOtDQ&t=417)
    1. 3つの要素に対する3つのタイムライン
    1. ステートマシン
      1. あらゆる状態
      1. 数値を入力
      1. 条件：左から右へ
      1. 再生時間
      1. 各要素のリスナー
        - 数値を設定するためのポインターエンターイベント

  - [8.5 リフロー：背景画像用の別アートボードを作成する](https://youtu.be/_dE4ndRZB6U?si=o_LQXBDpr9HbV_t8&t=283)
    - テキストボックス：高さ自動調整
    - 隙間を埋めるための、フィル付きの空のレイアウト
    - Hugを使用すると要素が境界線の外側にはみ出すため、**Fill**を使用してください。
    - 背景のネストされたアートボード：モードを **Leaf** に設定し、フィットを **Cover** に設定します
    - ルートレイアウト：コンテンツを**クリップ**
    - 背景：Align Pos -0.5
    - ステートマシン
      - ポートレート
      - 風景
    - Riveプラグインを使用してFramerをエクスポート
       - プレイヤー: rive renderer
          - 「Fit to」を**レイアウト**に変更


  - [スクロール](https://www.youtube.com/watch?v=oo3JmrOOpbk)
      - レイアウト > 制約 > スクロール
         - スクロールバーのターゲットを設定します

[データバインディング](https://www.youtube.com/watch?v=G6IWCZ1IG10&t=1s)

- ViewModel > データバインディング > ターゲットからソースへ
- コンバーターの引数として、データバインディングを指定できます。

- [マルチギア用計算式](https://x.com/rive_app/status/1916887698083860982)


書き出し
  - [Lottie > Rive > Animate](https://medium.com/@caslumar/the-ultimate-guide-to-creating-complex-svg-animations-cb60eac06d62)

    .lottie > svg sequence > svg animation

  - [ffmpeg: WebP から WebM への変換](https://stackoverflow.com/questions/63554209/how-can-i-convert-webm-file-to-webp-file-with-transparency)

    - https://cofus.blog/posts/ffmpeg-gif-webp-convert


[Rive Canvas Advanced API](https://rive.app/docs/runtimes/web/low-level-api-usage)
  - https://codesandbox.io/s/rive-canvas-advanced-api-centaur-example-exh2os?file=/src/index.ts:2919-2958

  - [flutter custom painter](https://rive.app/docs/runtimes/flutter/custom-painter)
    - [Rive Custom Painter の例](https://zapp.run/edit/rive-custom-painter-example-zao06inbp06)

Adobeツール（Adobe PhotoshopおよびAdobe Premiere）向けAIエージェント

- [ ] https://github.com/mikechambers/adb-mcp/tree/main

{{<img src="./img/2025-04-12-10-27-01.png" width="600" class="popup-image">}}

<img src="./test.svg" width="600" alt="Rive Sample SVG" class="popup-image">


Framepack

- https://github.com/lllyasviel/FramePack

---

o3

https://x.com/GianMattya/status/1912838692344840328

翻訳をご希望の英文をご提示ください。すぐに作業を開始いたします。

ファンタジー風の画像を生成したいです。

「RPG風の街並み」の要素を含む背景、「杖を持った魔法少女」、そして「炎のエフェクト」の3つの透過画像をそれぞれ生成してください。（3枚目の画像は、エフェクトのみの透過画像として作成してください。）

また、レイヤーの重なり順を考慮し、背景、女の子、エフェクトの順でレイヤー構造を作成してください。


プロンプトをより明確にし、思い描いている画像を生成できる確率を高めるために、内容を洗練させるお手伝いをさせていただきます。強調したいポイントに合わせて、いくつか異なるパターンの選択肢をご提案します。

**オプション 1 (詳細な説明):**

```
 Generate three separate transparent PNG images for a fantasy-style scene.

 **Image 1 (Background):** A detailed background depicting an RPG-like cityscape. This could include elements such as medieval-style buildings, cobblestone streets, perhaps a marketplace or ancient ruins in the distance. Ensure the perspective suggests a place where an adventure could unfold. Make this image transparent.

 **Image 2 (Character):** A magical girl holding a staff. She should have a visually distinct fantasy appearance, perhaps with stylized clothing and hair. The staff should also look magical, possibly glowing or ornate. Ensure this image is transparent, isolating the girl and her staff.

 **Image 3 (Effects):** Dynamic fire effects. These could be bursts of flame, trails of fire, or a magical-looking fire aura. The effects should be visually interesting and suggest magical power. This image should be transparent, containing only the fire effects.

 The intended layering is: Background (bottom layer), Magical Girl (middle layer), and Fire Effects (top layer), with the elements positioned in a way that makes sense within the scene (e.g., the fire might be emanating from the girl's staff or surrounding her).
```

**オプション 2（ムードとスタイルを重視する場合）：**

```
 Create three distinct transparent images for a fantasy composition.

 **Image 1 (Background):** A background evoking the atmosphere of an RPG town. Consider a slightly painterly or illustrative style. The scene should feel immersive and hint at adventure. Ensure transparency.

 **Image 2 (Character):** A magical girl with a staff, designed in a fantasy anime or game art style. Her expression and pose should suggest she is capable of using magic. Make sure the background is transparent.

 **Image 3 (Effects):** Fiery magical effects with a vibrant and energetic feel. These should complement the magical girl's design and the overall fantasy aesthetic. This should be a transparent image containing only the fire.

 These layers should be composable in the order of Background -> Magical Girl -> Fire Effects, with careful consideration of how they visually interact and are positioned relative to each other.
```

**オプション 3 (簡潔かつ明快):**

```
 Generate three transparent PNG images for a fantasy scene with the following layers:

 1.  **Background:** An RPG-style cityscape.
 2.  **Foreground:** A magical girl holding a staff.
 3.  **Overlay:** Fire effects.

 Ensure each element is isolated with a transparent background and that the visual style is consistent across all three images, suitable for layering in that order.
```

**これらの洗練されたプロンプトにおける主な改善点：**

* **透過PNGについて明記：** 透明度を持つ画像には、この形式が標準として使用されます。
* **各要素の詳細を指定できます：** これにより、背景、キャラクター、エフェクトについて、AIが求める具体的な特徴をより正確に理解できるようになります。
* **アートスタイルやムードの提案:** これにより、AIがより統一感のあるビジュアルを出力できるようになります。
* **レイヤーの重なり順を再適用します：** これにより、意図した通りの構成が強化されます。
* **より分かりやすい用語を採用：** 一部のAIツールでは、「Foreground」や「Overlay」といった用語の方が直感的に理解しやすい場合があります。

画像生成ツールを使用する際は、これらのプロンプトをそれぞれ試したり、要素を組み合わせたりして、最適な結果を探ってみてください。ぜひお試しください！ご不明な点がございましたら、お気軽にお問い合わせください。

----


提供された画像に基づいた、猫の顔のパーツの色とパターンの内訳は以下の通りです。

1.  **耳:**
    * **色:** 茶色と白。内側にはピンク色が見えます。
    * **模様:** 耳の外側にはブラウンタビー柄（明るい茶色やグレーの地色に、濃い茶色や黒の縞模様）が見られます。耳が頭部と接する付け根の部分には、白い毛が生えています。

2.  **マズル・鼻のエリア：**
    * **色:** 主に白い毛並みで、鼻先（鼻の革の部分）はピンク色です。
    * **パターン:** 口の上の部分とヒゲのパッド部分が白一色で、目の間の鼻筋にかけて広がっています。

3.  **目の設定:**
    * **色:** 虹彩は明るい緑色または黄緑色です。瞳孔は黒色です。まぶたの縁は、濃い色（濃い茶色または黒色）で縁取られているように見えます。
    * **パターン:** 虹彩と瞳孔の自然な配色を除き、目の色自体に特定のパターンはありません。

4.  **額:**
    * **カラー:** ブラウン、ブラック、グレー、ホワイト
    * **パターン:** クラシックなブラウンタビーの模様で、明るいグレーがかったブラウンの地色に、濃いブラウンやブラックの縞模様が入っています。タビー猫の特徴である、額のくっきりとした濃い「M」の模様が見られます。マズルから目の間の額の下部にかけて、白い毛のパッチが広がっています。

5.  **Cheeks:**
    * **カラー:** ブラウンタビーと白のミックス。
    * **パターン:** ブラウンタビーの模様は、額から目の周りにかけて続いて頬の上部まで広がっていますが、頬の下部は口元や顎の白い毛へと移り変わっていきます。

6.  **Chin:**
    * **カラー:** ホワイト
    * **パターン:** 無地の白

7.  **Whiskers:**
    * **カラー:** ホワイト

全体として、この猫は「タビー＆ホワイト」の模様を持っており、上部（額、耳、目の周り）の縞模様のタビー柄と、下部（鼻先、顎、鼻筋）の広い白い領域が組み合わさっています。

---

https://www.techno-edge.net/article/2025/04/18/4289.html

https://www.recraft.ai/community?imageParentType=vector_illustration

シンプルな猫の顔を描いたSVGコードを生成してください。

一般的なトラ猫の特徴に基づき、猫の顔には以下の要素を含める必要があります：

- 頭部：上部が広く、下部に向かってわずかに細くなる丸い形状。トラ柄の毛色を表すベースカラー（中間色のグレーやライトブラウンなど）を使用してください。
- 耳：頭の上の少し上向きに配置された、2つのシンプルな三角形の形。頭と同じ色を使用し、耳の内側は少し明るい色（例：ライトピンクや淡いグレー）にすると良いでしょう。
- 目：顔の上半分に、円形や丸みを帯びた楕円形などのシンプルな図形を2つ配置します。虹彩の色は、黄緑色または緑がかったゴールドに設定してください。瞳孔は、虹彩の中にシンプルな垂直線、または小さな楕円形として表現できます。
- 鼻：目の下の中央に配置する、小さくシンプルな形（三角形や丸みを帯びた点など）です。色は薄いピンクに設定してください。
- マズルとチン：鼻の下にある、あごへと続くはっきりとした白い領域です。口がある部分を覆うように設定してください。
- ひげ：白いマズル部分の両サイドから外側に向かって伸びる、数本のシンプルな線です。ストロークには白やライトグレーなどの明るい色を使用してください。
- 任意（シンプルなパターン）：もし可能であれば、額や頬にいくつかの単純な図形や線を追加することで、タビー柄の非常に基本的な表現を加えることができます。ただし、詳細な縞模様ではなく、極めて最小限かつシンプルなものに留めてください。

出力は有効なSVGコードである必要があります。全体的なスタイルは、写実的または手描き風ではなく、シンプルなアイコンやフラットデザインのイラストのような、クリーンでグラフィックなものにしてください。パスの代わりに、できるだけ楕円、三角形、長方形、多角形などの図形を使用してください。各顔の要素に対してgroup要素を作成してください。スタイルに合わせて、適宜単色またはシンプルなグラデーションを使用してください。

https://replicate.delivery/xezq/pDgHockV6o4BDdVvDsehfknlkL1y7sNi6zOLBP151f0AsZIpA/tmpddqow8li.svg

Claudeによる作成

```
can you analyse the cat.svg and make groups of shapes such left/right eyes, ears, mouth etc?
```

```
identify and extract the bounding boxes for the key parts of the cat illustration (like headphones, ears, eyes, legs, tail, etc.) and return a JSON with each part's name and bounding box coordinates.
```

```
wrap subsets of the SVG’s shapes into new groups whose id values match the bounding‐box region names from your JSON. In the example below the file is broken into regions for headphones, left/right ears, left/right eyes, nose, whiskers, mouth, collar, left/right legs, and tail. You can then later move or adjust the shapes inside each group as needed.
```

```
Below is one approach to wrap subsets of the SVG’s shapes into new groups whose id values match the bounding‐box region names from your JSON. In the example below the file is broken into regions for headphones, left/right ears, left/right eyes, nose, whiskers, mouth, collar, left/right legs, and tail. You can then later move or adjust the shapes inside each group as needed.

For example, you could modify your SVG file like this:

cat_headphone.svg
Wrap the existing <path> elements (or portions thereof) into groups matching the bounding‐box names.
```

重なり順 (z-index)

{ "headphones": { "x": 390, "y": 250, "width": 360, "height": 240 }, "left_ear": { "x": 470, "y": 130, "width": 100, "height": 120 }, "right_ear": { "x": 700, "y": 200, "width": 120, "height": 130 }, "left_eye": { "x": 470, "y": 340, "width": 50, "height": 40 }, "right_eye": { "x": 600, "y": 360, "width": 50, "height": 40 }, "mouth": { "x": 520, "y": 450, "width": 100, "height": 100 }, "left_leg": { "x": 420, "y": 860, "width": 100, "height": 100 }, "right_leg": { "x": 560, "y": 860, "width": 100, "height": 100 }, "tail": { "x": 750, "y": 690, "width": 190, "height": 260 }, "collar": { "x": 500, "y": 570, "width": 140, "height": 50 }, "whiskers": { "x": 370, "y": 380, "width": 300, "height": 80 }, "nose": { "x": 520, "y": 420, "width": 40, "height": 30 } }
