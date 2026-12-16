---
title: "Photoshop エクスポーター"
chapter: true
weight: 23
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 77d96807843dd55e
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** `kwik exporter` (SPEC.md §28) に基づき、`lua/lib/exporter.lua` にメールボックス、`host/exporter.go` にホストバインディングを実装しています。

**Kwik ExporterはPhotoshop UXPプラグインです。** UXPでは、プラグインにWebSocketの*クライアント*機能は提供されますが、`fetch`や`XHR`といった機能はあっても、**リスナー（待ち受け）機能はありません**。HTTPサーバーをホストするにはC++のハイブリッドプラグインが必要になるため、パネルは常にクライアントとして動作し、CLI側から接続を開始する必要があります。

パネルをCLIのHTTPクライアントにすると、ループバック、ポート、トークン、およびディスカバリーファイルのために`network.domains`の権限が必要になり、さらにUXPのバージョンに依存するlocalhostの挙動も引き継ぐことになります。**ディレクトリであれば、それらのコストは一切かかりません。**

パネルにはすでに `localFileSystem: "fullAccess"` が保持されているため、CLI が**コマンドファイルを書き込み**、パネルが**結果ファイル（メールボックス）を返信**します。

> これは [`kwik interact`]({{% relref "/kwik_CLI/interact" %}}) （Simulator がエンドポイントをホストする場合）と同じ動作ですが、各サイドが「物理的に何ができるか」に基づいてロールが選択されます。
>
> ワイヤ契約は **`kwik5-exporter`** リポジトリ内の `PROTOCOL.md` に定義されています。パネル側にハード制約があるため、プラグインがその管理権限を持っています。

## 2つのレイヤー、1つの動詞カタログ

| レイヤー | 〜の間 | キャリア |
|---|---|---|
| **メールボックス**（トランスポート） | CLI ⇄ パネル | `<root>/.kwik/exporter/{outbox,inbox}/<id>.json`および`plugin.json` |
| **HTTP API**（オプション） | ユーザー / エージェント / ツール ⇄ CLI | ループバック上の `kwik exporter serve` |

どちらも同じ動詞、同じコマンド/結果のエンベロープ、そして同じエラーコードを使用しているため、どの経路で届いたとしても、その動詞が意味する内容は同一です。

### メールボックス

`kwik exporter …`が`outbox/cmd-<hex>.json`を書き込みます。パネルがポーリング（約250 ms–1 s）を行い、動詞を実行して`inbox/cmd-<hex>.result.json`を書き込み、**コマンドを削除します**。書き込みは一時ファイルを作成してからリネームする方式であるため、不完全なファイルが読み込まれることはありません。

また、このパネルはポーリングのたびに `plugin.json` の**ハートビート**を書き換えます。

> **「拡張機能は利用可能です」とは、ハートビートが30秒以内であることを意味します** — パネルは、開かれるまで存在しません (`loadEvent: "use"`)。

デーモンは存在しません。コマンドの実行ごとに、コマンドの書き込みとその結果の待機を直接行います。ブロッキングコマンドは**タイムアウト時に自身のコマンドファイルを削除する**ため、実行が遅れたパネルによって、すでに失敗が通知されたエクスポートが再実行されることはありません。

**Photoshopは必須ではありません。** 実行しておく必要があるのはパネルのみです。また、CLIの動作にPhotoshopを起動しておく必要はありません（起動状況は報告されます）。`kwik exporter launch`は、Simulatorの解像度形状を再利用してPhotoshopを起動します。

## コマンド

```text
kwik exporter status [--json]
kwik exporter verbs  [--json]
kwik exporter ping   [--wait <s>]
kwik exporter run <verb> [--arg k=v ...] [--wait <s>] [--dry-run] [--json]
kwik exporter export <page>... [--images] [--code] [--thumbnails] [--all] [--wait <s>]
kwik exporter publish [--images] [--code] [--thumbnails] [--wait <s>]
kwik exporter code [--skip-scenes] [--wait <s>]
kwik exporter images [--selection-only] [--wait <s>]
kwik exporter result <id> [--json]
kwik exporter launch [--path <Photoshop.app>]      (a one-off: not remembered)
kwik exporter serve [--port <n>] [--json]
```

### パネルの名前に基づいたパネルメニュー

```text
kwik exporter open <folder>            (Photoshop Files ▸ Open; a History entry is one)
kwik exporter history                  (the History tab)
kwik exporter project open <root>      (Settings ▸ Select Folder)
kwik exporter project show [root|book]
kwik exporter project new <dest> [--orientation <o>] [--book <b>] [--with-sample]
kwik exporter book select <path>       (Solar2D Project ▸ Select Book)
kwik exporter book new <name>          (Settings ▸ New Book)
```

これらは**新しい機能**ではありません。それぞれが動詞に対する簡略化されたエイリアスです。パネルの操作に慣れている人が、CLIを使用するためにわざわざ動詞の名前を覚える必要はありませんし、逆に動詞を知っている人が、これらの存在を意識する必要もありません。`open` は履歴のエントリもカバーしています。なぜなら、エントリそのものが PSD のフォルダパスだからです。

### `config` — `kwik.json`：鶏と卵のパラドックスを打ち破るファイル

それ以外のすべての機能を利用するには、パネルを**ロードし、ポーリング状態にする**必要があります。Photoshopを起動した直後の状態では、パネルは前回ピッカーが保持していたフォルダを開こうとしますが、スクリプトからピッカーをクリックすることはできません。そのため、パネルは起動時に自身のUXPデータフォルダ内にある **`kwik.json`** を読み取り（その後2秒ごとに監視します）、Photoshopが起動する前に `config write` がそこに書き込みます。

```text
kwik exporter config                        the folders the panel will open
kwik exporter config write [--book <b>] [--psd <path>] [--root <path>]
kwik exporter config clear                  forget them
                       [--data-dir <PluginData> | --storage <UXP/PluginsStorage>] [--json]
```

```bash
$K exporter config write           # this project → every panel folder found
# start Photoshop, open Window ▸ Extensions ▸ Kwik Exporter
```

ファイル（スキーマ所有者: `kwik5-exporter/src/exporter/protocol.ts`, `parseConfig`）は

```json
{ "version": 1, "updatedAt": "…", "root": "…", "psdFolder": "…", "book": "…", "bookFolder": "…" }
```

**`root`のみが必須項目です** — パネルはこの項目から2つのフォルダを導き出します — また、パスは必ず**絶対パス**で指定してください。相対パスの場合、UXPはPhotoshopの作業ディレクトリを基準に解決してしまうためです。`config write`はプロジェクトが参照可能な内容（`--book`、次にマニフェスト、次に`main.lua`内の`env.book`、そしてディスク上の唯一のブック）を記録し、推測してフォルダを埋めるのではなく、不明な場合はフォルダを空のままにします。

> Not to be confused with `kwikconfig.json`, the **per-psd-folder** file the panel itself maintains (the psd list, the ignored psds, the output path). `kwik.json` says *which* folders to open; `kwikconfig.json` is what lives inside one.

フォルダを計算できませんでした。検出されたもののみを表示します：UXPはプラグインデータを以下に保存しています

```text
<PluginsStorage>/<HOST>/<app version>/<channel>/<plugin id>/PluginData
# macOS    ~/Library/Application Support/Adobe/UXP/PluginsStorage
# Windows  %APPDATA%\Adobe\UXP\PluginsStorage
# WSL      the Windows one, above, seen through /mnt/c
```

Photoshopのバージョンとインストールチャネル（`External` = Creative Cloud、`Developer` = UDT、`Internal` = Adobe独自）によって管理されます。1台のPCに複数の環境が存在する場合でも、CLIは**存在するすべての設定**を検索して書き込みます。そのため、ユーザーがどのPhotoshopを起動しても、パネルがファイルを認識できるようになります。`--storage`は検索ルート（特殊なインストールの場合や、スペック情報を実体のツリーから分離する場合に使用）を置き換え、`--data-dir`は`PluginData`フォルダの名前を直接指定します。バージョン情報が一切見つからない場合は、バージョンを推測して問題を隠蔽してしまうのを防ぐため、パネルを一度開くよう促すヒントと共に**exit 12**で終了します。

### Windowsでは、パネルはWSLとは反対側に表示されます

PhotoshopはWindowsのプログラムであるため、Windows上ではCLIも同様に動作します。WSL内のLinuxビルドがWindows上のPhotoshopを制御します（このページではその前提で説明しています。環境仕様は [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}) です）。ディストリビューション内部ではなく、境界を越えて解決される事項が3つあります：

|  | 使い方 |
|---|---|
| どのPhotoshopをご利用ですか？ | Windows版は `/mnt/c/Program Files/Adobe/Adobe Photoshop */Photoshop.exe` にインストールされます（新しい順） |
| 実行中かどうか | Windowsの`tasklist`について：`pgrep`からは参照できないため、Photoshopという名前が含まれているだけのWSLコマンドラインと一致してしまいました。 |
| パネルデータの場所 | `cmd.exe`から`%APPDATA%`を取得し、`wslpath`で変換しました。ディストリビューション内では、変数もプロファイル名も利用できません。 |

メールボックス自体には、これらの設定は一切不要です。これはプロジェクト内のディレクトリであり、`/mnt/c` プロジェクトは両側に対して一つのツリー構造となっています。`kwik exporter launch` は、インターオペラビリティを介して Windows 版の Photoshop を起動します（ドライブのルートから起動するため、使用不可能な UNC 作業ディレクトリを継承することはありません）。

これら2つのプロパティは、スムーズな連携を実現するか、あるいは予期せぬトラブルを招くかの分かれ目となります。

- **値を導出できる場合は明示的な書き込みが優先され、絞り込みは拒否されます** — プロジェクト側で回答できないフィールドについては、パネルに記録された値がそのまま保持され、外部のライターが追加したキーも引き継がれます（パネルは未知のキーを保持するため、CLIでも同様の動作が必要です）。
- **`--storage` / `--data-dir` は検索範囲を拡張するのではなく、検索結果を置き換えます**。これにより、パスの入力ミスによってユーザーの実際のPhotoshopストレージに書き込まれてしまうのを防ぎます。

**`run`は汎用的なコマンドです：** カタログ内のあらゆる動詞が`--arg k=v`に該当するため、新しいパネル機能を追加する際にCLIのリリースは必要ありません。実際に打ち込む価値があるのは、名前の付いたサブコマンドです。`export` / `publish` / `code` / `images`は、引数を入力した状態の`export.selections`、`export.code`、および`export.images`となります。

`run` は、書き込みを開始する前にカタログ独自の**必須**引数をチェックします。そのため、`--arg` が不足している場合は、後続のプロセスでプラグインが拒否されるのではなく、ここでの使用エラーとして扱われます。

### `--wait`

- **`--wait 0`は「投げっぱなし」方式です**：コマンドは実行の完了を待たずに即座に終了するため、パネルを開いておく必要はありません。`kwik exporter result <id>`は後で結果を読み取ります。
- 値の半分が**ブロック**されます。
- 無効な `--wait` が指定された場合は、デフォルト値へのサイレントなフォールバックではなく、使用上のエラーとして扱われます。

### `export`, `publish`, `code`, `images`

```bash
$K exporter export page1 page2 --images --code
$K exporter export --all --thumbnails
$K exporter publish --images --code --thumbnails
$K exporter code --skip-scenes
$K exporter images --selection-only
```

`export`には、ページ名 **または** `--all`、さらに `--images` / `--code` / `--thumbnails` のうち少なくとも1つが必要です。パネルのポップアップ自体にデフォルト値が設定されていないため、CLIでは「Publish」クリックの意図を自動判別することはできません。

`--all` は、クライアントが事前に指示されていない PSD ファイルにアクセスする方法です。パネルが保持しているすべての選択範囲を公開します。

`--thumbnails`は、画像とコードに続く3つ目のエクスポート対象です。これは、ランタイムのナビゲーションストリップが読み込む画像として、各ページのPSDを`Solar2D/App/<book>/assets/thumbnails/<psd name>.png`に**フルページのPNG**として保存するようパネルに指示します。ファイル名はPSDと同じになるため、PSDは`App/<book>/index.lua`のシーンと同じ名前で保存しておく必要があります。自動で名前が変更されることはありません。詳細は[Navigation thumbnails]({{% relref "/essentials/navigation_thumbnails" %}})を参照してください。

パネル内のPhotoshop Filesリストにあるプレビュー（下の[PSD thumbnails](#psd-thumbnails-in-the-panel)を参照）には**一切**影響を与えません。これらはPSDに埋め込まれたサムネイル、または`psd_thumbnails.py`から取得されるものであり、`assets/thumbnails/`に書き込まれることはありません。

### パネル内のPSDサムネイル

**Photoshop Files** リストの各行にはプレビューが表示されるため、ブックはファイル名のリストではなく、連続したページのストリップとして読み取ることができます。以下の2つのソースが、この順序で表示されます：

1. **`.psd` に埋め込まれている Photoshop のプレビュー** — Photoshop 自体が保存したすべてのファイルで利用可能です (resource id 1036 / 1057, `psdThumbnail.ts` 内で解析)；
2. **ページに隣接するプレビュー** — パイプラインによって生成されたPSDの仕組み：`kwik script run psd_thumbnails`は`<page>/thumbnail.png`を書き込み、`<page>/art/`の下にあるプレート（`bg-large.png`、次に`bg.png`）が最終手段となります。`create_layered_psd.py`によって書き込まれたPSDにはICCプロファイルのみが含まれているため、これがないと生成されたブックのすべての行がプレースホルダーになってしまいます。

プレビューが表示されない場合に確認すべき、2つの技術的な注意点：

- `.psd`が20 MBを超える場合、UXPの`File.read`には**オフセットや長さの指定オプションがない**ため、サムネイルが最初の数キロバイトにある場合でもファイル全体が読み込まれます。そのため、読み込みは**`(path, size, mtime)`によってシーケンシャルにキャッシュされます**。つまり、10行のレンダリングに10回の読み込みが必要になるのではなく、一度の読み込みで済むようになります。128 MBを超えるファイルは読み込まれません（サイズが小さい兄弟のプレビューは読み込まれます）。
- URLはメモリ上のバイト列 `URL.createObjectURL` に格納されているため、一時ファイルは書き込まれず、クリーンアップの必要もありません。

キャッシュはmtimeによって管理されています。そのため、パブリッシュ後にパネルがバージョンを更新し、ディスク上で実際に変更された部分のみを再読み込みします。これが、`--thumbnails` が `--images` のようなものではなく、独立したターゲットとなっている理由です。

### `status`

`status` は、**3つの独立した前提条件を個別に**報告します：

- Photoshopを起動
- パネルのポーリング
- メールボックスの深さ

それらを一つの真偽値にまとめてしまうことが、「うまくいかなかった」という情報だけでは不十分な理由です。`--json` は、同じドキュメントの機械判読可能な形式です。

### `serve`

`serve`は、ツールやエージェント向けのHTTP APIを実行します。Goのホストがサーバーを管理し、LuaがCLIの出力を管理しているため、そのイベント（`listen`、`request`、`enqueue`、`answered`、`stopped`）はLuaによって出力されます。`--json`は、これらを**NDJSON**として発行します。

## 動詞

`kwik exporter verbs`はカタログを表示します。動詞はエリアごとにグループ化されています。

| エリア | 動詞 |
|---|---|
| 生存確認 | `ping` |
| プロジェクト | `project.status`, `project.open`, `project.new`, `project.show` |
| ブック | `book.new`, `book.select` |
| PSD | `psd.scan` |
| 履歴 | `history.list`, `history.clear` |
| **書き出し** | `export.selections`, `export.code`, `export.images`, `export.scenesIndex` |
| レイヤー | `validate.layers` |
| **グループ** | `groups.list`, `groups.unmerge`, `groups.cancel` |
| **ツール** | `safeArea.create` |
| シミュレーター | `simulator.load` |

各動詞は、その `args`（`type`、`required`、`advisory` を含む）、結果が保持する可能性のある `data`、対応する **パネルコントロール**、および概要を宣言します。カタログは HTTP レイヤーにそのまま渡されるため、`GET /exporter/verbs` と CLI は同じ内容を表します。

## 終了コード

仕様 §13、**拡張版**:

| 成果 | 終了 |
|---|---|
| `status:"done"` | 0 |
| パネルが拒否したか、または動詞の処理に失敗しました | 3 |
| パネルのポーリングが行われていないか、`--wait` 内で応答がありませんでした。 | **12** |
| Photoshop が見つかりません | **11** |
| パネルとCLIの間でプロトコルの不一致が発生しています | アップデートのヒント付き、12個 |
| kwikプロジェクトの外部にある`config write` | 9 |
| `kwik.json` を書き込むための panel data フォルダーが見つかりません | 12 |

`require_panel` はコマンドを書き込む**前**に拒否判定を行うため、後からパネルが表示された際に、拒否されたデータがメールボックスに残ってしまうことがありません。まず**プロトコルを最初にチェックする**ため、不一致がある場合は「接続されていません」といった曖昧なメッセージではなく、正しく不一致として報告されます。

## ホスト・プリミティブ

| Lua | 動作 |
|---|---|
| `kwik.exporter.paths(root)` | 左右のレイアウトがずれないよう、メールボックスの形式を採用しています。 |
| `kwik.exporter.heartbeat(root)` | `plugin.json` plus derived `fresh` / `age_s`; `nil, err` when absent |
| `kwik.exporter.queue(root)` | `{outbox, inbox, stale, ids}` は `status` のカウントです |
| `kwik.exporter.run(root, verb, args, timeout_s)` | 書き込み、待機、消費。タイムアウトは**結果**であり、エラーではありません。 |
| `kwik.exporter.take_result(root, id)` | fire-and-forget コマンドの結果を read-and-reap する |
| `kwik.exporter.sweep(root)` | 期限切れのコマンドと、長期間未読の検索結果を削除します |
| `kwik.exporter.serve_start` / `serve_wait` / `serve_stop` | HTTP APIについて：`serve_wait`がイベントを処理するため、HTTPのgoroutineがLuaを呼び出すことはありません。 |
| `kwik.photoshop_candidates()` | プラットフォームのデフォルト設定（新しい順） |
| `kwik.app_running(name)` | `pgrep` / `tasklist` |

## パネルを表示する

パネル自体が**`.ccx`**です。`kwik new`がこれを`UXP/`にダウンロードするので、ダブルクリックするだけで、`kwik update --exporter`がリフレッシュします。詳細は[Creating a project]({{% relref "/kwik_CLI/new" %}})をご覧ください。

パネルの機能およびワークフローの詳細については、[Kwik Exporter]({{% relref "/kwik_exporter/" %}}) をご覧ください。

## Photoshopを使用せずにテストする

テストでは**プレーンなファイルI/Oを使用してパネルを実行**します。これはコントラクトの仕様通りです。したがって、テストに合格すれば、CLIがスタブに対してではなく、ドキュメント化されたプロトコルに従って動作していることが証明されます。

## 次へ

- [Kwik Exporter]({{% relref "/kwik_exporter/" %}}) — パネルを実行するためのプラグイン
- [プロジェクトの作成]({{% relref "/kwik_CLI/new" %}}) — `.ccx`の仕組みについて
- [コマンド]({{% relref "/kwik_CLI/commands" %}}) — すべてのコマンド機能
