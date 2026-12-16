---
title: "効果音を生成"
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 4e2a94e2c988e902
translated_at: "2026-12-16"
---

正直なところ、**Kwikにはローカル・クラウドを問わず、効果音生成機能は備わっていません。** そのため、このセットの中でこのページが最も短いものとなっています。ブックにおけるSFX（効果音）は、ユーザーが用意したファイルから再生されます。以下に記載されている内容は、すべて現時点ではコード化されていない決定事項、あるいは今すぐ利用可能な回避策です。

| door | state | notes |
| --- | --- | --- |
| `kwik sfx`, `kwik music`, `kwik cloud tts` | **構築ではなく、決断を** | 動詞が存在しません。`kwik help`には記載されていません。 |
| 厳選されたCC0のSFXライブラリを、`kwik setup`からお届けします | **構築ではなく、決定** | D15ではデフォルトはライブラリであると記載されていますが、`kwik setup`では現在、4つのツールチェーンバイナリについてのみ確認が求められており、メディアに関する確認は一切ありません。 |
| クラウドSFX | **Open** | v1 (D15) ではクラウドで SFX が生成されません。また、`sfx` ツールもカタログに登録されていません。 |
| GuaardvarkのAudio Foundryを通じた、ローカルのStable Audio Open | **利用可能**（オプトイン形式） | 47秒の容量、44.1 kHz; `AUDIO_FOUNDRY_SAO_MPS=1`の背後でCUDAまたはMPSを使用 |
| ナレーション (Kokoro TTS, `/generate/voice`) | **Available** | ローカル、無料：`kwik script run render_audio --generate` |
| ご自身で追加したWAVファイル | **Available** | すべてのブックに、今日の答えを。 |

## リファレンスブックの実際の内容

`biscuit-comes-home`の2ページ目で`Photoshop/biscuit/p2/page.audios.yaml`内の2つのオーディオファイルを宣言していますが、パイプラインではそのうちの1つだけが生成されました：

```yaml
- name: narration_p2.wav
  description: Then the grass rustled, and a little golden puppy came bounding out, straight toward her.
- name: sfx_p2_grass_rustling_small_paws_drumming.wav
  description: grass rustling, small paws drumming
```

`page.model.md`は2つ目の項目について、**生成されません**と端的に述べています。*"placeholder: the SFX/music backend is CUDA-only on this machine; declared for phase 3"*（プレースホルダー：このマシンではSFX/音楽のバックエンドはCUDA専用です。フェーズ3用に宣言済み）という内容です。これがKwikのブックにおけるSFXの全容です。宣言自体は実在しますが、ファイルはプレースホルダーであり、自動生成されることはありません。SFXが欠落しているブックでもビルドは失敗しませんが、意図したよりも音量が小さくなります。そのため、単に削除するのではなく、プレースホルダーとして記述されているのです。

## ナレーションは、存在するオーディオパスです。

```bash
kwik script run render_audio --generate   # render every page's missing narration
kwik script run render_audio --check      # verify every declared narration file exists
```

`page.audios.yaml`を読み取り、ナレーションテキストをGuaardvarkのAudio Foundry (Kokoro TTS, `/generate/voice`) へ送信した後、YAMLで指定された通りのファイル名で`Solar2D/App/<book>/assets/audios/`に書き込みます。フォーマットは**WAV、モノラルPCM**です。Solar2Dが直接読み込むため、非可逆圧縮の工程は一切ありません。同一ファイル内のSFXおよびミュージックのエントリは、実際に*記録されている*もののみが報告され、捏造されることはありません。

## カードをお持ちの場合は、ご自身で生成することも可能です

Stable Audio Openは、ローカルで動作するジェネレーターです（D15）。これはguaardvarkのAudio Foundry上で動作し、最大**47秒**までの生成に対応していますが、デフォルトのパスには意図的に含まれてい**ません**。

- Community LicenceはOSIの定義に基づくものではなく、収益の上限が設定されています。
- 汎用的なワンショット音源には、テイクごとに異なる音のドアを使うよりも、サンプルライブラリを使用する方が適しています。
- GPUを必要としないからこそ、ブックの作成において「何もインストールする必要がない」という言葉が真実となるのです。

Apple Siliconでは実験的な機能としてオフになっています。試すには `AUDIO_FOUNDRY_SAO_MPS=1` を設定してください。その際、パイプラインでは使用されないものとして想定してください。ミュージックベッドは別の扱いとなり、ナレーションと同様にメーター制が適用されます。ACE-Stepでは、開始ごとに1クレジットが消費され、最大240秒（D15）までとなります。

## 本日の作業内容

ファイルをランタイムの検索パスに配置し、宣言を行ってください。

1. `sfx_p2_grass_rustling.wav`を`Solar2D/App/<book>/assets/audios/`にドラッグ＆ドロップ — **WAVワンショット、3秒以下** ([Media specs](https://kwiksher.com/cloud-sandbox/guides/05-media-specs/)のフォーマット規則に従ってください)
2. `Photoshop/<book>/<page>/page.audios.yaml`の各ページごとに、ランタイムで使用される名前と、そのサウンドの短い説明を一行添えて記述してください。
3. ビルドを再実行して宣言が書き出されたページに反映されるようにし、`kwik script run render_audio --check`で確認してください。

CC0のサンプルライブラリは、そのファイルとして非常に適したソースです。D15ではこれをデフォルトとして提供する予定です。現在と将来の違いはメニューにあり、フォーマットにはありません。

## 次のステップはこちら

- すべてのメディアクラスのフォーマットと再生時間のルール：[Media specs](https://kwiksher.com/cloud-sandbox/guides/05-media-specs/)
- それを生成するためのローカルバックエンド：[Guaardvark]({{% relref "/oss/guaardvark" %}})
- 宣言されているもののファイルが存在しない場合のパイプラインの動作：[手動でのリポジトリ構築]({{% relref "/oss/build" %}})
