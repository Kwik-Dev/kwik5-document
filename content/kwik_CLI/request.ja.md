---
title: "HTTPリクエスト"
chapter: true
weight: 12
translation: machine
translated_model: gemma4:26b-mlx
source_hash: ff51c155bce0de93
translated_at: "2026-12-16"
---

`kwik request`は、1つのHTTPリクエストを送信してそのレスポンスを表示します。これはホストの`kwik.http.request`に対する軽量でスクリプト可能なフロントエンドであり、ブラウザや`curl`を使用せずに[interaction endpoint]({{% relref "/kwik_CLI/interact" %}})を制御したりスタブ化したりできるようにするために存在しています。

```text
kwik request <method> <url> [--json-body <json>] [--body <text>] [--file <path>]
                           [--header name:value] [--timeout s] [--fail] [--json]
```

```bash
$K request POST http://127.0.0.1:9090/hprint --json-body '"hello"'
$K request GET  http://127.0.0.1:9090/app --json
$K request POST http://127.0.0.1:9090/api/interaction/dispatch \
   --json-body '{"layer":"kwkwitch","channel":"tap"}' --json
```

## 本文とヘッダー

| フラグ | 送信内容 |
|---|---|
| `--json-body <json>` | JSON形式のボディ、`Content-Type: application/json` |
| `--body <text>` | テキストの逐次的な内容 |
| `--file <path>` | ファイルの内容（`.json` は JSON として扱われます） |
| `--header <name:value>` | ヘッダー1つ：繰り返し可能 |
| `--timeout <seconds>` | リクエストがタイムアウトしました |

## 終了コード

終了コードはHTTPステータスではなく、**通信内容**を反映します。

- **0** — ステータス（`curl`など）に関わらず、完了したすべてのリクエスト。
- **4** — エンドポイントに接続できませんでした。
- **3** — ステータスコードが2xx以外の場合のみ、`--fail`を使用します。

`--json`は`{status, ok, headers, body}`をプリントします。これがない場合、ボディのみがプリントされます。

## ホストのバインディング

`kwik.http.request(method, url, opts)` は `{status, ok, headers, body}` を返します：

- **テーブルのボディはJSONエンコードされており**、呼び出し側で名前が指定されていない限り、デフォルトでは `Content-Type` が `application/json` に設定されます。
- **2xx以外のステータスコードはエラーではなく「結果」として扱われます**。そのため、呼び出し側はエンドポイントから返されたレスポンスボディの内容を読み取ることができます。
- `opts.headers` は名前と値のテーブル、`opts.timeout` は秒単位の数値です。

`kwik.http.download` は変更されません。これは2つ目の、独立したバインディングです。

## 次へ

- [Interaction dispatch]({{% relref "/kwik_CLI/interact" %}}) — `request` 用に構築されたエンドポイントです
- [Internals]({{% relref "/kwik_CLI/internals" %}}) — GoからLuaへのフルホストAPI
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコード
