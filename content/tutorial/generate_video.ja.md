---
title: "動画クリップを生成"
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 75f99a851efcb547
translated_at: "2026-12-16"
---

リファレンスは `biscuit-comes-home` のワンショット（2ページ目：子犬が草むらから飛び出すシーン）です。そのプロベナンス（由来）は `out/biscuit-bounds-out/meta.json` と `chroma.json` に記録されており、バックエンドに送信される正確なデータは `Photoshop/biscuit/video/requests/` に含まれています。一方、クリップ自体は含まれていません。`*.mp4` と `*.ogv` は、再生成が可能かつファイルサイズが大きいため、gitignored に設定されています。

| ドア | 状態 | 料金 |
| --- | --- | --- |
| `kwik script run render_local` → あなたの Guaardvark (`wan22-14b-i2v`) | **利用可能** | 無料、1クリップあたり約110秒 |
| `kwik script run to_ogv` (エンコード + 検証) | **利用可能** | 無料 |
| クラウド `video_clip` | **構築ではなく、決定** — 秒間5クレジットでカタログ化されますが、ワーカーは使用しません。`tool_unavailable`と表示される場合は拒否されたことを意味し、クレジットは消費されません。 | — |

## 2つのプロファイル：一方を他方に合わせるための「修正」をしてはいけない理由

**ローカル**用と**デリバリー**用のレンダープロファイルがあります。これらは意図的に異なるモデルとして設計されています。

|  | ローカル (`out/biscuit-bounds-out/meta.json`) | デリバリー (`video/requests/biscuit-bounds-out.json`) |
| --- | --- | --- |
| モデル | `wan22-14b-i2v` | `wan22-5b` |
| キャンバス | 512 × 288 | 1280 × 720 |
| FPS | 16 | 24 |
| フレーム | 25 | 97 |
| 推論ステップ | 4 | 30 |
| スピードとクオリティ | `speed_profile: lightx2v-4` | `interpolation_multiplier: 2` → 48 fps マスター |
| 掛け時計 | 110.6秒のクリップ | このマシンではありません |

`wan22-5b`はMPS環境下で黒味やノイズを発生させます。これは、グラフィックカードが処理可能な範囲でレンダリングを行うデリバリーモデルであるためです。ローカルプロファイルをデリバリーの数値に合わせて引き上げたとしても、画質が向上するわけではなく、単に黒いフレームが生じるだけです。ローカルプロファイルが証明するのは、あくまで「方向性と動き」です。デリバリーボディは、同じ作成済みの方向性を適切にレンダリングしたものであり、そのため両者は手作業で編集するのではなく、単一のソース（`Scripts/book.video.yaml` + `book.fountain`）から派生しています。

## 記録されたリクエスト

`Photoshop/biscuit/video/requests/biscuit-bounds-out.json`には、ボディ、エンドポイント、およびショットの出力結果が正確に保持されます。

```json
{
  "endpoint": "POST /api/batch-video/generate/image",
  "body": {
    "model": "wan22-5b", "width": 1280, "height": 720, "fps": 24,
    "duration_frames": 97, "num_inference_steps": 30,
    "interpolation_multiplier": 2, "prompt_style": "hand_drawn",
    "enhance_prompt": false, "seed": 960940644,
    "image_paths": ["…/Photoshop/biscuit/video/frames/biscuit-bounds-out.png"],
    "prompt": "<art direction + the motion + the camera + the keep-the-frame clause>",
    "negative_prompt": "text, lettering, subtitles, watermark, … flicker, camera shake, colour shift"
  },
  "expect": { "frames": 97, "seconds": 4.042, "master": "1920x1080" }
}
```

97フレームはキリの良い数字ではありません。作成されたビートは4.0秒で、ストーリーには `clamped_to_model_max: true` と `duration_s: 4.042` が記録されています。`plan.json` はマスター（1920 × 1080、48 fps、48.42秒、`wan22-5b`、`render_fps: 24`、`interpolation_multiplier: 2`）を保持していますが、ファイル内にはマスターにアルファチャンネルがない旨が記載されています。*"Guaardvark writes H.264/H.265 yuv420p only."*

プロンプトは、以下の3つの要素のみで構成されています。すべてのページで共通の「アートディレクション（1つの句）」、`book.video.yaml`からの「モーションとカメラ」、そしてキャラクター、顔、パレット、筆致、レイアウトをリファレンス画像に固定する「keep-the-frame句」です。以下を使用してツリーを再生成してください：

```bash
kwik script run video_stories          # writes stories.yaml, plan.json, requests/*.json, frames/*.png
kwik script run video_stories --check  # exit 1 if any of it is stale
```

## リファレンスフレームはクロップされるのではなく、再構築されます。

ページサイズは3:2 (1920 × 1280) です。インストールされているすべてのビデオモデルは16:9として宣言されており、guaardvarkはリクエストを宣言された比率に最も近いものへと、6%の許容範囲内で再構成します。そのため、3:2のリクエストであっても、指定の有無にかかわらず16:9として返されます。生成されたアートをクロップしてしまうと、キャプションプレートやキャラクターの足が切れてしまいます。

`video_stories.py --frames`は、**ページ独自のブレードプレート**（2776 × 1440、アスペクト比1.928のため実質16:9）上でフレームを再構成します。各レイヤーは、プレートのオフセット分だけシフトされた、作成時のPSD座標へと配置されます。その後、結果は2560 × 1440にクロップされ、1280 × 720のレンダーキャンバスへとスケーリングされます。このフレームは、ページの一部を切り出したものではなく、デバイスが捉えたページそのものの実写写真です。`frames/`はそこから派生したもので、gitignoredされています。

## 動きのあるプレートの上に重ねるクリップ

guaardvarkはアルファチャンネルを書き込まず、Theoraにもアルファプレーンが存在しないため、動く背景の上を動くキャラクターが描画される際は、フラットなフィールド上でレンダリングされ、キーイング処理が行われます。`requests/chroma_puppy_bounds.json`はそのバリアントです。つまり、グラデーションや床、落ち影のない、頭からつま先までが写った単一の`#00B140`です。その`expect.keying`ブロックが、テイクを判定するための基準となる契約であり、`out/biscuit-bounds-out/chroma.json`が実際に測定されたテイクの内容です。

```json
"keying": { "color": "#00B140", "similarity": 0.14, "blend": 0.06,
            "despill": "mixed", "despill_mix": 0.55,
            "min_key_purity": 0.9, "margin_px": 8 }
```

キー付きテイクのイメージ — `out/biscuit-comes-home/alpha/clip.webm`からデコードされ、フラットフィールドを除去した分割テイクのフレームです：

{{<img src="./img/generate_keyed_frame.png" width="512" class="popup-image">}}

暗い地面はページそのものではありません。このファイルはVP9のサイドデータに透明度情報を持っていますが、`ffmpeg` はそのアルファ情報をデコードしないため、切り抜かれた部分が透明領域の残存色の上に配置されてしまいます。ブック内では、同じピクセルがプレートの上に配置されます。これこそが、キャラクターを背景に焼き付けるのではなく、キーイングを行う本来の目的です。

**キーを打つ前に確認を。** 「フラットな緑色」に見えて実際にはグラデーションになっているクリップは、後からどのような調整を行ってもキーがうまく合いません。そのため、まずフィールドを測定し、修正を試みるのではなく、そのテイク自体を却下するという判断を下します。

```bash
kwik script run chroma_key probe out/biscuit-bounds-out/clip.mp4 --color '#00B140'
```

実行時には、`ogv` クラス独自の `chromaKey` エフェクトによってフレームごとに同じ処理が行われます。キーカラーと許容値はレイヤーのプロパティとして扱われます。Theora はアルファ値を保持できないため、再生中にブックがキーフレーム処理を行います。

## クリップの配置場所

`kwik script run render_local`は以下の順序でチェーン全体を制御します。この順序は非常に重要です。

```text
render  →  out/<slug>/raw/<stamp>.mp4    verbatim download, never edited
        →  out/<slug>/clip.mp4           the chosen take
encode  →  out/<slug>/clip.ogv (+ clip_b.ogv)
emit    →  Solar2D/App/<book>-video/…    assets/videos/<slug>.ogv,
                                         assets/images/<slug>/<slug>_video.png (poster),
                                         layers/<slug>_video.lua + <slug>_video_ogv.lua
```

```bash
kwik script run render_local --list            # what is pending
kwik script run render_local --page p1         # one page
kwik script run render_local --page p1 --chroma   # flat #00B140 take for keying
kwik script run render_local --all-pending
kwik script run to_ogv all                     # or: encode <in> -o <out.ogv> | verify <file.ogv>
kwik script run video_stories --app            # emit into the app tree
```

`clip.ogv`が`clip.mp4`よりも古い場合、`video_stories --app`は実行を拒否します。これにより、エンコードがスキップされた際に、古いクリップがそのまま出荷されるのではなく、エラーとして明示的に通知されます。`.ogv`はコーデックの優先設定ではありません。`plugin_movie`はtheoraplayを通じてOgg Theoraのみをデコードしますが、theoraplayが受け付けるピクセルフォーマットは以下の1種類のみです。

| 制約 | なぜ |
| --- | --- |
| `yuv420p` | theoraplay マップは `TH_PF_420` のみです |
| アルファなし | Theoraにはアルファプレーンがないため、実行時にキーを指定してください |
| オーディオチャンネル数：2以下 | このプラグインは、すべての音声を単一のSolar2Dオーディオチャンネルにミックスします。 |
| 偶数サイズ | 4:2:0 クロマサブサンプリング |
| `config.lua`の`fps`を大幅に下回るFPS | 再生は `enterFrame` ごとにデコードされたフレームを1つ進めます |

## 1時間のデバッグ作業を無駄にしないために、事前に知っておくべき2つの落とし穴

`Solar2D/custom/components/ogv.lua`から、両者とも身をもって学びました：

1. **`plugin.movie`はリソース相対のファイル名を必要としています。** `system.pathForFile`が返すような絶対パスを渡すと、内部で再び`pathForFile()`を呼び出した際にnilが返されるため、*"attempt to index a nil value"* というエラーが発生して失敗します。
2. **`MovieRect`は`texture.filename`から構築されています**。テクスチャがnilで親要素も存在しないオブジェクトを生成したKwik layerの場合、デコードは一切行われません。そのため、このクラスではプラグインのドキュメントに記載されているDIYパスを使用します。つまり、`MovieTexture`を作成し、自身で解決したパスから`ImageRect`を作成して、そのrectにテクスチャを渡すという手順です。

## Gitに含まれるもの、含まれないもの

`*.mp4`、`*.ogv`、`frames/`、および生成された`assets/`ツリーはすべて gitignore の対象となっています。リポジトリに保持されるのは、*プロベナンス（履歴）*と*コード*です。具体的には、`out/<slug>/meta.json`（ページ、テイク、バッチID、レンダープロファイル、キーカラー、秒数）、`out/<slug>/chroma.json`（ショット、リファレンスフレーム、純度、クロップ）、そして生成されたレイヤーの`.lua`です。そのため、このページはクリップそのものを送ることなくクリップの数値を引用でき、`kwik script run render_local` をダウンロードするのではなく、再実行するだけで済むのです。

## 次のステップはこちら

- ブックが取り込めるフォーマットと再生時間のルール：[Media specs](https://kwiksher.com/cloud-sandbox/guides/05-media-specs/)
- 単一のFountainファイルから、パイプライン全体、ページ、およびビデオを生成します：[手動でのリポジトリ構築]({{% relref "/oss/build" %}})
- ワーカーが稼働している状態でのクラウドのコストは以下の通りです：[The cloud](https://kwiksher.com/cloud-sandbox/guides/03-cloud/)
