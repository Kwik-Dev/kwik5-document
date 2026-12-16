---
title: ストアでの購入、セットアップ
weight: 5
aliases:
  - "/advanced/bookstore/paid_iap_setup/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 925dd59b3a927656
translated_at: "2026-12-16"
---

[Store Purchases, Verified]({{% relref "paid_iap.md" %}}) がデザインです。このページは、2つの Workers、2つの環境ペア、1つの共有シークレット、そして公開後に実行するオペレーションで構成されるワークフローです。

特に断りのない限り、以下の操作はすべてサンプル内の `cloudflare/` ディレクトリに対して実行されます。コマンドは `npx wrangler` です。これは、読者がベンダー提供のツールチェーンを必要としないためです。もし `PATH` に `wrangler` がある場合は、`npx` を削除してください。

## デプロイされるもの

| 作品 | ディレクトリ | バインド / シークレット | その役割 |
| --- | --- | --- | --- |
| ゲート | `cloudflare/` | R2 `BOOKS`, secret `AUTH_SECRET`, var `GATE_MODE` | トークンの検証、オブジェクトのストリーム送信、および401/403/404/200エラーへの対応 |
| エンタイトルメントサービス | `cloudflare/entitlement/` | KV `GRANTS`、シークレット `AUTH_SECRET`、Apple/Google 用のシークレット、変数 `VERIFY_MODE`、`TOKEN_TTL`、`PRODUCTS` | ストアのトランザクションを一度検証し、権限を保持したままトークンをミントします |
| バケット | Cloudflare R2 | `bookshop` (本番環境), `bookshop-sandbox` (ステージング環境) | 混み合った本屋、プライベート、ライフサイクルルールなし |
| アプリの連携ツール | `Solar2D/App/entitlement.lua` | `model.entitlementURL` | サインインしてトークンを取得・キャッシュし、それを `auth()` に渡します |

2つのWorkerは**単一の値を共有しています**：`AUTH_SECRET`。エンタイトルメントサービスはこの値で署名を行い、ゲートはこの値で検証を行います。値が異なっていることは、セットアップにおける最も一般的な失敗原因です。購入は明らかに成功しているにもかかわらず、すべてのダウンロードが`401`と回答しているような状況は、これが原因である可能性が高いです。

## ローカル、デバッグ、ストアアカウントなし

2つのターミナルと1つのコマンドだけ。AppleやGoogle、あるいは有料の開発者アカウントも一切必要ありません。

```bash
cd cloudflare
openssl rand -hex 32 > /tmp/dev-secret            # one value for both Workers
cp .dev.vars.example .dev.vars
printf 'AUTH_SECRET=%s\nGATE_MODE=strict\n' "$(cat /tmp/dev-secret)" > .dev.vars

npx wrangler r2 bucket create bookshop-sandbox    # once, remote; --local state is separate
./scripts/upload.sh --local                       # seed the dev bucket with the packed tree
npx wrangler dev --ip 127.0.0.1 --port 8787 --local
```

```bash
cd cloudflare/entitlement
cp .dev.vars.example .dev.vars
printf 'AUTH_SECRET=%s\nVERIFY_MODE=debug\nTOKEN_TTL=14400\n' "$(cat /tmp/dev-secret)" > .dev.vars
npx wrangler dev --ip 127.0.0.1 --port 8788 --local
```

```bash
cd cloudflare
node entitlement/scripts/proof.mjs                # the whole chain, 12 assertions
```

```
PASS  purchase -> 200 with a token                 PASS  the same transaction again -> 200 (idempotent)
PASS  the token is scoped to the book (sub=bookOne) PASS  the same transaction for another subject -> 409
PASS  gate + token -> 200 · gate without a token -> 401
PASS  refund notification -> 204 · refresh -> 403 not_entitled · gate -> 401
PASS  the token issued before the refund still works (by design until exp)
```

次に、アプリの参照先をそこに設定して、実際のトークンを使用してショップが動作することを確認してください。

```lua
-- Solar2D/App/bookstore.lua
model.entitlementURL = "http://127.0.0.1:8788"
```

`kwik run` → bookOneをタップ → シミュレーター上の`iap_badger`がデバッグモードであるため、購入が即座に完了します → `App/entitlement.lua`が合成トランザクションを投稿します → ゲートがマニフェスト、サムネイル、およびすべてのzipについて`200`をログに記録します

| ノブ | どこで | 意味 |
| --- | --- | --- |
| `VERIFY_MODE=debug` | 権限 `.dev.vars` | `debug`で始まるレシートは受け付けますが、本物と思われるものはすべて**拒否**してください |
| `DEBUG_RECEIPT_PREFIX` | 権限変数 | 「synthetic」とはどういう意味ですか？ デフォルト `debug` |
| `GATE_MODE=strict` | ゲート `.dev.vars` | 通常の検証：403および401パスを監視するために `forbid-once` と `reject-all` が存在します |
| `.dev.vars` | 両方 | git-ignored; `wrangler dev` は、.dev.vars で定義されたシークレットを読み取った際に "Using secrets defined in .dev.vars" と表示します |

## Cloudflareでのステージング

デフォルトの環境（`--env`なしの`wrangler deploy`）はステージング環境です。`bookshop-sandbox`がバインドされ、エンタイトルメントサービスは`VERIFY_MODE=debug`で起動します。

```bash
# 1. the bucket and the books
cd cloudflare
npx wrangler r2 bucket create bookshop-sandbox        # once per account
./scripts/upload.sh --remote                          # -> bookshop-sandbox

# 2. the gate
npx wrangler deploy                                   # -> kwik-bookshop.<account>.workers.dev
printf '%s' "$(openssl rand -hex 32)" > /tmp/stage-secret
printf '%s' "$(cat /tmp/stage-secret)" | npx wrangler secret put AUTH_SECRET

# 3. the entitlement service
cd entitlement
npx wrangler kv namespace create GRANTS                # copy the id into wrangler.toml
npx wrangler deploy                                   # -> bookshop-entitlement.<account>.workers.dev
printf '%s' "$(cat /tmp/stage-secret)" | npx wrangler secret put AUTH_SECRET

# 4. prove it from the outside
cd ..
node entitlement/scripts/proof.mjs \
  --gate https://kwik-bookshop.<account>.workers.dev \
  --ent  https://bookshop-entitlement.<account>.workers.dev
```

`debug` モードのステージングサービスでは、設計上の仕様により、実際の購入を承認することは**できません**。ステージングの目的は、トークンの発行、ゲートの検証、べき等性、および失効といった一連の仕組み（plumbing）を検証することにあります。AppleやGoogleが本番環境のトランザクションを承認するかどうかを証明することはできません。それについては、本番環境の認証情報を使用する必要があります。

## プロダクション

同じWorkers、2つ目の環境、2つ目のバケット、2つ目のシークレットストア、そして**個別のKV**。

```bash
cd cloudflare
./scripts/upload.sh --remote --bucket bookshop         # production books
npx wrangler deploy --env production                   # gate: kwik-bookshop, bucket `bookshop`
printf '%s' "$(openssl rand -hex 32)" > /tmp/prod-secret
printf '%s' "$(cat /tmp/prod-secret)" | npx wrangler secret put AUTH_SECRET --env production
```

エンタイトルメントサービスには、ステージング設定に加えて4つの要素が必要ですが、最初の2つは問題が起きても気づきにくいものです。

| ステップ | コマンド | なぜ |
| --- | --- | --- |
| 独自のKV | `npx wrangler kv namespace create GRANTS_PROD`を取得し、次に`[[env.production.kv_namespaces]]`内のプレースホルダーを置換してください | wrangler は環境間でバインディングを継承**しません**。これを見落とすと、本番環境の書き込みが staging ネームスペースに行われ、staging のワイプによってそれらが削除されてしまう可能性があります。 |
| 6つの変数 | `[env.production.vars]`における状態 `VERIFY_MODE`、`TOKEN_TTL`、`PRODUCTS`、`APPLE_BUNDLE_ID`、`APPLE_ENV`、`GOOGLE_PACKAGE_NAME` | `vars`も継承されません。`wrangler deploy --env production --dry-run`が欠けている場合は警告が表示され、サービスは推測による動作を行わず、処理を拒否します。詳細は以下をご確認ください。 |
| 共有シークレット | `printf '%s' "$(cat /tmp/prod-secret)" \| npx wrangler secret put AUTH_SECRET --env production` | 本番環境のゲートの `AUTH_SECRET` と一致している必要があります。ステージング環境のものであってはなりません。 |
| Apple | `npx wrangler secret put APPLE_PRIVATE_KEY --env production` (`.p8`、実際の`\n`を含む)、`APPLE_KEY_ID`、`APPLE_ISSUER_ID` | App Store Server API クライアント JWT、ES256 |
| Google | `npx wrangler secret put GOOGLE_SERVICE_ACCOUNT_JSON --env production` | `purchases.products.get`、`androidpublisher` スコープ |

設定が不完全な状態のプロダクションWorkerは、中途半端に動作することはありません。それは**フェイルクローズ（安全側に倒れた停止）**となります。`PRODUCTS`が設定されていない場合、ストアが検証した結果を返す代わりに`503 products_not_configured`を返し、意味をなさない`TOKEN_TTL`に対しては`503 token_ttl_not_configured`を返します。また、`GET /health`の場合は理由（`PRODUCTS is empty: refusing to grant anything`、`AUTH_SECRET is not set: no token can be minted`）と共に`503`を返します。ストアに問題があると判断する前に、まず`/health`を確認してください。

次に、2つのコンソールで以下の操作を行います：

- **App Store Connect** → App Information → *App Store Server Notifications* → version 2 → URL `https://bookshop-entitlement.<account>.workers.dev/notifications/apple`.
- **Play Console** → 収益化 → *リアルタイム デベロッパー通知* → Pub/Sub トピック（`…/notifications/google` へのプッシュ サブスクリプション付き）

`TOKEN_TTL` には、セッションではなく、最大のブックのダウンロードにかかる時間を設定してください。**トークンのTTL（有効期限）が、権限失効までのタイムラグとなります**。ゲートはステートレスであるため、返金されたユーザーであっても、保持しているトークンの期限が切れるまではそのまま利用を継続できてしまいます。

## 操作

| タスク | コマンド | 備考 |
| --- | --- | --- |
| ブックをリパックする | `kwik bookserver pack bookOne`、次に`./scripts/upload.sh --remote --bucket bookshop` | 再デプロイ不要：オブジェクトキーはリクエストパスを使用します |
| ステージングを消去 | `./scripts/wipe-bucket.sh --remote bookshop-sandbox` | `--i-mean-production`がないと、書き出しに失敗します |
| ユーザーを1名削除する | `npx wrangler kv key delete "user:u_8f21" --namespace-id <id> --remote` | また、`txn:<platform>:<id>`の削除、またはリプレイによる再付与も行われます。 |
| 助成金を調査する | `npx wrangler kv key get "user:u_8f21" --namespace-id <id> --remote` | 値はブックのリストです |
| シークレットを回転させる | 新しい値 → `secret put AUTH_SECRET` が**両方の**Workerに適用されました | すべてのライブトークンが401エラーを返すようになります。アプリは、次に `403` が行われた際、または再起動した際にリフレッシュされます。トラフィックの少ない時間帯に実施してください。 |
| ゲートを監視してください | `npx wrangler tail kwik-bookshop` | 401のスパイクは認証エラー（secret mismatch）、403のスパイクはクライアントのリフレッシュ失敗を示しています。 |
| サービスを確認する | `curl -s https://bookshop-entitlement.<account>.workers.dev/health` | `{verifyMode, tokenTtl, apple, google, grants}` を返します |
| `/entitlement`からの`501` | — | `verification_not_configured`: クレデンシャルが不足しています。**設計上、アクセスは拒否（fail-closed）される仕様**であり、許可されることはありません。 |

当番の方へ、以下の2点をお願いします：

1. **Appleの返金がまだ届きません。** `/notifications/apple` この実装ではASSN JWSチェーンが検証されないため、`501` 回の回答が `live` モードで行われます。検証が可能になるまでは、Appleの返金を（上記の `kv key delete` ペアを使用して）手動で取り消し、`TOKEN_TTL` をエクスポージャーウィンドウとして扱ってください。
2. **Googleの返金は実際に発生します** — RTDNルートが解析と取り消しを行い、その証拠がそれを証明します。

## 本ページが保証しない事項

ライブ検証のパスは記述されていますが、ここではまだ実行されていません。Appleの `.p8` やPlayのサービスアカウントが使用されていないため、証明されているのはリクエストの形式とフェイルクロース（fail-closed）の動作であり、ストアからの応答ではありません。サンプル内の識別子はインストールごとのIDであるため、保証の範囲が限定されています。実際のカウントを使用するデプロイメントでは、アカウントIDを `user` として使用し、`storeUser` をクロスチェックとして保持する必要があります。また、現在 `wrangler.toml` には本番環境のKVバインディングが不足しています。上記のテーブルがその修正案です。
