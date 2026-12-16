---
title: "Cast LoRAを生成"
weight: 5
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 4f55c0533fa4cc6c
translated_at: "2026-12-16"
---

Cast LoRAは、キャラクターをページをまたいで同一に保つための仕組みです。これは特定の対象に対して学習された小さなアダプターであり、プロンプトに入力するフレーズではなく、バックエンドが管理する**番号**と**トリガーワード**によって呼び出されます。

参考文献は `biscuit-comes-home` の Biscuit と Ellie です。彼らに関する本書の記録は `Photoshop/biscuit/p2/page.model.md` にあります。

```text
### biscuit
- Cast: 16 · Trigger: biscuit_v1 · Mode: layered
### ellie
- Cast: 15 · Trigger: ellie_v1 · Mode: layered
```

| ドア | 状態 | 料金 |
| --- | --- | --- |
| 学習済みLoRA — `subject_ids` をレンダリングに使用する | **利用可能** | ローカル環境で無料で使用可能 |
| クラウド `cast_train` | **カタログ済み、ワーカーなし**: LoRA 1つにつき40クレジット (D13) ですが、APIが `503 tool_unavailable` を返して拒否するため、クレジットが消費されません | — |
| ローカルトレーニング — Guaardvark's Cast Library | **利用可能**（アップストリームプロジェクトの機能） | 無料、お使いのGPUで |
| ローカルトレーニング — RunPod LoRA トレーナー プラグイン | **利用可能** (アップストリームプロジェクトのプラグイン) | RunPodの請求書 |
| 学習に使用するデータセットのレイアウト | **利用可能** — `kwik script run cast_sheets --dataset` | 無料 |

## 具体的にどのような問題に対処しているのでしょうか？

3つの要素がセットになっていますが、テキストは1つだけです。

| レイヤー | Biscuitのバリュー | インストール先 |
| --- | --- | --- |
| キャストID | `16` | Castレジストリ：`book.yaml` → `cast.biscuit.subject_id`、またはモデルの`- Cast: 16` |
| トリガー | `biscuit_v1` | プロンプトに入力することなく、**バックエンドによって**適用される同一のエントリ |
| 説明 | *片方の耳が白く、ティール色のバンダナを首に巻いた、少し毛並みの荒いテラコッタ色の小さな子犬…* | プロンプト（テキスト形式） |

その使い分けこそが規律です。description（説明）はモデルに「何を描くか」を伝え、idは「誰の」バージョンで描くかを伝えます。プロンプトに `biscuit_v1` と入力しても、それだけでは何も起きません。それはテキストエンコーダーに対する魔法の言葉ではなく、レジストリキーなのです。

`book.yaml`プロジェクトでは、レジストリは単一のブロックとして管理されており、すべてのジェネレーター（`render_pages`、`cast_sheets`、`render_layered`、`identity_check`）によって読み込まれます。

```yaml
cast:
  biscuit:
    name: Biscuit
    kind: character
    subject_id: 16
    trigger: biscuit_v1
    description: a small scruffy terracotta-coloured puppy with one white ear, …
  porch:
    name: Farmhouse Porch
    kind: environment      # no LoRA, no trigger — an environment id must never be sent
```

`biscuit-comes-home` は `book.yaml` をコミットするわけではありません。そのキャストは Fountain タグから各 `page.model.md` へと生成されるため、ID はページごとに読み取れるようになっています。どちらのルートも、最終的にはレンダリングボディ内の `subject_ids` 配列に到達します。

```json
{ "prompts": ["<the page prompt>"], "subject_ids": [15, 16], … }
```

配列の指定がどちらか一方でも間違っていると、異なるブックが表示されてしまいます。キャラクターのIDが間違っていればエリーの顔が子犬に表示され、環境のIDを指定した場合はリクエスト自体が拒否され、IDが欠落している場合は1ページ目とは似ても似つかない一般的な犬が表示されます。

## LoRAの学習に使用されたデータセット

キャラクターシートを手動でレンダリングする必要はありません。`cast_sheets`はキャスト自身のsubject idからトレーニングセットを生成します。シート作成のための再学習は不要で、バックエンドによってトリガーが適用されます。

```bash
kwik script run cast_sheets --render              # 8 views per character, 1024x1536
kwik script run cast_sheets --assemble --dataset   # PSD from the views, plus datasets/<trigger>/
kwik script run cast_sheets --render hero          # one character only
```

Biscuitの8つのビュー。これがデータセットの元となるセットです（ブック内の `docs/evidence/cast_biscuit.png` を参照）：

{{<img src="./img/generate_cast_views.png" width="1000" class="popup-image">}}

8つのビューとその順番は固定されているため、2人のキャラクターのシートを比較することが可能です。

```text
face_forward, body_front, face_threequarter, body_threequarter,
face_profile, body_side, body_back, detail_outfit
```

`--dataset`は、トリガーごとに1つのディレクトリ（`datasets/biscuit_v1/`）を作成します。その中には`<view>.png`、`<view>.txt`（登録されたトリガーワードを含むキャプション）、および`dataset.yaml`が含まれています。このディレクトリはトレーナーへの入力となります。プロンプトの末尾にある不変条件（衣装1種類、ヘアスタイル1種類、パレット1種類、光の方向1方向、媒体1種類、フラットでニュートラルな背景、テキストなし、キャラクターが所有していない小道具なし）によって、データセットがトレーナーに2つの異なるキャラクターを学習させてしまうのを防いでいます。

`biscuit-comes-home`では、トレーニングセットは実在しますが、**パブリックリポジトリには含まれていません**。`datasets/`はgitignoredされています。これは、データセットが、それ自体が派生したキャストシートから作成されているためです。トリガー名はすべての`page.model.md`に残っているため、確認できるアーティファクトは画像ではなく、そのアイデンティティとなります。

## トレーニング：ローカル、および作成者

ローカルトレーニングは Kwik ではなく **Guaardvark** の機能であり、Kwik はその結果を処理します。どちらもアップストリームプロジェクトの2つのパスです。

- Guaardvark内の**Cast Library**（上記のIDが参照しているレジストリ）と、
- レンタルしたハードウェア上でトレーニングを実行し、アダプターを返却する **RunPod LoRA trainer** プラグイン (`plugins/runpod_lora_trainer/`)

プラグインが無効になっている場合、そのルートに対して `503` を返します。これは仕様であり、エラーではありません。セットアップと環境変数については、フォーク版の [Guaardvark]({{% relref "/oss/guaardvark" %}}) および [そのフォーク機能]({{% relref "/oss/guaardvark/cloud-plus" %}}) に記載されています。

クラウドでのトレーニングは、ラップトップで行うべき作業ではありません。D12では `cast_train` を標準的なクラウドジョブと呼び、D13では **LoRA 1つにつき 40 クレジット**と価格を設定しています。しかし、カタログの記載はワーカーの処理能力を追い越しています。現在では、`cast_train` を含むすべての非レンダリングツールは、保留状態になる前に拒否されます。

```json
{ "error": "tool_unavailable", "message": "cast_train has no worker yet; no credits were held." }
```

価格設定のプロセスは実在しますが、実装は行われず、問い合わせによって料金が発生することもありません。

## 使い方

`subject_ids: [16]`はAPI全体を指します。その後、他の画像と同様に、ブックがその結果を取り込みます。具体的には、`page.layers.yaml`におけるスプライトの配置、モデル内の`Cast:`行、そしてレンダリングされたボディです。同一性チェック（`Scripts/identity_check.py`）では、キャストシートとページのレンダリング結果を比較します。これにより、キャラクターの描画のズレが11ページに達する前に検知することができます。

## 次のステップはこちら

- `subject_ids`を消費する画像コール: [Generate: an image]({{% relref "/tutorial/generate_image" %}})
- キャラクターが配置されているページ: [Layers]({{% relref "/kwik_editor" %}})
- 価格一覧（1つのテーブル形式）: [The cloud](https://kwiksher.com/cloud-sandbox/guides/03-cloud/)
