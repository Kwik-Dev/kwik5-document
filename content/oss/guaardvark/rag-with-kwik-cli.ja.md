---
title: kwik-CLIを使用したRAG
weight: 38
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 433aefaef25c1f48
translated_at: "2026-12-16"
---

`kwik rag`は、CLIがguaardvarkに何かを生成させるのではなく、その**知識**を読み取る唯一の場所です。StudioのLibraryページ背後にあるローカルのリトリーバル・インデックス（ドキュメント、本マニュアル、クライアントの仕様書など）に対してクエリを実行し、該当する一節（または回答）とその引用元ファイルを表示します。

あえて機能を絞り込み、3つのサブコマンドのみで構成されています。アカウント作成や `localhost` を超えるネットワーク接続も必要ありません。また、guaardvark はオプションのままです。`kwik` の他の機能で必要になることはなく、`kwik setup` でもインストールされません。バックエンドが実行されていない場合、以下のすべてのコマンドは、ワンラインの診断としてエラーを返します。

## RAGの仕組みについて

すべてはお使いのマシン上で、4つのステージを経て完了します：

| ステージ | 動作環境 | デフォルト |
|---|---|---|
| 埋め込み | Ollama：1つのインストールにつき、1つの埋め込みモデル | `nomic-embed-text`, 768次元 |
| ストア | Postgresと`pgvector`を使用。 (index, dimension) ごとに1つのテーブルを作成 | `data_guaardvark_global_768` |
| 検索 | ハイブリッド — ベクトル検索とBM25キーワード検索を融合したもの | `alpha` 0.3は**ベクトル**の重みであるため、残りの0.7はBM25が担います。これはクエリごとに適応されます。 |
| 再ランク付け | 統合された候補に対するクロスエンコーダー | `BAAI/bge-reranker-v2-m3` |

クラウドチャットをオンにしない限り、クラウドAPIは使用されません。また、その設定はリトリーバル（検索）には影響しません。埋め込み（embeddings）とリランキング（reranking）は、どちらの場合もローカルで行われます。

> **ディメンションはテーブル名とカラムの型に組み込まれています。** ベクトルサイズが異なる埋め込みモデルに切り替えた場合、既存のテーブルが移行されるのではなく、新しいテーブルが作成されます。その結果、再インデックスを行うまでインデックス済みのデータはすべて表示されなくなりますが、UI上にはその旨の表示もありません。これがこのスタックにおける最も注意すべき点であり、[`kwik rag status`](#is-it-actually-working) が存在する理由でもあります。

## セットアップ

### 1. バックエンドを起動します

Guaardvarkは、FlaskバックエンドとGPUプラグインのサイドカーで構成されています。以下はその概要です：

```bash
./start.sh
```

**macOSでは5055**、**それ以外では5000**で応答します。macOSではAirPlayが5000を使用しているため、このポートは設定によるものではありません。以下のすべての`curl`では5055を使用していますが、macOS以外では5000に置き換えてください。以下の内容を確認してください：

```bash
curl -s http://localhost:5055/api/health
# {"status":"ok","version":"3.10.0","uptime_seconds":...,"index_loaded":true}
```

インストール方法については [Guaardvark]({{% relref "/oss/guaardvark" %}}) で説明しています。本ページでは重複した説明は行いません。

### 2. エンベディングモデル

インストールを行うたびに、`nomic-embed-text` が Ollama に取り込まれます。検索結果が何も表示されない場合は、インデックスの問題を疑う前に、まずデータが存在することを確認してください。

```bash
ollama list | grep nomic-embed-text            # nomic-embed-text:latest   0.27 GB
curl -s http://localhost:11434/api/embed \
  -d '{"model":"nomic-embed-text:latest","input":"test"}' | head -c 80
```

768個の数値が返される場合は、エンベディングの処理が正常に行われていることを意味します。

### 3. ドキュメントを入れます

マニュアルとしての有用性が高い順に並べた3つのルート：

**ファイルを1つアップロード** — アップロード後すぐにインデックスを作成します。

```bash
curl -X POST http://localhost:5055/api/files/upload \
  -F "file=@page.md" -F "folder_path=Kwik5_Docs" -F "auto_index=true"
```

フォルダはあらかじめ存在している必要があります（`POST /api/files/folder`）。名前にスペースが含まれる場合はアンダースコアに置き換えられます。`"Kwik5 Docs"`が作成され、`Kwik5_Docs`として保存されます。存在しない名前のフォルダへのアップロードはバリデーションエラーとなり、自動作成は行われません。

**ディレクトリツリーのインポート** — バックグラウンドで実行され、構造もそのまま保持されます。

```bash
curl -X POST http://localhost:5055/api/files/bulk-import \
  -H 'Content-Type: application/json' \
  -d '{"source_path":"/Users/you/docs","target_folder":"Kwik5_Docs","dry_run":true}'
```

まず `dry_run: true` で実行してください。インポートされる正確なファイル数が返されます。その後、`"dry_run": false` で再度実行し、ジョブの状況を確認してください。

```bash
curl -s http://localhost:5055/api/files/bulk-import/<job_id>/status
# {"status":"complete","stats":{"imported":356,"skipped":0,"errors":0,"queued_for_indexing":356}}
```

`source_path`には2つのルールが適用されます。どちらも強制されるルールですが、初めて触れる際には驚かれるかもしれません。

- 必ず**ホームフォルダ内**に配置してください（ドットで始まるディレクトリは、隠しフォルダとみなされ拒否されます）。
- 拡張子による**フィルタリングは行われません**。例えば、356個の `.md` ファイルと1,055個の `.png` ファイルが含まれるディレクトリを指定した場合、すべての1,411個のファイルがインポートされ、すべての画像がビジョンパイプラインに送られます。まず、インポートしたいテキストをステージングしてください：

```bash
rsync -a --include='*/' --include='*.md' --exclude='*' \
  ~/kwik5-document/content/ ~/kwik5-docs-md/
```

**既存のデータの再インデックス** — `folder_ids` または `document_ids` を使用して `POST /api/index/bulk` を実行します（空のボディは拒否されます）。埋め込みモデルを変更した後や、インデックスから漏れた行を取り込む際に使用してください。

### 4. 実際に動作していることを確認する {#is-it-actually-working}

信頼すべき指標はヘルススコアではなく、**ベクターの行数**です。バックエンドが `health_level: excellent` や `health_score: 1.0`、あるいは「問題なし」と報告していても、実際には1つのチャンクが保持されている可能性があります。

```bash
curl -s http://localhost:5055/api/rag-debug/system-health \
  | python3 -c 'import json,sys; d=json.load(sys.stdin)["data"]["index_stats"]["cached_indexes"]["global"]["vector_store"]; print(d["table"], d["rows"], "rows", d["embed_dim"], "dims")'
```

```
data_guaardvark_global_768 2910 rows 768 dims
```

1チャンクあたり約1つの`rows`があり、数百の`documents`が存在する場合は、コーパスがあることを意味します。一方で、応答の内容がどうであれ、`rows: 1`はコーパスがないことを意味します。

> **`STORED`は`INDEXED`ではありません。** ドキュメントがライブラリ内にある場合、その`index_status`は`STORED`と読み取られます。これらは検索対象として意図されたものではなく、インデックスの外に312個存在していても問題ありません。ベクトルを持っているのは`INDEXED`行のみです。再インデックスによって`STORED`を「修正」しようとしないでください。代わりに、真の不整合である`INDEXED`から`rows`を差し引いた値を確認してください。

## 実践例：このマニュアルのインデックス作成

`kwik5-document`は、356個のMarkdownファイル（テキスト量1.3 MB）と1,055個のスクリーンショットで構成されています。インデックス作成は文章のみに限定してください。キャプションのテキストは、それを埋め込んでいるページ内に既に存在するため、ビジョンパイプラインを使用して取得しても、GPUの稼働時間を無駄にするだけになります。

```bash
# 1. stage the text, keep the tree
rsync -a --include='*/' --include='*.md' --exclude='*' \
  ~/GitHub/kwik5-document/content/ ~/GitHub/kwik5-docs-md/

# 2. create the target folder (name is normalised to underscores)
curl -X POST http://localhost:5055/api/files/folder \
  -H 'Content-Type: application/json' -d '{"name":"Kwik5 Docs","path":"Kwik5 Docs"}'

# 3. dry run, then import
curl -X POST http://localhost:5055/api/files/bulk-import \
  -H 'Content-Type: application/json' \
  -d '{"source_path":"/Users/you/GitHub/kwik5-docs-md","target_folder":"Kwik5_Docs","dry_run":false}'
```

CPUを使用しても、わずか数分で356個のドキュメントから**2,910個のチャンク**が生成されました。これは1ページあたり約8個となり、`chunk_size` 1000 / `chunk_overlap` 200 の計算式に基づいたドキュメントのページあたりの数値とほぼ一致します。インポーターはディレクトリ構造を維持するため、フォルダ構成はマニュアルの構成（`Kwik5_Docs/kwik_editor`、`Kwik5_Docs/kwik_CLI`など）をそのまま反映します。

Markdownは文章単位ではなく、**構造的**にチャンク化されます。各チャンクには`parsed_by: markdown_sections`とセクションパスが含まれているため、ヒットした際に見出しが失われることなく`Section: Classes > --color / --dummy-color`として読み取られます。これに設定は一切不要です。スプリッターが自動的に`.md`を認識して処理します。

インデックス作成後は、マシンのどのリポジトリからでもマニュアルを引用できるようになります。これこそが本ツールの目的です。

## Kwik-CLIでの使用方法

プロジェクトを作成する必要はありません。`kwik rag`は`kwik help`や`kwik request`と同様に、どのディレクトリからでも動作します。

### `kwik rag search` — パッセージ、モデルなし

```bash
kwik rag search "how do I add a layer with a class" --limit 3
```

```
==> 1. put.md  (score 0.727)
    Document: put.md. Section: PUT > create a new layer > attach a new class.
==> 2. layer_add.md  (score 0.725)
    Document: layer_add.md. Section: Classes > `--color` / `--dummy-color`.
==> 3. book_page.md  (score 0.724)
    Document: book_page.md. Section: Adding more layers later.

3 passage(s) from http://localhost:5055
```

パスに言語モデルを含まないリトリーバル・エンドポイントです。応答速度は0.5秒と高速で、決定論的であり、スクリプトから実行できる唯一のモードです。`--json`は、同じ行に加えて`node_id`、`chunk`、およびリトリーバル時間を返します。

```bash
kwik rag search "page navigation" --limit 2 --json | jq -r '.results[] | "\(.score) \(.source)"'
```

`search "blend mode"`と`search blend mode`はどちらも同じ質問です。単語が連結されています。

### `kwik rag ask` — 出典付きの回答

```bash
kwik rag ask "what does the exporter do with blend modes"
```

```
Kwik supports specific Photoshop blend modes: Normal, Multiply, Screen, and Linear Dodge.
If a blend mode is used that is not included in this list, the layers must be merged in
Photoshop; otherwise the image rendered in the Simulator will not match the one in Photoshop.

sources:
  blend_mode.md  (score 0.715)
  exporter.md  (score 0.653)
```

回答は、アクティブなチャットモデルによって作成されます（§ *Askは検索ではありません*）。

### `kwik rag status` — バックエンドは稼働していますか？インデックスは実在しますか？

```bash
kwik rag status
```

```
==> Guaardvark 3.10.0 at http://localhost:5055
    vectors: 2910  documents: 356  dims: 768
 ok knowledge base has content
```

インデックス内のチャンクが10個未満の場合、終了コード5が返されます。これは「プロセスが実行中であること」と「検索対象が存在すること」は異なる概念であり、`search` が意味を持つのは後者のみであるためです。

### エンドポイント

解決順序：最初に一致したものが適用されます。

1. `--url`
2. `GUAARDVARK_URL`
3. CLIのサポートディレクトリ内に保存された`rag.json`
4. macOSでは`http://localhost:5055`、それ以外の環境では`http://localhost:5000`

```bash
kwik rag status --url http://192.168.1.20:5055     # a box on the LAN
GUAARDVARK_URL=http://localhost:5000 kwik rag search "font" --limit 1
```

### 終了コード

| コード | 意味 | 次のステップ |
|---|---|---|
| 0 | 質問がありました | — 結果なしの状態でも、依然として0です |
| 1 | 使用方法 — クエリがありません。不明なサブコマンドです。 | 使用方法のブロックを確認してください |
| 4 | バックエンドに接続できません | 開始するか、あるいは `--url` を渡します |
| 5 | 応答があったものの拒否された（404/503）、またはインデックスが空の状態です | `kwik rag status` |

404エラーは、バックエンドのオフラインとは別に報告されます。これは、そのポートで何らかのプロセスが待機しており、リクエストされたルートではないことを意味します。通常、古いGuaardvarkや、5055/5000ポートを使用している無関係なサーバーが原因です。

## 「Ask」は検索ではありません

`search` はコーパスの内容を返します。一方、`ask` はコーパスの内容に基づいてモデルに回答を「作成」させるもので、コーパスの中に答えが含まれていない場合でも、モデルは回答を作成します。

これは仮定の話ではありません。「kwikでページナビゲーションを作成する方法」と検索すると、**ブックの作成**に関する適切な解説が表示されます。これは `kwik_CLI.md` と `kwik_editor.md` をソースとしていますが、このマニュアルのナビゲーションページはまだスタブ（未完成の状態）であるためです。

```yaml
title: (TODO)Navigation Thumbnails
```

リトリーバルは正常に動作しました。3つのナビゲーションファイルすべてが検出されており、そのうちの1つはTODOリストです。その後、シンセシスは最も近い適切なテキストを参照しました。`search`を表示していれば、スタブとコンポーネント名が表示されていたはずであり、それが実態です。

それでは：

- **デフォルト設定：`search`** — スクリプト作成、エージェント、または要約よりもソースの内容を優先して確認したいあらゆる質問に。
- 散文が必要で、かつコーパスがそのトピックを網羅していることがわかっている場合は、`ask` を使用してください。
- 高スコアのソースが存在しない状態で、自信満々な `ask` の回答があったとしても、それを回答として扱うのではなく、コーパスのギャップとして扱ってください。

## 制限事項

- **単一のグローバルインデックス。** プロジェクトごとにAPI内に独自のテーブルが作成されますが、`kwik rag` はグローバルインデックスを照会します。これには `--project` はありません。
- **フロントマターがインデックスされています。** 各ページのYAMLヘッダーはそれぞれ独立した小さなチャンクとして扱われるため、`search` はテキスト全体が `title:` および `weight:` であるヒットを返すことがあります。これは実害はありませんが、スコアの低いヒットが空のように見える原因となります。
- **Rerankingにはcross-encoderのインストールが必要です** (`BAAI/bge-reranker-v2-m3`, 2.3 GB, Apache-2.0, *Settings → Knowledge*から取得されます。検索では取得されません)。これがない場合、順序はベクトルとキーワードの要素のみによって決定されるため、実用には問題ありませんが、精度は明らかに低下します。
- インデックスはマニュアルのバージョンと同期されていません。ページを編集しても再インデックスは行われないため、変更したファイルを再アップロードするか、`POST /api/index/bulk` する必要があります。インデックスが古いと、ページ内に存在しない文章が引用されてしまい、それが古い状態であることも判別できません。
- **一度にGPUを使用できる重量級モデルは1つのみです。** エンベディング処理とビデオレンダリングは互いにキューとして待機状態になるため、バッチ処理の最中ではなく、開始前にコーパスのインデックス作成を完了させておいてください。

## 関連事項

- [Guaardvark]({{% relref "/oss/guaardvark" %}}) — バックエンドとそのフォーク、そしてドキュメントが独自のレポジトリに存在する理由について
- [すべてをローカルで実行する]({{% relref "/oss/local" %}}) — ブックのパイプラインをローカルの Guaardvark に向けるための変数です。
- [CLIリファレンス]({{% relref "/kwik_CLI" %}}) — `kwik request`、汎用的なHTTPエスケープハッチである`kwik rag`の基盤となっています。
