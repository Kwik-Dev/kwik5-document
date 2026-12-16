---
title: "トラブルシューティング"
chapter: true
weight: 19
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 697915f9463b27d3
translated_at: "2026-12-16"
---

## 終了コード

| コード | 意味 |
|---|---|
| 0 | 成功 |
| 1 | 使用方法のエラー / 不明なコマンドです |
| 2 | `doctor` でエラーが発生しました |
| 3 | ターゲットが存在する場合 / コンフリクト（`--force` は上書きせずにマージされます） |
| 4 | ネットワーク / GitHub API のエラー |
| 5 | リリースに使用可能なプラグインアセットがありません |
| 6 | `git` が見つからないか、クローンに失敗しました |
| 7 | シミュレーターが見つかりません |
| 8 | モジュールのインストールに失敗しました |
| 9 | Kwikプロジェクトではありません（マニフェストが存在しません） |
| 10 | 内部エラーが発生しました（CLIのバグです — ご報告をお願いします） |

エラーが発生するたびに、その原因と次に実行すべきコマンドが表示されます。

```bash
$K new MyBook       ; echo "exit=$?"   # 3  target not empty
$K new T2 --dry-run ; echo "exit=$?"   # 0  prints the plan, touches nothing
$K new Bad --branch nope ; echo "exit=$?"   # 6  clone fails
$K new              ; echo "exit=$?"   # 1  no name
$K bogus            ; echo "exit=$?"   # 1  unknown command
$K run /tmp         ; echo "exit=$?"   # 9  not a kwik project
$K update /tmp      ; echo "exit=$?"   # 9
$K version --json
$K doctor MyBook --solar2d /nonexistent ; echo "exit=$?"   # 2
```

あえて試してみる価値があります。テンプレートスクリプトが壊れている場合、ネットワークエラーとして報告されるのではなく、原因が「診断」されます。

```bash
$K new Broken --template https://github.com/Kwik-Dev/kwik5-project-template.git \
              --branch 20260513-1931
```

### `kwik cloud` は別のテーブルを使用しています

上記の表は、低い数値がクラウドの意味として再利用されている **`kwik cloud`** を除くすべてのコマンドに適用されます。ここで行われているのは番号の振り直しではなく、別のエラーに対して同じ分類体系を適用しているだけです。そのため、`new`、`run`、`doctor`、`update` およびその他のエラーについても、一般的な表の内容に変更はありません。

| コード | 申し訳ありませんが、ご提示いただいた「`kwik cloud`」という文字列は、文字化けしているか、特殊な記号であるため、意味を判別することができません。翻訳が必要なテキストが正しい形式で入力されているか、再度ご確認いただけますでしょうか。 |
| --- | --- |
| 1 | 使用エラー：不明なサブコマンドです。`--book`/`--page` が不足しているか、キーが指定されていません。 |
| 2 | キーが拒否されました — `401`, *"そのキーはライセンスキーではありません"* |
| 3 | サインインしていない（`cloud status`）、またはレンダリングに必要な要素が不足しているというエラー（`--dry-run`） |
| 4 | 到達不能、**または** `503` `licence_check_unavailable` — いずれの場合も、リトライを行うのが正解です |
| 5 | 拒否されました：`402` クレジット不足、`409` コンフリクト、`400` リジェクト、またはその他の呼び出し失敗 |
| 6 | ジョブが見つかりません (`cloud job <id>` → `404`) |
| 7 | ジョブが失敗しました (`<id> <state>`, ワーカーのエラーが発生しました) |
| 8 | `cloud wait` がジョブの完了前にタイムアウトしました |

したがって、`kwik cloud render`からの単なる`exit=5`は、プラグインのアセットや一般的なテーブル名ではなく、**金銭またはリクエスト**に関する拒否を意味します。また、`exit=7`は実行されたジョブの失敗を意味しており、Simulatorの欠如を示すものではありません。

## ライセンスサービスが混雑している場合

```
$K cloud credits
kwik: the licence service is busy — retry in 889s
hint: the licence service did not answer in time; retry shortly
```

これは終了コード **4** であり、**ライセンスキーに問題があるわけではありません**。Workerは、すべての呼び出しに対してPolarの認証なしのバリデーションエンドポイントへの照合を行います。このエンドポイントでは **1秒間に3リクエストまで** と制限されており、さらにWorker自身の送信IPはプラットフォーム上の他のテナントと共有されています。そのため、誰も何もしていなくても、15分ほどリクエスト制限に達してしまうことがあります。`retry_after` はPolar独自の数値です。このメッセージに数値が表示されているのは、「サービスが503を返しました」というだけでは、原因がわからないままリトライを繰り返すことになるからです。

- **キーを回転させないでください。** `503` はその判定結果ではありません。2つのメッセージは意図的に使い分けられています。`that key is not a licence key` (exit `2`) は `401`、つまりキーが実際に拒否されたことを意味しますが、`cannot check the key right now` (exit `4`) はチェック自体が実行できなかったことを意味します。
- **最近正常に動作したキーは、通常そのまま利用可能です。** Workerは成功したバリデーションを24時間記憶するため、レート制限によって昨日ログインしたユーザーがロックアウトされることはありません。一度もバリデーションされていないキーは記憶されないため、他のすべての処理と同様に待機状態となります。
- **リトライを行うのが正しい対処法です。** 無理にリクエストを送り続けるよりも、待機する方が賢明です。制限はIPアドレスごとに行われるため、リクエストを繰り返すたびに、待機している間に確保できるはずの予算を消費してしまうからです。

## プロジェクトのマニフェスト

`<project>/.kwik/project.json`は必須であり、`new` / `help` / `version`以外のすべてのコマンドのゲートとなります。

```json
{
  "manifestVersion": 1,
  "cli": "0.1.0",
  "project": "MyBook",
  "createdAt": "2026-09-28T19:45:00Z",
  "updatedAt": "2026-09-28T19:45:00Z",
  "template": { "repo": "Kwik-Dev/kwik5-project-template", "ref": "develop", "commit": "49c3676e" },
  "plugin":   { "tag": "20260518-1743" },
  "exporter": { "file": "UXP/com.kwiksher.kwik5.exporter_PS.ccx" },
  "solar2d":  { "path": "/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator",
                 "log": ".kwik/logs/simulator.log" }
}
```

Solar2Dでは無視されます。`new` / `help` / `version` 以外のコマンドで、該当するデータが見つからない場合は、`not a kwik project — create one with: kwik new <name>` を出力して終了コード9で終了します。

## 注意事項と細かな調整事項

- **`new` はプロジェクトの外部に書き込みを行います。** モジュールのインストール時に CLI 独自のネイティブインストーラーが実行され、4 つのスキンファイルがグローバルの `~/Library/Application Support/Corona/Simulator/Skins` にインストールされます。
- **`.ccx` と実行ログは gitignore の対象です。** `kwik new` は、最初のコミットの前にプロジェクトの `.gitignore` へ `UXP/*.ccx`（約25 MiB のエクスポート用バンドル）と `.kwik/logs/` を追加します。そのため、どちらも git には含まれず、`kwik update --exporter` や `kwik run` によってツリーが汚れることもありません。**manifest は引き続き追跡されます。** `kwik update` は、プラグインのタグとダイジェストを記録しているため、変更されたと報告するのは正確な動作です。
- **プラグインのtarballは手動で公開されています。** `kwik5-project-template`のリリースワークフローではビルドやアップロードを行わないため、将来のリリースでは省略可能です。`doctor`および失敗の診断プロセスがそのケースを検知します。
- **`kwik run` はシミュレータをデタッチ状態で起動します。** 起動パスは代用コマンド（`--solar2d /bin/echo`）によって検証されます。ログには正確な argv が記録され、`--follow` はストリームおよび tee 処理が行われるため、ツリーの状態はクリーンに保たれます。ただし、シミュレータが実際にプロジェクトをレンダリングしている様子は、まだ確認されていません。
- **`--force` は、古いテンプレートスクリプトを含む既存のファイルを上書きできません。** このようなプロジェクトを修復するには、手動でファイルを削除する必要があります。
- **未実装の機能:** `doctor` / `update` 用の `--json`、`--yes`（プロンプトは存在しません）、`update` 用の `--force` / `--no-skins`、`page remove` / `book remove` およびブック/ページ/レイヤーの**名前変更**コマンド、WSLのパス変換（WSLからWindowsは使用可能です — [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}) を参照）。(`kwik layer` — `list`, `add`, `set`, `remove` — は実装済みです: [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}})、[レイヤーのプロパティ]({{% relref "/kwik_CLI/props" %}})、[要素の削除]({{% relref "/kwik_CLI/remove" %}})。)

## 対応プラットフォーム一覧

| プラットフォーム | v1 |
|---|---|
| macOS (arm64/amd64) | 主要かつ検証済み — シミュレーター @ `/Applications/Corona/` |
| Windows | **WSLのみ対応** — WSL内のLinux CLIからWindows Simulatorを起動します。PowerShellおよび `cmd.exe` はサポートされていません。パスやスキンが異なります。詳細は [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}) をご覧ください。 |
| Linux | サポートされていません（Simulatorなし） |

## 対象外事項 (v1)

- `.ccx`のインストール（ダウンロードのみ）
- `create_book`スタイルのPSD作成をGoで — [`kwik psd`]({{% relref "/kwik_CLI/utilities" %}}) は、代わりにPythonツールをラップしています。
- エクスポートUIの自動化
- デバイスバイナリのビルド（Solar2D独自のパイプライン）
- 既存の、または手作りのクローンを採用する場合 — グリーンフィールドのみ。

Goによるモジュールインストールの再実装は、**もはや「目標外」ではありません**。実装は完了しています（[Utilities]({{% relref "/kwik_CLI/utilities" %}})）。

## 履歴

テンプレートは `plugin-kwik.tgz` のリリース済みメタデータを `update_kwik.sh` / `.bat` 件検索しましたが、リリース `20260325-2036` 以降、アセット名が `kwik5-plugin.tgz` に変更されているため、インストーラーを実行できませんでした。

スクリプトベースのインストーラーは**廃止**されました。現在はCLIによるネイティブインストール（[Utilities]({{% relref "/kwik_CLI/utilities" %}})）が行われるため、古いアセット名が原因でインストールが失敗することがなくなりました。

## 次へ

- [内部構造]({{% relref "/kwik_CLI/internals" %}})
- [インストールとセットアップ]({{% relref "/introduction/kwik_CLI" %}})
