---
title: "インタラクションのディスパッチ"
chapter: true
weight: 11
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 182a84f709890ad7
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** `kwik interact` および `kwik request` (`lua/commands/interact.lua`, `lua/commands/request.lua`, `lua/lib/http.lua`, `host/http.go`) は、`interact_test.go`、`host/http_test.go` およびインタラクション・ディスパッチ仕様とともに実装されています。

Kwik Simulatorのサーバーは、**インタラクション・エンドポイント**を公開しています。指定されたシーンのレイヤーに対するイベントを受け取り、それに対応するポインターまたはタッチイベントを合成してレイヤーに送るため、そのレイヤー上のボタン、ドラッグ、スワイプなどが、実際の入力と同じように正確に動作します。

`kwik interact`はプロジェクト内のレイヤーオブジェクトをリストアップし、単一のイベント（または順序付けられたリスト）をそれらにディスパッチします。これにより、コーディングエージェントはマウスを操作する人間がいなくても、ページのインタラクションを実行できるようになります。

> **エンドポイントは現在構築中**です。そのため、すべてのリクエストは `--url` を含むスタブに向けられるか、`--dry-run` によってボディがプリントされ、何も送信されない状態になります。

```text
kwik interact [list] [--book <book>] [--page <page>] [--json]
kwik interact send <layer> [flags]
kwik interact sequence --file <events.json> | --events '<json>' [flags]
```

エイリアス：`dispatch` → `interact`、`mouse` → `interact`、および `send` は `dispatch` / `tap` / `mouse` とも呼ばれます。

## `interact list`

`list`は、[`kwik layer`]({{% relref "/kwik_CLI/layer_add" %}})が読み込むものと同じ**ローカルプロジェクト**を読み取ります。そのため、エンドポイントの構築中であっても動作し、ディスパッチのターゲットを指定することができます。

```bash
$K interact list --book interaction --page button
$K interact list --json
```

各ページのレイヤーオブジェクトをレポートします。シーンの形式に不備がある場合は警告が表示されますが、致命的なエラーにはなりません。他のページは引き続き書き出しが可能です。

## `interact send`

`send` はエンドポイントのリクエストボディを構築し、`<base>/api/interaction/dispatch` へPOSTします。

```bash
# tap the kwkwitch button on the reference interaction/button page
$K interact send kwkwitch --book interaction --page button

# channel is tap by default; these are the rest
$K interact send ellipse_0 --book interaction --page drag --channel touch --phase began --x 960 --y 640
$K interact send readMe/en --channel release
$K interact send kwkwitch --table layerTable --channel select

# print the request body and send nothing
$K interact send kwkwitch --dry-run --json
```

- `--channel` は、`tap`、`touch`、`swipe`、`accelerometer`、`release`、`select`、`alt`、`control`、`rightClick` のいずれかである必要があります。不明なチャンネルが指定された場合、サーバー側で推測するのではなく、CLIがエラーを返して停止します。
- `--page`は、そのレイヤーが宣言されているのと同じブック内のページをデフォルトとして使用します。これはまさに`list`の目的です。プロジェクトが認識していないレイヤーについては、**警告が表示されますが、そのまま送信されます**。エンドポイントが優先されるため、ネストされた名前やエディタ名がすべてシーン内に存在するとは限らないからです。
- `--table` はエディターのテーブル名を指定します（デフォルトは `layerTable` で、シーンのチャンネルはこのテーブルのみを無視します）。不明なテーブルが指定された場合は、終了コード 1 で終了します。
- `--no-target`は`event.target`を含まないイベントを送信します。インタラクションクラスがそのプロパティを読み取るため、エンドポイントはデフォルトでレイヤーを注入します。
- ディスパッチが何も返さなかった場合、`--expect-events` は失敗（exit 3）となります。エンドポイントのサイレント失敗モードには、これ以外の症状はありません。`--expect-no-events` はその逆の動作となります。
- すでにルート名が指定されている `--url` はそのまま使用され、`--path` はそのルートを上書きします。デフォルトのベースは `http://127.0.0.1:9090` です。

**終了コード:** `success: false` ボディの場合は終了コード3、エンドポイントに到達できない場合は終了コード4となります。

### リクエストボディ

エンドポイントのボディはフラグから構築されます。`universe` フィールドは存在せず、`channel` がターゲットテーブルとコール（呼び出し）の両方を決定します。

| フィールド | フラグ | 備考 |
|---|---|---|
| `layer` | 位置指定の | シーン、またはエディタテーブルに対して解決されます |
| `channel` | `--channel` | デフォルト `tap` |
| `class` | `--class` | レイヤーの子要素であるクラスを選択します |
| `book` / `page` | `--book` / `--page` | 指定されている場合は、まずそれらを選択してください。 |
| `numTaps` | `--num-taps` | `tap`のデフォルトは`1`です。タップ型のボタンでフィルタリングできます。 |
| `phase` | `--phase` | `touch`：`began`、`moved`、`ended`、`cancelled`用 |
| `x` / `y` | `--x` / `--y` | コンテンツの座標（デフォルトはオブジェクトの座標） |
| `deltaX` / `deltaY` | `--delta-x` / `--delta-y` | オブジェクトからの相対的なエンドポイント |
| `direction` | `--direction` | `swipe`：`up`、`down`、`left`、`right`用 |
| `id` | `--id` | マルチタッチによるブック管理のためのTouch ID |
| `target` | `--no-target` | `event.target`を注入します。デフォルトはオンです。 |
| `settleMs` | `--settle-ms` | タイマー効果のための、レスポンス読み込み前のディレイ |

レスポンスには、`route`（実際に使用されたコール）、`stateBefore`/`stateAfter`、および、アサーションに最も適した、ディスパッチによって発行されたシーンイベントのリストである`sceneEvents`が含まれています。

## `interact sequence`

ドラッグやピンチ操作には、単一のイベントでは不十分な場合があります。`sequence` は、オプションでステップ間の遅延を設定できる、順序付けられたリストを `/api/interaction/sequence` に送信します。

```bash
$K interact sequence --file drag.json        # {"events":[…],"stepMs":50}
$K interact sequence --events '[{"channel":"touch","layer":"ellipse_0","phase":"began"}]'
```

各イベントには有効な `channel` が必要です。ボディは、単なるリスト、または `events` リストとオプションの `stepMs` を持つオブジェクトのいずれかである必要があります。

## `kwik request`

`kwik request`は`interact`の背後で動作する生のHTTPメソッドであり、`/hprint`やシミュレーターのサーバー上の他のルートで活用できます。

```bash
$K request POST http://127.0.0.1:9090/hprint --json-body '"hello"'
$K request GET  http://127.0.0.1:9090/app --json
$K request POST http://127.0.0.1:9090/api/interaction/dispatch \
   --json-body '{"layer":"kwkwitch","channel":"tap"}' --json
```

```text
kwik request <method> <url> [--json-body <json>] [--body <text>] [--file <path>]
                           [--header name:value] [--timeout s] [--fail] [--json]
```

- `--json-body <json>`はボディをJSONとして送信し、`Content-Type: application/json`を設定します。`--body <text>`はそのままの形式で送信します。`--file <path>`はそれを読み取ります（`.json`はJSONとして扱われます）。
- `--header <name:value>` は繰り返し実行可能です。`--timeout <seconds>`、および 2xx 以外のステータスコードの場合に終了コード 3 で終了する `--fail`。
- `--json` prints `{status, ok, headers, body}`; otherwise the body is printed.

終了コードはHTTPステータスではなく、**通信の成否**を反映します。リクエストが完了した場合（`curl`など）は0、接続できなかった場合は4となります。2xx以外のステータスでもエラーとして扱いたい場合は、`--fail`を使用してください。

背後にあるホストバインディングは `kwik.http.request(method, url, opts)` で、`{status, ok, headers, body}` を返します。テーブルのボディは `Content-Type: application/json` で JSON エンコードされます。2xx 以外のステータスは**エラーではなく結果**として扱われるため、呼び出し元はエンドポイントから送信されたボディを読み取ることができます。`download` は変更されません。

## エンドポイントの実行

このコマンドを実行するには、リフレッシュウォッチャーをオフにした状態で、`Solar2D/main.lua`内のSimulatorのHTTPサーバー（`env.props.httpServer = true`）が必要です。それを使用しない場合は、`--url`をスタブに向けてCLIを実行してください。

**シミュレーターを使用しないテスト** Goのユニットテストでは、スタブHTTPサーバーを `httptest` で起動し、`interact send --url <stub>` をそこへ向けます。そして、CLIが送信したメソッド、パス、`Content-Type`、およびJSONボディを検証します。あわせて、ディスパッチの失敗、サイレント・ディスパッチ、および到達不能な場合の終了コードも確認します。また、`./kwik test` ではインタラクション・ディスパッチの仕様も実行します。これは、Pythonのスタブエンドポイントを介して、リファレンス `interaction/button` ページ（`kwkwitch`, `readMe/en`）を制御するものです。どちらのテストも、ライブのSimulatorを必要としません。

## 次へ

- [コマンド]({{% relref "/kwik_CLI/commands" %}}) — すべてのコマンド機能
- [コマンドアクション]({{% relref "/kwik_CLI/command_actions" %}}) — ディスパッチされたイベントの内容
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコード
