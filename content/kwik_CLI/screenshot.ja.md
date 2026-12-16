---
title: "スクリーンショット"
chapter: true
weight: 13
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 336fd82aac695186
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** `kwik screenshot` (`lua/commands/screenshot.lua`)、エイリアス `shot`。キャプチャルートはプラグインの `kwik/server/index.lua` によって提供されます。

`kwik screenshot` は、シミュレーターの表示内容を PNG として保存します。これにより、CLI や画像を読み取るエージェントが、UI を推測することなく直接確認できるようになります。

```text
kwik screenshot [path] [--out <file>] [--url <base>]
kwik screenshot [path] --book <book> --page <page> [--out <file>]
                        [--timeout <s>] [--json]
```

```bash
$K screenshot test/sample-books --book interaction --page button
# -> .kwik/logs/screenshot.png

$K screenshot test/sample-books --out /tmp/button.png --json
```

ファイルはデフォルトで `<project>/.kwik/logs/screenshot.png` に設定されます。これは `.kwik/logs/simulator.log` と同じ固定パスの規約に従っているため、呼び出し側は指示を受けなくてもファイルを見つけることができます。

## キャプチャはSimulator内で行われます

シミュレーターのサーバーは `GET /api/screenshot` を公開しており、これは `display.captureScreen` を実行してバイト列を返します。

OSレベルの代替手段（macOS `screencapture`）では、**画面収録の許可**とウィンドウIDが必要になりますが、CLIではウィンドウIDを取得できないことが多く、またウィンドウの枠（クローム）まで含まれてしまいます。この方法であれば、CLIはどちらも必要とせず、ステージのピクセルのみを正確に取得できます。

このルートは、他の `serve*` ヘルパーと同じくプラグイン (`kwik/server/index.lua`) 内に存在するため、HTTPサーバーが稼働しているときはいつでも利用可能です。

## 先にページを選択します

シミュレーターを起動した直後は前のページが表示されてしまうため、キャプチャを行う**前**に、他のルートと同じ `GET /<book>/<page>` 選択を `--book` / `--page` で実行してください。

選択に失敗した場合でも、それは**エラーではなく警告**です。コマンドは画面上の内容をそのまま返します。`--page` が含まれない `--book` は exit 1 となります。

## 終了コードとバリデーション

- このコマンドは書き込み前に**PNG signature**を確認するため、エラーボディを返すサーバーの場合、ファイルが破損するのではなく**exit 3**となります。
- サーバーに接続できない場合は、**exit 4** となります。
- 2xx以外のレスポンスが返された場合は、ステータス名を添えて終了コード3で終了します。
- 書き込みエラーが発生した場合は、終了コード 10 が返されます。

```bash
$K screenshot --json
# {"path":".../screenshot.png","bytes":123456,"book":"interaction","page":"button","url":"..."}
```

## `--url`

`--url <base>` (デフォルトは `http://127.0.0.1:9090`) は、実行中の Simulator、または stub が待機しているアドレスを指定します。`--timeout <seconds>` のデフォルト値は 30 です。

シミュレーターのHTTPサーバーを `env.props.httpServer = true` の `Solar2D/main.lua` で起動しておく必要があります。

## 次へ

- [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}}) — シミュレーターの起動
- [Interaction dispatch]({{% relref "/kwik_CLI/interact" %}}) — キャプチャする前にページを制御する
- [HTTP requests]({{% relref "/kwik_CLI/request" %}}) — 両方に共通する汎用的な動詞
