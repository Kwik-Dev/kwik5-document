---
title: "一つのスクリプトですべてのアセットを"
weight: 1
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 6060a479352a239f
translated_at: "2026-12-16"
---

続く4つのページは、それぞれ既存のファイル（テクニカルモデル、リクエストボディ、オーディオ宣言、キャストID）から始まります。このページはそれらの下層にあるレイヤー、つまり**一つの作成済みスクリプト**であり、他のすべてはそこから派生したものです。`biscuit-comes-home`において、その連鎖がブック全体を構成しています。11のページ、それぞれ2つのPSD、10のビデオストーリー、そのすべてが`Scripts/book.fountain`まで遡ることができます。

ここにあるものは、実行する必要はありません。以下に記載されているすべてのファイルはコミット済みであり、`Scripts/build_book.sh --check` は、ディスク上のツリーがソースから生成されたものと完全に一致していることの証明です。

## 作成されたファイルは11個ではなく、2個です

| ファイル | 所有 | 読み上げ機能 |
| --- | --- | --- |
| `Scripts/book.fountain` | シーン、アクションライン、`@cast`タグ、およびHTMLコメント内のページメタデータ | `fountain2pages` |
| `Scripts/book.video.yaml` | ビート、動き、カメラ、再生時間、およびグリーンバックを使用するテイクの指定 | `video_stories` |

プロンプト、ジオメトリ、キャプションテキスト、キャストの識別、オーディオ宣言、Photoshopドキュメント、そしてLuaに至るまで、読者が目にするすべての要素は、その2つから派生しています。すべてのプロンプトの末尾に付与されるアートディレクションの条項も、一度だけ記述されます。`kwik new`プロジェクトにおけるそれは`book.yaml`の`art_direction:`であり、`fountain2pages`が`book_config`を通じて読み取ります。`biscuit-comes-home`はそのファイルの以前に存在するため、そのコピーも独自の`Scripts/fountain2pages.py`内で定数として同じ条項を保持しています。いずれにせよ、それは単一の文字列であり、どのページも独自のコピーを所有することはありません。

## Fountainのシーンがページになったときのイメージ

```text
EXT. FARMHOUSE PORCH - DAY

<!-- page: p2 | spread: 2 | caption: Then the grass rustled, and a little golden puppy came bounding out, straight toward her. | plate: wide view, the cottage close on the left, open foreground for the action -->

@ellie stands before @porch, smiling with surprise; @biscuit bounds toward her
through the grass, ears flying, tail wagging.
```

4つの慣習がページ全体を構成しています：

| 規約 | 〜になります |
| --- | --- |
| 1シーン = 1ページめくり = 1見開き | ページIDとブック内での順序 |
| `@tag` は、アイデンティティが表現される唯一の場所です | キャストIDは `subject_ids` として送信され、そのLoRAトリガーは以下の通りです。 |
| アクションラインは、イラストの指示書となります。 | プロンプトのシーン・パラグラフ |
| HTMLコメント | `page:`、`spread:`、`caption:`（アートに焼き込まれず、常に独立したレイヤーとしてタイプセットすること）、`plate:`（プレートの概要） |

シーン内の `SFX:` または `MUSIC:` 行は、そのページのオーディオ宣言のエントリとなります。台詞は印刷されたテキストであるため `caption:` に格納されますが、これは音読されるナレーションでもあります。

## 1回の操作で、3つのファイルを出力

```bash
kwik script run fountain2pages            # write the per-page sources
kwik script run fountain2pages --check    # exit 1 if they are stale
```

各シーンで、`Photoshop/biscuit/<page>/` は以下を獲得します：

| ファイル | 保持 | 次に読む人は誰ですか？ |
| --- | --- | --- |
| `page.model.md` | プロンプト、プレートプロンプト、キャラクターごとの `Cast: <n> · Trigger: <t>`、レンダリング設定（`model`、`style`、`auto_enhance`、`negative`、サイズチェーン）、およびプロバナンスライン | `render_pages` レンダリング時、および確認時 |
| `page.layers.yaml` | PSDのレイヤー構成：`bg`、各キャラクターのレイヤー、およびキャプション | `create_layered_psd` **および** `layers2lua` |
| `page.audios.yaml` | ランタイムで使用される正確な名称による、ナレーションとSFXの宣言 | `render_audio` |

画像ページがプロンプトを捏造することなく、そのまま引用できる理由はここにあります。プロンプトそのものが `page.model.md` であり、そのファイルは生成されるものだからです。**モデルではなく、Fountainを編集してください** — `fountain2pages` を再実行すると、ページに記載されている内容との差分が生じるため、手動で編集しても上書きされるか、あるいは `--check` におけるドリフトとして現れてしまいます。モデルが導き出すことのできない唯一の入力は、アートそのものです。レンダリングが存在する場合、ページの背景は `art/bg.png` となり、存在しない場合は固定されたV1のアートとなります。モデルは参照しているプレートのmd5を記録しているため、背景が入れ替えられた場合には検知されます。

## 1つのYAMLで、ズレることのない2つのトラックを実現

`page.layers.yaml` は、意図的に2回読み込まれます。1回目は Photoshop ドキュメントを作成するため、もう1回は Lua を出力するためです。これにより、Photoshop では正しく表示されるのにシミュレーターでは正しく表示されないといったページがある場合、それは2つの手動管理ファイル間の不一致ではなく、いずれかのスクリプトにおけるバグであると判断できます。

```yaml
canvas: { width: 1920, height: 1280, scale: 0.25 }
provenance: rendered art zimage-turbo -> 1536x1024 -> upscale 1920x1280
layers:
  - name: bg
    image: Photoshop/biscuit/p2/art/bg-large.png
    x: 960
    y: 640
    width: 2776
    height: 1440
    crop: { top: 206, bottom: 206 }
  - name: ellie
    image: Photoshop/biscuit/_sprites/ellie.png
    x: 974
    y: 718
    width: 522
    height: 696
    fit: contain
```

ジオメトリの契約は簡潔であり、アテンションではなくスクリプトによって強制されます。

| ルール | なぜ |
| --- | --- |
| `x` / `y` は、左上ではなくレイヤーの**中心**です | ブック内のすべての配置がそのように記述されています。 |
| PSDのピクセル数は、このプラグインの480 × 320のデザイン領域（`scale: 0.25`）の4倍です | `layerProps`はPSDのピクセルそのものであり、実行時にスケーリングされます |
| ページキャンバス 1920 × 1280、`bg` レイヤー 2776 × 1440 | 各辺が428 px広く、80 px高くなっています。PSDのバウンディングボックスがマイナス値になっても、制限（クランプ）されることはなく、これは正常な動作です。 |
| `xScale` も `yScale` も、決してありません。 | ガードクランプ `1 → 0.25` により、かつて10種類のプロップのパーミュテーションが同一にレンダリングされていた仕組みが実現していました。 |

```bash
kwik script run create_layered_psd Photoshop/biscuit/p2/page.layers.yaml   # → page.psd + png/<layer>.png
kwik script run layers2lua --all                                          # → components/<page>/layers/*.lua
kwik script run psd_thumbnails                                            # the panel's file-list preview
```

`bg` レイヤーの `crop: {top: 206, bottom: 206}` は、画像ページに記載されている *唯一の* 拡大処理（2776 × 1852 → 2776 × 1440）によるクロップです。そのため、ブリードは承認済みのアートの実際のピクセルとなります。`layers2lua` は、エクスポートのパブリッシュ工程におけるヘッドレス置換です。Photoshopを開くことなく、同じ YAML と同じ数値を使用します。

## ビデオは同じスクリプトから派生した2つ目の成果物です

`Scripts/book.video.yaml`は「動いている」フレームに必要な要素のみを追加し、キャラクターの説明を重複させることはありません。ストーリー、キャプション、キャストの管理は、引き続きFountainが行います。

```yaml
stories:
  - id: p2
    name: biscuit-bounds-out
    duration_s: 4.0
    camera: "locked off, a hair of handheld settle, no pan"
    motion: >-
      the grass rustles and parts, then Biscuit bounds out of it straight toward
      Ellie — three or four bounding strides, ears flying, tail wagging hard …
    keying: none
```

```bash
kwik script run video_stories --frames    # stories.yaml, plan.json, requests/*.json, frames/*.png
kwik script run video_stories --check     # exit 1 if any of it is stale
```

以下の4つの派生データがすべて確定されます： `stories.yaml`（解決済みプロンプト）、 `plan.json`（順序、タイミング、マスター）、 `requests/<id>.json`（ショットごとのPOST用ボディ）、および `frames/<id>.png`（image-to-video用の16:9リファレンスフレーム）です。ビデオページの数値がそのようになっているのは、このリファレンスフレームがあるためです。ページは3:2ですが、インストールされているすべてのビデオモデルが6%の再構成許容範囲内で16:9を宣言しているため、フレームは承認されたアートからクロップされるのではなく、ブリードプレート上で再構成されます。

## このビルドは単なる再構築ではなく、一つの証明です。

`Scripts/build_book.sh`は9つのステップで構成されていますが、そのうちの3つは何も書き込みを行わず、以下のチェックのみを行います。

| ステップ | ～できますか？ | 証明します |
| --- | --- | --- |
| 1 | `upscale_plates` | 裁ち落としの基準となるクロップ範囲が存在します |
| 2 | `fountain2pages` | モデルとYAMLがFountainと一致しています |
| 3 | `create_layered_psd` | PSDとレイヤーごとのPNGは、YAMLの内容と一致しています |
| 3b, 3c | モデルを再度パスします `psd_thumbnails` | プレートのMD5が確定しました。パネルのプレビューは最新の状態です。 |
| 4 | `layers2lua` | Luaの内容は、同じYAMLと一致しています |
| 5 | `frame_proof` | すべてのレイヤーは、107/20の塗り足しを含む480 × 320のフレーム内に収まっています。 |
| 6 | `render_audio --check` | すべての宣言されたオーディオファイルが存在します |
| 7 | `asset_gate` | インストールされたPNGはソースと完全に一致しており、各PSDの `bg` レイヤーのハッシュ値は `png/bg.png` です。 |
| 8 | `overscan_check` | 作成されたバンドは、より大きなソースから切り出されたものであり、その反映ではありません。 |
| 9 | `video_stories --frames` | ビデオトラックは Fountain plus `book.video.yaml` と一致しています |

```bash
Scripts/build_book.sh            # rebuild everything
Scripts/build_book.sh --check    # write nothing; non-zero on any drift
```

`--check` は、プロジェクトにコピーする価値のあるゲートです。これにより「ツリーが正しく見える」という状態が終了コードへと変換され、エージェントが検証可能な唯一の形式となります。`kwik` が提供するスクリプトもこれと同じものであるため、ブックの `Scripts/` をチェックアウトすることなく、一連のシーケンスを実行できます。`kwik script run <name>` は組み込まれたセット（47個のスクリプト）を展開し、プロジェクトのルートを作業ディレクトリとして実行します。

## 各要素の詳細が記載されています

- ステップ2のレンダリング工程：[Generate: an image]({{% relref "/tutorial/generate_image" %}})
- 動画の生成：[Generate: a video clip]({{% relref "/tutorial/generate_video" %}})
- キャストのタグは次のようになります：[Generate: a Cast LoRA]({{% relref "/tutorial/generate_lora" %}})
- すべてのリポジトリはこちら：[Building a repository by hand]({{% relref "/oss/build" %}})
