---
title: "kwik-CLI"
chapter: true
weight: 6
translation: machine
translated_model: gemma4:26b-mlx
source_hash: cbe65d0bfbe62401
translated_at: "2026-12-16"
---

`kwik`は、Kwik 5ワークフローを開始するためのコマンドラインのエントリポイントです。*名前*を指定するだけで、Kwikモジュールがインストールされた、そのまま実行可能なSolar2Dプロジェクトを作成し、その後も継続的にアップデートを行います。

テンプレートを手動で複製し、プラグインモジュールやSimulatorスキン、Photoshopエクスポート機能をインストールしてから、最後に `main.lua` を開く……。そんな手間はもう必要ありません。たった一つのコマンドを実行するだけです。

```bash
kwik new MyBook
```

`kwik new`でできること：

- 任意の名前を付けたフォルダに `Kwik-Dev/kwik5-project-template` (`develop`, `--depth 1`) をクローンします
- ユーザーのプロジェクトに不要なもの（`.github/`, `img/`, `UXP/kwik-exporter/`）を削除します
- Kwik modulesは、CLIの**ネイティブインストーラー**を使用してインストールしてください（`update_kwik`スクリプトは使用しません）。
- Photoshop exporter `.ccx` をダウンロードして `UXP/` に保存してください。その後、ダブルクリックして実行できます。
- `.kwik/project.json` を書き込み、クリーンな初回コミットを作成します
- Solar2D Simulatorで `Solar2D/main.lua` を起動

> このCLIは、**gopher-lua**をホストし、すべてのコマンドロジックをLuaスクリプトとして組み込んだ小さなGoバイナリです。コマンドを追加するには、`.lua`ファイルを追加するだけです。

## 次のステップへ

| ページ | 主な機能 |
|---|---|
| [kwikのインストール中]({{% relref "kwik_CLI/install" %}}) | リリースされたバイナリ、`go install`、またはチェックアウトしたもの |
| [インストールとセットアップ]({{% relref "introduction/kwik_CLI" %}}) | `version`と`doctor`でインストールを確認してください |
| [コマンド]({{% relref "kwik_CLI/commands" %}}) | コマンドの全機能、エイリアス、およびフラグ |
| [プロジェクトの作成]({{% relref "kwik_CLI/new" %}}) | `kwik new`、その出力、および`--force`の結合 |
| [ブックとページ]({{% relref "kwik_CLI/book_page" %}}) | `kwik book` / `kwik page`、レイヤーとクラス |
| [レイヤーの追加]({{% relref "kwik_CLI/layer_add" %}}) | `kwik layer add` — レイヤーの種類、画像アセット、ダミー画像 |
| [レイヤーのプロパティ]({{% relref "kwik_CLI/props" %}}) | `kwik layer set` — `--props-file`, `--unset`, 値の入力 |
| [削除]({{% relref "kwik_CLI/remove" %}}) | `layer remove`, `page remove`, `book remove` |
| [コマンドアクション]({{% relref "kwik_CLI/command_actions" %}}) | `kwik command` — ActionCommandモデルとそのソース |
| [インタラクションのディスパッチ]({{% relref "kwik_CLI/interact" %}}) | `kwik interact` — 実行中のページで合成イベントをディスパッチする |
| [HTTPリクエスト]({{% relref "kwik_CLI/request" %}}) | `kwik request` — スタブやその他のルートに対して、1つのHTTPリクエストで実行 |
| [スクリーンショット]({{% relref "kwik_CLI/screenshot" %}}) | `kwik screenshot` — 実行中のSimulatorの画面をPNGとして保存 |
| [アセットライブラリ]({{% relref "kwik_CLI/asset" %}}) | 仕様 — `kwik asset`、`model.lua`、および `--asset` ショートカット |
| [構文ヘルプ]({{% relref "kwik_CLI/help" %}}) | `kwik help commands` / `classes` |
| [入れ子になったレイヤー]({{% relref "kwik_CLI/nested_layers" %}}) | `parent/child` アドレス指定と `layer add --parent` |
| [録画中]({{% relref "kwik_CLI/record" %}}) | `kwik record` — シミュレーターをビデオとしてキャプチャ |
| [ユーティリティ]({{% relref "kwik_CLI/utilities" %}}) | `kwik install` (`update_kwik`の代わり) / `font` / `psd` |
| [プロジェクトの実行]({{% relref "kwik_CLI/run" %}}) | `kwik run`、ログモード、およびエディターモード |
| [トラブルシューティング]({{% relref "kwik_CLI/troubleshooting" %}}) | `doctor`, エグジットコード、マニフェスト、および細かな調整事項 |
| [内部構造]({{% relref "kwik_CLI/internals" %}}) | アーキテクチャ、ホストAPI、開発状況およびステータス |
| [Photoshop exporter]({{% relref "kwik_CLI/exporter" %}}) | `kwik exporter` — エクスポーターパネルの操作 |
| [エージェントのスキル]({{% relref "kwik_CLI/skill" %}}) | コーディングエージェント向けにバンドルされた `kwik-cli` スキル |

## システム要件

- macOS、または **Windows (WSL経由)** — PowerShellや `cmd.exe` はサポートされていないターミナルです。また、起動するシミュレーターはWindows版を使用します。初回実行前に [Windows (WSL)]({{% relref "kwik_CLI/windows_wsl" %}}) をお読みください。
- Linuxはサポートされていません（実行するためのシミュレーターが存在しないため）。
- Go 1.26以上（ビルドのみ）
- PATH上の `git` および `curl`
- Solar2D / Corona Simulator がインストールされました

(デフォルト: `/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator`)
- ネットワークアクセス：`new`と`update`でプラグインのリリース（約13 MB）をダウンロードしてください。エクスポート機能のサイズは約25 MBです。

[Install & Setup]({{% relref "introduction/kwik_CLI" %}})へ進みます。
