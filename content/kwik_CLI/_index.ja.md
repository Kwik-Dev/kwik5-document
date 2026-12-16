---
title: "kwik-CLI"
chapter: true
weight: 6
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 71dabdded7a07415
translated_at: "2026-12-16"
---

Kwik CLI — 詳細

このセクションは `kwik` コマンドラインツールのリファレンスです。バイナリをまだビルドしていない場合は、まず [short introduction]({{% relref "/get_started/kwik_CLI" %}}) と [Install & Setup]({{% relref "/introduction/kwik_CLI" %}}) をご確認ください。

`kwik`は、Kwik 5 Solar2Dプロジェクトの作成および実行を行います。これは**gopher-lua**をホストし、すべてのコマンドロジックをLuaスクリプトとして組み込んだ小さなGoバイナリです。Goはシステムコール（`exec`、`fs`、`http.download`、Simulatorの検出、JSON）のみを提供し、サブコマンド、オプション、メッセージ、終了コードはすべてLuaで制御されます。新しいコマンドを追加するには、`.lua`ファイルを追加するだけです。

**`update_kwik.sh` / `.bat` スクリプトは廃止されました。** モジュールのインストールは CLI でネイティブに行われます — [`kwik install`]({{% relref "/kwik_CLI/utilities" %}}) がリリースを解決して sha256 を検証し、`lua_modules/kwiksher` を入れ替えて Simulator スキンをインストールします。`kwik new` と `kwik update` はこれを呼び出すため、スクリプトのパスは存在しません。`--installer` を渡すと使用エラーとなります。

## ページ

| ページ | 主な機能 |
|---|---|
| [kwikをインストール中]({{% relref "/kwik_CLI/install" %}}) | リリース済みのバイナリ、`go install`、およびチェックアウトから作成されたビルド |
| [コマンド]({{% relref "/kwik_CLI/commands" %}}) | コマンドの全機能、エイリアス、すべてのフラグ、およびシミュレーターの検索方法 |
| [プロジェクトの作成]({{% relref "/kwik_CLI/new" %}}) | `kwik new`の全工程、その出力、および`--force`の統合 |
| [ブックとページ]({{% relref "/kwik_CLI/book_page" %}}) | `kwik book` / `kwik page`、彼らが書き上げるスケルトン、レイヤー、そしてクラス |
| [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}}) | `kwik layer add` — レイヤーの種類、画像アセット、生成されたクラス、ダミー画像 |
| [レイヤーのプロパティ]({{% relref "/kwik_CLI/props" %}}) | `kwik layer set` — プロパティの定義場所、`--props-file`、`--unset`、および値の型指定 |
| [インタラクションのディスパッチ]({{% relref "/kwik_CLI/interact" %}}) | `kwik interact` — プロジェクト内のレイヤーオブジェクトをリストアップし、合成イベントをディスパッチします |
| [HTTPリクエスト]({{% relref "/kwik_CLI/request" %}}) | `kwik request` — 1つのHTTPリクエストと、`kwik.http.request`バインディング |
| [スクリーンショット]({{% relref "/kwik_CLI/screenshot" %}}) | `kwik screenshot` — 実行中のSimulatorの画面をPNGとして保存 |
| [アセットライブラリ]({{% relref "/kwik_CLI/asset" %}}) | `kwik asset` — `model.lua` リンク、`check`/`sync`、HTMLカタログ、`--asset` ショートカット |
| [構文ヘルプ]({{% relref "/kwik_CLI/help" %}}) | `kwik help commands` / `classes`、構文ソース |
| [入れ子になったレイヤー]({{% relref "/kwik_CLI/nested_layers" %}}) | `parent/child` アドレス指定、`layer add --parent`、およびファイルレイアウト |
| [録画中]({{% relref "/kwik_CLI/record" %}}) | `kwik record` — `ffmpeg` を使用してシミュレーターをビデオとしてキャプチャします |
| [ユーティリティ]({{% relref "/kwik_CLI/utilities" %}}) | `kwik install` (`update_kwik`の代わり) / `font` / `psd` |
| [削除]({{% relref "/kwik_CLI/remove" %}}) | `layer remove` (完了), `page remove` / `book remove` (仕様確定済み) |
| [コマンドアクション]({{% relref "/kwik_CLI/command_actions" %}}) | `kwik command` — ActionCommandモデル、`--actions`、`--from`、`--empty` |
| [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}}) | `kwik run`、3つの出力モード、そして`--editor`ワークフロー |
| [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) | 終了コード、プロジェクトのマニフェスト、細部の調整、およびプラットフォームのマトリックス |
| [内部構造]({{% relref "/kwik_CLI/internals" %}}) | アーキテクチャ、GoからLuaへのホストAPI、開発ループ、テスト、およびステータス |
| [Photoshop exporter]({{% relref "/kwik_CLI/exporter" %}}) | `kwik exporter` — メールボックス経由でパネルを操作する |
| [エージェントのスキル]({{% relref "/kwik_CLI/skill" %}}) | 同梱されている `kwik-cli` エージェントスキルと、そのインストール方法 |
| [エージェントのスキルリファレンス]({{% relref "/kwik_CLI/skill_reference" %}}) | スキルの全文はこちらからご確認いただけます |

## クイックリファレンス

| コマンド | 機能について |
|---|---|
| `kwik new <name>` | テンプレートからプロジェクトを作成 |
| `kwik update [path]` | モジュールの再インストール/アップデート（およびオプションでエクスポート機能の更新） |
| `kwik run [path]` | Simulatorで`Solar2D/main.lua`を起動 |
| `kwik book` / `kwik book new` | プロジェクトのブック一覧を表示、または新規作成します |
| `kwik page` / `kwik page add` | ブックのページ一覧を表示 / ページを追加 |
| `kwik layer` / `kwik layer add` | ページのレイヤーを一覧表示 / レイヤーを追加（デフォルトはシェイプ） |
| `kwik layer get` / `kwik layer diff` | レイヤーのファイルを表示、または別のプロジェクトと比較します |
| `kwik layer set` | レイヤーまたはクラスのプロパティを `key=value` または `--props-file` から更新します |
| `kwik layer remove` | レイヤーのコードとシーンのエントリを削除します（アセットは `--images` でない限り保持されます） |
| `kwik command` / `add` / `set` / `remove` | ページの操作コマンドの表示、追加、編集、および削除 |
| `kwik interact` / `send` / `sequence` | プロジェクトのレイヤーオブジェクトをリストアップするか、単一のイベントまたは順序付きのリストをディスパッチします |
| `kwik request <method> <url>` | HTTPリクエストを1回送信し、そのレスポンスを表示します |
| `kwik rag` / `search` / `ask` / `status` | ローカルの Guaardvark ナレッジベースを検索 — [セットアップ方法]({{% relref "/oss/guaardvark/rag-with-kwik-cli" %}}) |
| `kwik screenshot [path]` | 実行中のシミュレーターの画面をPNGとして保存します |
| `kwik asset` / `show` / `check` | ブックのアセットをリスト表示 / `model.lua` を表示 / リンク切れを報告 |
| `kwik asset link` / `unlink` / `sync` | ファイルをレイヤーのクラスにバインドし、ドロップして、`model.lua` を照合します |
| `kwik help [topic]` | 使用方法、またはアクション/クラスの構文リファレンス |
| `kwik exporter <verb>` | Photoshop exporter パネルの操作（ステータス、実行、エクスポート、サーバー） |
| `kwik exporter config` | `kwik.json` の読み取り/書き込み — パネルが開く際のフォルダ |
| `kwik record [path]` | 実行中のSimulatorを動画ファイルとして記録します |
| `kwik command diff` | コマンドのモジュールとモデルを別のプロジェクトと比較します |
| `kwik layer add --parent` | 親レイヤーの下に子レイヤーを追加する（入れ子構造のレイヤー） |
| `kwik doctor [path]` | 環境、プロジェクト、およびリリースチャネルを確認してください |
| `kwik version` | CLI/host/project のバージョンを表示します |
| `kwik help` | 使い方 |

エイリアス: `init` → `new`, `sim`/`open` → `run`, `book create` → `book new`, `page list` → `page`.

`[path]`は現在のディレクトリをデフォルトとし、`kwik`プロジェクトである必要があります。ほとんどのコマンドは`kwik new`（`.kwik/project.json`を含むディレクトリ）によって作成されたプロジェクトを必要とし、それ以外の場合はエラーコード9で終了します。例外は**`new`、`doctor`、`help`、`request`、`rag`、`test`、および`version`**です。
