---
title: "画像を生成"
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c3a0fadfb6e54b8f
translated_at: "2026-12-16"
---

要約ではなく、実際に作業を行った例です。以下のすべてのファイルと数値は公開されているブック [`Kwik-Dev/biscuit-comes-home`](https://github.com/Kwik-Dev/biscuit-comes-home) に含まれており、各アーティファクトの横にはその出所が記録されているため、ソースを開いて内容を確認することができます。**手順を進めるために、何かを生成する必要はありません** — 2ページのプレートは確定済みであり、そのmd5も記載されています。

| ドア | 状態 | 料金 |
| --- | --- | --- |
| `kwik script run render_pages` → あなたの Guaardvark | **利用可能** | 無料、ご自身のGPU（D2）を使用 |
| GuaardvarkでHTTP/MCPを直接利用 (`generate_image`) | **利用可能** | 無料 |
| `kwik cloud render --kind plate` (クラウド `cast_render`) | **利用可能** | 画像1枚につき2クレジット (D13) |

有料版はあくまで選択肢の一つであり、唯一の手段ではありません。ローカルでの生成は無料かつオフラインで行えます。ローカル環境で処理が間に合わない場合にのみ、クラウドが活用されます（D14）。

{{<img src="./img/generate_plate.jpg" width="800" class="popup-image">}}

このページで紹介しているプレート：`Photoshop/biscuit/p2/art/bg.png`。キャラクターが**一切含まれていない**ファームハウスのポーチの画像で、このページ用に1200 × 800にリサイズされています。1920 × 1280のオリジナル版はリポジトリに格納されており、そのmd5は本ページの最後に記載されています。

## モデルがプロンプトを保持します

`Photoshop/biscuit/p2/page.model.md`はFountainスクリプトから生成される1ページ分のテクニカルモデルです。これには、プロンプト、レンダリング設定、キャスト、およびプロベナンスラインが含まれます。

```text
- model: zimage-turbo · style: artistic · auto_enhance: false
- subject_ids: [15, 16] · size: 1536x1024 → upscale 1920x1280 → bg 2776x1440
- triggers applied by the backend, never typed by hand: biscuit_v1, ellie_v1
```

2つのブロックはプロンプトであり、互換性はありません。

| ブロック | ～と一緒に送信 | 生成します |
| --- | --- | --- |
| `## Prompt` | `subject_ids: [15, 16]` — キャストLoRA | キャラクターが描かれた合成画像 |
| `## Plate Prompt` | `subject_ids: []` — キャストなし | キャラクターを除去した**背景プレート** |

ページのイラストはレイヤー構造になっているため、プレートが `art/bg.png` となります。キャラクターはキーが設定されたスプライトとして読み込まれます。プレートのプロンプトに「setting only（背景のみ）」と記載され、キャラクターの名前が含まれていないのはそのためです。プレートのレンダリングにキャラクターのLoRA IDを含めてしまうと、壁紙の中に2人目のBiscuitが現れてしまうからです。

プレートとスプライトが、読者が目にするページです。ここに表示されているキャラクターは、上のレンダリング画像の一部ではなく、その上に配置されたキー付きのスプライトであり、キャプションはレイヤーです。

{{<img src="./img/generate_page.jpg" width="384" class="popup-image">}}

これは384 × 256でコミットされた`Photoshop/biscuit/p2/thumbnail.jpg`であり、リポジトリ内で構成されたページをフルビューで確認できる唯一のデータです（レイヤー化された`.psd`および各レイヤーのPNGは、派生データとしてgitignoredされています）。

## リクエスト

`kwik script run render_pages p2`は、モデルの読み込み、送信、ポーリング、インストールまでの一連のプロセスをすべて行います。GPUのリソースを一切消費せずに、実際に送信される内容を正確に確認するには（この方法では、アートが既に存在している場合でも、出力やレンダリングは一切行われません）：

```bash
kwik script run render_pages p2 --force --dry-run
```

Guaardvarkのバッチルート `POST /api/batch-image/generate/prompts` を通じて構築されるボディ：

```json
{
  "prompts": ["<the page.model.md ## Plate Prompt block>"],
  "model": "zimage-turbo",
  "style": "artistic",
  "width": 1536,
  "height": 1024,
  "auto_enhance": false,
  "negative_prompt": "text, lettering, watermark, signature, logo, title, words, letters, duplicate characters, extra limbs, deformed hands",
  "subject_ids": [],
  "display_name": "<book.yaml book> p2"
}
```

`subject_ids`は`## Characters`の下にある`- Cast: <n>`行から解析されます。また、バックエンドに送られるのは*キャラクター*のIDのみです。環境（environment）の対象にはLoRAもトリガーも設定されていないため、そのIDを渡すとキャストパイプラインによってリクエストが拒否されてしまいます。トリガー（`biscuit_v1`、`ellie_v1`）はプロンプトに入力する必要はありません。バックエンドがIDに基づいて自動的に適用します。

返信されるのは画像ではなく、バッチIDです。

```text
  p2: batch Batch_… 1536x1024 model=zimage-turbo style=artistic auto_enhance=False subject_ids=[]
    Batch_…: processing 0/1
    Batch_…: completed 1/1
```

ポーリングは `GET /api/batch-image/status/<batch_id>` です。パイプラインは `completed`、`complete`、`failed`、または `cancelled` で停止し、`completed` 以外のものは、処理の遅延ではなく失敗として扱われます。エージェントからは、同じ「送信してポーリング」という動作が `generate_image` と `get_generation_status` になります。

## 動作の確認： `kwik cloud wait`

クラウドへのアクセスは、コマンドを2つ実行するだけです。まずsubmitを実行し、次にその経過をwatchします。

```bash
kwik cloud render --book biscuit --page p2 --kind plate --scene /tmp/render-scene.json
kwik cloud wait <job_id>
```

レンダリングにはHTTPリクエストの制限時間を超える時間がかかるため、ジョブがキューに追加されるとすぐに`render`が返されます。2つ目のコマンドが表示するのは、ポーリングによるローディング表示ではなく、ワーカー自身による作業の進捗状況です。

```text
job_memwh4bbf07368e9  queued 0:06
job_memwh4bbf07368e9  warming 0:26 · pipeline
job_memwh4bbf07368e9  rendering 0:38 · step 1/9
job_memwh4bbf07368e9  rendering 0:41 · step 3/9
job_memwh4bbf07368e9  rendering 0:45 · step 6/9
job_memwh4bbf07368e9  rendering 0:48 · step 8/9
job_memwh4bbf07368e9  uploading 0:51
 ok job_memwh4bbf07368e9 settled in 0:55 · 2 credits
    output: https://kwik5-cloud-api-stage.kwiksher.workers.dev/art/job_memwh4bbf07368e9.png
```

このログは、編集されたモックアップではなく、実際のステージレンダリング（`docker.io/kwiksher/kwik-render:92eebba`、2 クレジット）です。以下の4つのパートに分けてご確認ください。

| 行 | ワーカーの動作内容 | カウントできますか？ |
| --- | --- | --- |
| `queued` | ジョブはRunpodのキューに入っていますが、まだワーカーによって処理が開始されていません。 | いいえ — 時計の合図だけが唯一のシグナルです |
| `warming · pipeline` | コールドワーカーがモデルをロードしています。12.5 GBのウェイトのロードには、ここでは20〜35秒かかります。 | いいえ — シャード数は `transformers` に属していますが、これにはコールバックが公開されていません。 |
| `rendering · step k/N` | サンプラー独自のステップカウンター：`N` = モデルが要求したステップ数（`zimage-turbo`の場合は9） | はい、これがパーセンテージです。 |
| `uploading` | PNGがバケットに書き込まれています。 | いいえ |
| `settled · 2 credits` | 台帳に請求が行われました。`output` がアーティファクトです。 | — |

数値はCLIによる推測ではなく、ワーカーから取得されます。実行中、ワーカーはジョブ専用のアーティファクトバケットに小さな `progress/<job_id>.json` (`stage`, `label`, `done`, `total`, UTCタイムスタンプ) を書き込み、`GET /v1/jobs/<id>` はジョブが実行されている間に書き込まれた最新のデータを返します。30秒間進展がないプログレスオブジェクトは `(no progress 96s)` として通知されます。これは、時計では判断できない唯一の情報です。

ターミナル上では行がその場で書き換えられるため、スクロールバックを埋めることなく経過時間がカウントアップされます。パイプを使用してログファイル、`tee`、またはCIへ出力する場合、同じコマンドが各ステージやステップごとに1行ずつ出力します。これは上記の形式と同じです。マシンに対しては、`--json`がポーリングごとに1つのイベントを生成し、最後に`done`を出力します。

```json
{"event":"progress","job_id":"job_memwh4bbf07368e9","stage":"rendering","label":"step","done":6,"total":9,"elapsed_s":45}
{"event":"done","job_id":"job_memwh4bbf07368e9","state":"settled","credits_charged":2,"output_url":"…"}
```

> **どのエンドポイントであるかについて。** 上記のログは `docker.io/kwiksher/kwik-render:92eebba` の **stage** 環境のものです。これは `output` のホストです。本番環境のエンドポイントには独自のタグが付与されているため、`output` ホストは異なり、同じビルドに移行されるまでは、`wait` にステートワードとクロックがステップカウンターなしで出力されます。`warming` はマシン間で最も変動する数値です。`idle_timeout` は 20 秒であるため、ブックをページごとにレンダリングする場合、モデルのコストはページごとではなく、一度だけ支払う形になります。

## プレートは引き伸ばしではなく、クロップです。

ページフレームは1920 × 1280ですが、デバイスが認識しているプレートは2776 × 1440です。これら2つの状態を変換する方法は2通りありますが、正当な方法は1つだけです。

- ミラーリングや拡張によって、不足している428 px / 80 pxを補完してください。補完されたバンドはすべて、読者がすでに目にしているピクセルの繰り返しです。なお、ミラーリングによる「タイル状の配置（tiling）」が、「2つ目のコテージ」という欠陥を引き起こした原因です。
- 承認されたコンポジションを**一度**拡大し、その拡大した画像から両方のサイズをクロップします。

`kwik script run upscale_plates` が2番目に行い、その結果は決定論的です：

```text
art/bg.png       1920x1280               the page frame, as rendered
art/bg-large.png 2776x1852               one enlargement — the smallest even-height source whose
                                         centre 2776x1440 still contains the full page frame
png/bg.png       2776x1440               centre crop of bg-large.png — the bleed plate
                                         page plate 1920x1280 = its own centre, pixel for pixel
```

どちらのサイズも同一の大きなソースを同心円状にクロップしたものであるため、オーバースキャン部分は承認されたアートの実際のピクセルであり、繰り返し部分は存在しません。`bg-large.png` と `png/` は派生ファイルであり、gitignored に設定されています。これらはリポジトリには含まれていないため、必要に応じて再生成してください。

## ご自身でご確認ください

リポジトリ内のプレートは、バイト単位で完全に一致するレンダリング結果です：

```bash
curl -sSLO https://raw.githubusercontent.com/Kwik-Dev/biscuit-comes-home/main/Photoshop/biscuit/p2/art/bg.png
ls -l bg.png     # 3748705 bytes
md5 bg.png       # c641035fe5fee208e3d0789224a0e391   — the md5 page.model.md records
```

`Scripts/asset_gate.py`によってチェーンの残りの部分が証明されます。つまり、PSDの`bg`レイヤーと、Simulatorが実際にロードするPNGの両方が`png/bg.png`のハッシュ値と一致しなければなりません。これにより、片方だけが編集されたプレートは、出荷されるのではなく、ビルドエラーとして検出されます。

## 次のステップはこちら

- クラウドレンダリングの仕組みと、2クレジットで購入できるもの：[The cloud](https://kwiksher.com/cloud-sandbox/guides/03-cloud/)
- パイプライン独自のゲートとビルド：[リポジトリを手動でビルドする]({{% relref "/oss/build" %}})
- このページが読み込むモデルのソース：[One script, every asset]({{% relref "/tutorial/generate_pipeline" %}})
- `subject_ids: [15, 16]`が「この女の子」と「この子犬」であることを定義します：[Generate: a Cast LoRA]({{% relref "/tutorial/generate_lora" %}})
