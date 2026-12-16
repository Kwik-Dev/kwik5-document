---
title: ストアでの購入（確認済み）
weight: 4
aliases:
  - "/advanced/bookstore/paid_iap/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 586e547352f59ef0
translated_at: "2026-12-16"
---

App StoreやGoogle Playを通じてブックを販売する場合、一見すると解決済みのように思えます。`iap_badger`が決済を行い、デバイス上に`unlock_<book>`を記録するという仕組みです。しかし、そのフラグはアプリ自身のストレージ内に保存されており、ページを提供するブックショップはサーバー上にあります。この2つの事実を整合させなければ、ショップは誰にでも公開されている状態になるか、あるいは有料顧客に対しても閉ざされた状態になってしまいます。

このページでは、その整合性を実現するための設計である**model C**について説明しています。このモデルでは、ストアのトランザクションが所有するサーバーによって検証され、そのサーバーがどのユーザーにどのブックの権利があるかを決定します。そして、データを制御するWorkerは、署名の検証のみを行います。

> ここで説明されている内容はすべて、現在2つのリポジトリに存在しています。一方のプラグインはコードにトランザクションを渡し、もう一方のサンプルには、デバッグモードで一連のプロセスを証明するスクリプトを備えたエンタイトルメントサービスが含まれています。どちらもまだリリースはされておらず、実環境（Apple、Google、およびそれらの返金通知）ではストアの認証情報が必要になります。最後のセクションでは、各要素のステータスを詳細に説明しています。

作業そのもの（2つのWorker、2組の環境ペア、両者が共有するシークレット、およびその後に実行される操作）は、[Store Purchases, Setup]({{% relref "paid_iap_setup.md" %}}) です。

## 一致しなければならない2つの真実

|  | 決定します | 居住地 | 偽造される可能性があります |
| --- | --- | --- | --- |
| ストア | そのお金が支払われました | Apple / Google | いいえ |
| デバイス | このインストールによって、ブックが開かれる可能性があります。 | `iap_badger` インベントリ | **はい**、ローカルストレージです |
| サーバー（このページ） | この**ユーザー**が**このブック**を所有していること | データベース | いいえ、取引が確認された場合のみです |

デバイスのみを信頼する本屋は、デバイスを編集できる人なら誰にでも開かれています。店舗のみを信頼する本屋では、誰が要求しているのかを判別できません。Model Cはこれらの中間に位置します。店舗の証明を一度検証し、その結果をユーザーに関連付けて保存することで、トークンによってリクエストごとにアクセスを許可します。

## エンドツーエンドのワークフロー

```mermaid
sequenceDiagram
    autonumber
    participant U as Reader
    participant App as Solar2D app<br>IAPBadger
    participant S as App Store / Google Play
    participant E as Entitlement service<br>holds AUTH_SECRET
    participant W as Worker<br>verifies tokens
    participant R as R2<br>private bucket

    U->>App: tap bookOne, buy
    App->>S: store.purchase(productId)
    S-->>App: transaction{receipt, identifier, productIdentifier, userId, state}
    App->>E: POST /entitlement {user, platform, productId, receipt, identifier}
    E->>S: verify: App Store Server API / Play Developer API
    S-->>E: valid, purchased, not refunded
    E->>E: upsert user → bookOne (keyed by transaction id)
    E-->>App: 200 {token: HS256(sub=bookOne, uid, exp)}

    App->>W: GET /bookshop/bookOne/assets.json<br>Authorization: Bearer token
    W->>W: verify HMAC with env.AUTH_SECRET
    W->>R: get bookshop/bookOne/assets.json
    R-->>W: object
    W-->>App: 200 manifest
    App->>W: GET /bookshop/bookOne/images/page1.zip (same token)
    W-->>App: 200 zip bytes
```

その図には、他の要素よりも重要な3つの特性があります。

- **アプリが `AUTH_SECRET` を保持することはありません。** アプリが保持するのは、有効期限付きの署名であるトークンです。署名を生成するキーは、エンタイトルメント・サービスと Worker の環境内にのみ存在します。
- 検証は購入時に一度だけ行われ、ダウンロードのたびに行われるわけではありません。ダウンロードの際は署名のチェックが必要となります。
- **トークンの有効期限は短いため**、返金やアカウントの停止が行われた場合は、トークンを更新しないことでその変更が適用されます。

## 2台目のデバイス、返金、または期限切れのトークン

同様の仕組みによって、単純な設計では対応できない3つのケースをカバーしています。

```mermaid
sequenceDiagram
    autonumber
    participant App as App on device 2
    participant S as App Store / Google Play
    participant E as Entitlement service
    participant W as Worker

    Note over App,S: restore: no new money, same proof
    App->>S: store.restore()
    S-->>App: transaction{…, originalIdentifier}
    App->>E: POST /entitlement (same receipt, new device)
    E-->>App: 200 {token}   (idempotent on transaction id)

    Note over S,E: refund / revocation
    S->>E: ASSN v2 / RTDN notification
    E->>E: delete user → bookOne
    App->>E: refresh at launch
    E-->>App: 403 not_entitled
    App->>W: (no token) → 401 · book stays unreachable

    Note over App,W: expiry mid-download
    App->>W: GET page2.zip (token expired)
    W-->>App: 403 token expired
    App->>E: refresh
    E-->>App: 200 {new token}
    App->>W: retry once → 200
```

`403 → refresh → retry once` のステップは、すでにプラグインの動作として組み込まれています。401/403 の分割によってそれが可能になっています（[こちらの規約]({{% relref "server.md" %}}#the-worker-answers-four-statuses)をご参照ください）。

**返金が行われても、すでに発行されたトークンが無効になることはありません。** Workerはステートレスであるため、署名と有効期限のみを検証します。そのため、返金前に発行されたトークンは、`exp`が経過するまで引き続き有効です。これが、`exp`がセッション単位ではなくダウンロード単位でサイズ設定されている理由です（**トークンのTTLが失効までのレイテンシとなります**）。また、リファレンスプルーフが、失敗したと見なすのではなく、生存しているトークンを主張する理由でもあります。即時の失効を実現するには、リクエストのたびにゲートがストアに問い合わせる必要がありますが、この設計はまさにそのラウンドトリップを回避するために存在しています。

## 要件一覧

### アプリ (Solar2D + IAPBadger)

| # | 要件 | 備考 |
| --- | --- | --- |
| A1 | ストアから返されるトランザクションをキャプチャします | `iap_badger` は、すでに以下の購入リスナーに渡しています：`productIdentifier`、`receipt`、`signature`、`identifier`、`originalReceipt`、`userId`、`state`。現在、このプラグインは製品名のみを転送しているため、それが変更の妨げとなっています。 |
| A2 | 紐付けを行うためのアイデンティティが必要です | ログイン情報、ライセンスキー、または初回起動時のアカウントが必要です。これらがない場合、認証されたトランザクションは、誰でもリプレイ可能なベアラーブロブとなってしまいます。 |
| A3 | トランザクションをentitlement serviceにPOSTします | 購入時および復元時にそれぞれ1回実行されます。バックオフを用いたリトライを行い、トランザクションIDによって冪等性を確保します。 |
| A4 | トークンをキャッシュしてください。キーは決してキャッシュしないでください。 | 起動時および `403` にリフレッシュされます。`auth(book)` は `{ Authorization = "Bearer " .. token }` を返します。 |
| A5 | デバイスに保存済みのコンテンツについては、オフラインのまま作業を継続できます | サーバーではなく、`<book>/copyright.txt`がそれを決定します。 |
| A6 | 決して `AUTH_SECRET` を出荷しないでください | Luaのバイトコードは読み取り可能です。出荷時にキーを渡さない限り、その門はただの飾りとなってしまいます。 |

### お客様のエンタイトルメントサービス

| # | 要件 | 備考 |
| --- | --- | --- |
| E1 | ストアでトランザクションを確認してください | Apple: App Store Server API (`GET /inApps/v1/transactions/{id}`、`.p8`で署名されたJWT) または従来の`verifyReceipt`。Google: サービスアカウントを使用した`purchases.products.get`。キーはここに保存されます。 |
| E2 | トランザクションIDをキーとした、`user → books`のストア | べき等性：リストア、リプレイ、または二重タップによって、2つ目の権限が作成されることはありません。 |
| E3 | 有効期限の短いHS256トークンを発行する | `sub` = ブック（またはショップ全体）、`uid`、`iat`、`exp`。サイズは最小ではなく、最大のダウンロード量である`exp`に基づきます。 |
| E4 | 返金および権限の取り消しを監視します | Apple App Store Server Notifications V2、Google Real-time Developer Notifications。返金が行われた場合は、単に非表示にするのではなく、権限そのものを削除する必要があります。 |
| E5 | ログにレシートを残さず、迅速に回答します | 購入時に1回のみ通信を行います。トランザクションIDを保存し、レシートのblobは保存しないでください。 |

### Worker（構築済み）

| # | 要件 | 備考 |
| --- | --- | --- |
| W1 | `env.AUTH_SECRET` で署名を検証してください | 定数時間での比較を行い、アプリ内にバケットの認証情報は保持しません。 |
| W2 | 回答 `401` 匿名、`403` 不良/期限切れ、`404` 不足、`200` オブジェクト | ストアのリトライポリシーは、まさにこの分割に依存しています。 |
| W3 | 可能な限り、トークンのスコープをブックに設定してください。 | パス内に `sub` が含まれています。そのため、`bookOne` トークンが `bookFree` を読み取ることができません。 |
| W4 | プライベートバケットからのみストリーミングする | 公開バケットのURLや、署名付きURLの漏洩は `assets.json` において発生しません。 |

## このデザインに必要なエンドポイント

```
POST /entitlement
{ "user": "u_8f21", "platform": "apple", "productId": "bookOne",
  "receipt": "<base64>", "identifier": "<transaction id>" }

200 { "token": "eyJhbGciOiJIUzI1NiJ9…", "expiresAt": 1797318000 }
403 { "error": "not_entitled" }
409 { "error": "already_entitled" }          // optional, for a friendly UI
```

```
POST /notifications/apple     // ASSN V2 signedPayload
POST /notifications/google    // RTDN Pub/Sub push
204
```

図面では示唆されていますが、上記のリストには欠けているエンドポイントが1つあります。それは、アプリが「再試行」できる機能です。返金、再インストール、あるいはダウンロードの途中でトークンが期限切れになった場合、いずれもアプリ側には使用可能なトークンが残っていない状態となります。その際、すでに手元にないレシートを再送することは不可能なのです。

```
GET /entitlement?user=u_8f21[&book=bookOne]
200 { "token": "…", "expiresAt": 1797318000 }   // scoped to what that user owns
403 { "error": "not_entitled" }
```

トークンはWorkerから以下のように見えます：

```json
{ "sub": "bookOne", "uid": "u_8f21", "iat": 1797314400, "exp": 1797318000 }
```

`sub` は、Worker がチェックする内容と一致している必要があります。リファレンステストベッドでは、リクエストパス内に表示される必要があります。これにより、ある book のトークンが別の book で使用されるのを防ぎます。

## AppleやGoogleを使用しないテスト方法

`iap_badger`は**Simulator上のデバッグモード**で動作するため、実際のストアを介さずに購入を完了できます。エンタイトルメントサービス専用の`VERIFY_MODE`を用意してください：

| モード | 動作 | 使用する |
| --- | --- | --- |
| `debug` | シミュレーターによる合成トランザクションは受け入れますが、実アプリのレシートを含むものはすべて拒否します | ローカル環境、またはCIで一連のチェーンを実行する |
| `live` | 実際のストアのレスポンスのみがカウントされます | ステージングおよびプロダクション |

信頼するよりも拒否すべき2つの事項 `live` があります。リファレンス実装では以下の通りです。1つ目は、検証不可能なレシートです（Appleの `.p8` / Playのサービスアカウントが不足している場合 → `501` となり、決して「承認」にはなりません）。2つ目は、JWSチェーンを検証できないAppleの通知です。ASSNペイロードには署名が施されているため、Appleの証明書チェーンを確認できないデプロイメントは、ボディをそのまま信じるのではなく、`501` に対して `/notifications/apple` を回答する必要があります。

これは Worker の `GATE_MODE` スイッチ（`strict`, `forbid-once`, `reject-all`）を反映したもので、これによりトークンの期限切れを待たずに `403` リトライパスを確認できるようになりました。

## 現状の機能と、今後構築すべき機能

| 作品 | 状態 |
| --- | --- |
| `book.url`, `book.headers`, `book.auth(book)` | **リリース済み** (`20261215-0626`) |
| `401`：リトライなし、`403`：1回のみリトライ、ブックごとの失敗、到達不能 ≠ 未購入 | リリース済み |
| HS256の検証、プライベートバケット、401/403/404/200のステータスを確認するワーカー | リファレンスとして**shipped**（サンプルでは`cloudflare/`、kwik5-cloudでは`bookshop-testbed`） |
| トランザクションを受け取るアプリ (A1) | **実装済み**（プラグインのPRによる）: `feat/bookstore-purchase-transaction`、`purchaseListener(product, transaction)`、`IAP.lastTransaction`、および `command:purchaseCompleted` で行われるトランザクション — 購入と復元 |
| 本屋でのアイデンティティ (A2) | **実装済み**（サンプルPR：`feat/bookstore-model-c`）：インストールごとのID（Application Support内の`install_id.txt`）に加え、Appleの`appAccountToken`およびGoogleの`obfuscatedExternalAccountId`から記録される`storeUser`を使用します。インストールごとのIDだけでは保証として不十分です。別のデバイスでのレシートの再利用を防ぐには、ストア独自のユーザーIDが必要となります。 |
| エンタイトルメントサービス (E1–E5) | こちらも実装済みです：`cloudflare/entitlement/` — `POST`/`GET /entitlement`, `/notifications/apple`, `/notifications/google`, `/health`; KV内でのグラント; ゲートの`AUTH_SECRET`を使用して発行されたトークン |
| AppleおよびGoogleによる検証 | **実装済みのシェイプ（認証なしでは未検証）**: ES256 クライアント JWT + `GET /inApps/v1/transactions/{id}` (`appAccountToken`, `revocationDate → 403`), `purchases.products.get` (`obfuscatedExternalAccountId`)。`VERIFY_MODE=live` は、受け入れるのではなく `501` に回答します。 |
| Apple ASSN チェーンの検証 | **意図的な欠落**: 未署名のボディを信頼する代わりに、`501` を `/notifications/apple` としてライブ回答します。デバッグ、パース、および取り消しを行います。 |
| 返金・権利取消の手続きについて | **実装済み**: 両方の通知ルートが権限を取り消します。返金前に発行されたトークンは `exp` まで引き続き有効であるため、TTL がそのまま失効までのレイテンシとなります。 |
| チェーンの証明 | `cloudflare/entitlement/scripts/proof.mjs` — 12の検証事項: 購入 → トークン → ゲート `200`、冪等なリプレイ、別の主体に対する `409`、返金 → リフレッシュ `403` → ゲート `401`、そして、返金前のトークンが偽装されるのではなく生存していることが検証されていること |

これらはまだリリースされていません。A1はプラグインのブランチであり、サービスはサンプルブランチです。また、どちらにもタグは付けられていません。ストアアカウントがなければ証明できないのは、残りの2つのライブな構成要素、つまりAppleまたはGoogleによる実際のトランザクションへの応答と、ASSNペイロードの証明書チェーンのみです。それ以外のすべては、デバッグモードの `proof.mjs` によって保証されます。
