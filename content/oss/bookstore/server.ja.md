---
title: ブックサーバー
weight: 3
aliases:
  - "/advanced/bookstore/server/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: fd3f8bafe9434fd9
translated_at: "2026-12-16"
---

## 準備

ブックプロジェクトを公開すると、CLIによってbookshopフォルダがパックされます。

```bash
kwik bookserver pack bookFree bookOne
```

`pack_assets`は`Solar2D/App/<book>/assets/`を歩き、1ブックごとに以下のように記述します：

* `bookshop/<book>/assets.json` — `{ "<assetDir>": [ { "<page>": {date, size} }, … ] }`、`downloadManager.saveDownloadablesAsJson()`の形状をデコードします。`date`と`size`はアーカイブのmtimeとバイトサイズであり、`isUpdateAvailable()`はこれらをデバイスにインストールされているものと比較します。
* `bookshop/<book>/<assetDir>/<page>.zip` — ページフォルダごとに1つのアーカイブを用意してください。**`<page>/`をルート**とし、ランタイムがそれを`Application Support/<book>/<assetDir>/`に展開した後、`<page>`を1レベル上に移動させるためです。
* `bookshop/<book>/bg.png` — オンラインサムネイル（`images/page1/bg@4x.png`）

コマンドラインからブックを指定するか、あるいは何も指定しないことで、すべてのアプリを `assets/` フォルダでパックします。また、`--server <dir>` は `<project>/BookServer/bookshop` 以外の場所に書き込みます。

これは、テンプレートに同梱されていたSolar2Dアプリ（`BookServer/compress_assets/main.lua`）に代わるものです。従来のアプリは生成された`.command`を呼び出す仕組みだったため、Simulatorとシェルが必要でした。現在、パッカーはkwik-CLIの一部となっており（二重に存在することはありません）、サンプルには含まれなくなりました。

結果は、ブックごとに1つのフォルダにまとめられます。

```
BookServer/bookshop/bookFree
  assets.json            { "<assetDir>": [ { "<page>": {date,size} }, … ] }
  bg.png                 the online thumbnail
  images/page1.zip  page2.zip  page4.zip
  audios/long.zip  short.zip  sync.zip
BookServer/bookshop/bookOne
  assets.json  bg.png  images/page1.zip  page2.zip  audios/…
```

`kwik bookserver pack bookFree bookOne` はまさにそのツリーを書き込み、これによってこのサンプルの `bookshop/` が生成されます。あらゆるものと組み合わせてお使いいただけます：

```bash
kwik bookserver pack bookFree bookOne
python3 -m http.server 8080 --directory BookServer
curl -s http://localhost:8080/bookshop/bookFree/assets.json
```


注意：Use Online Image が true に設定されている多言語対応のブックストアの場合、サムネイルは、例えば以下のように book フォルダーに lang ID が追加された状態でリクエストされます。

* http://localhost:8080/bookshop/bookFreeen/bg.png

    This sample has no language versions (`versions = {}`), so nothing is appended. With versions,
    BookServer needs one folder per language and the script lists each of them:

    ```lua
    local onLineImages = {
        {project = "bookFree", serverFolder = "bookFreeen", image = "assets/images/page1/bg@4x.png"},
        {project = "bookFree", serverFolder = "bookFreejp", image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne",  serverFolder = "bookOneen",  image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne",  serverFolder = "bookOnejp",  image = "assets/images/page1/bg@4x.png"},
    }
    ```

    See [Book Versions]({{% relref "versions.md" %}}) for the model side.

---
## http-server

http-serverを準備し、BookServerフォルダの内容を入れてください。

http-server

```
cd BookServer
http-server

  http://127.0.0.1:8080
  Hit CTRL-C to stop the server
```

* http://localhost:8080/bookshop/bookFree/assets.json

    The URL in App/bookstore.lua must match the folder `setServerFolder()` names:

   ```lua
    -- App/bookstore.lua
    model.URL = "http://localhost:8080/bookshop/"
    ```

    The store fetches `<URL><book>/assets.json` at startup, so with the server down the console
    shows one failed request per book (`error in fetchAssets`) and the embedded books still open.

----
## プライベートなブックショップ：ブックごとのオリジンとクレジット

`model.URL`はすべてのブックのベースとなるもので、これ単体ではストアはリクエストヘッダーを一切送信しません。そのため、すべてのブックショップはワールド・リーダブル（誰でも読み取り可能）である必要があります。これにより、有料のブックにおける`productNames`やIAPフローは形式的なものとなります。`assets.json`からURLを読み取った人は、誰でもzipを取得できるからです。

したがって、ブックが自身のサーバーを指し示し、独自の認証情報を持たせることが可能です (issue #61):

```lua
-- App/bookstore.lua
model.books.bookOne = {
  name = "bookOne",
  -- … titles, isFree, isOnlineImg, productNames …

  -- this book's bookshop; falls back to model.URL
  url     = "https://media.example.com/bookshop/",

  -- static headers, for a token that cannot expire (a shipped one is not a secret)
  headers = { Authorization = "Bearer …" },

  -- or a provider, called for every fetch, so the token can be short-lived
  auth    = function(book)
    return { Authorization = "Bearer " .. mint(book) }
  end,
}
```

* `url`を実行すると、そのブックの`assets.json`、**すべての**`<assetDir>/<page>.zip`、およびオンラインのサムネイル`<url><book><version>/bg.png`が移動します。これら3つの要素は常にセットで移動します。ブックの一部だけを移動させることはできません。
* これらのリクエストには、それぞれ `headers` と `auth` が送信されます。`auth` は、最新の状態を保持できるため、キーごとに優先されます。`nil` が返される場合は、プレーンな GET リクエストとなります。これはリクエストごとに一度実行されるため、トークンの有効期間は、作成した設定と全く同じになります。
* `auth()`が再度呼び出された後、`403`は**1回**リトライされます。これはエラーではなく、トークンの期限切れが一般的なケースです。`401`はリトライされません。いずれの場合も、そのブックはダイアログに表示されるメッセージと共に失敗し、「未購入」になるのではなく、*アクセス不能*な状態のままとなります。同じパス内にある他のブックには影響されないため、混合ライブラリ（公開されているブックと制限されているブックが混在している場合）でも、両方のダウンロードが可能です。
* どちらのフィールドも設定されていない場合、ストアはヘッダーなしで `<model.URL><book>/…` を取得します。これはサンプルと全く同じ動作であるため、既存のプロジェクトに変更を加える必要はありません。

サーバーの制御はユーザー側にあります。ストアはフックが返した内容のみを送信します。Journey Storeの `POST /v1/entitlement/…` ルートは一つの形態（R2バケットを直接アクセス不能に保ち、リクエストごとに短期間有効なトークンを発行する）ですが、プライベートなR2バケットの前にWorkerを配置するだけで試用可能です。`Authorization` が届かない場合は `401` を、トークンが拒否または期限切れの場合は `403` を、オブジェクトが実際に存在しない場合は `404` を返し、それ以外の場合はオブジェクトをストリームとして配信します。

> トークンをクエリ文字列で送信することはできません。ストア側ですでに独自のキャッシュバスター（マニフェストとzipには `?a=<os.time()>`、サムネイルには `?time=<os.time()>`）が付与されているため、 `url` 内に `?t=<token>` を含めると、2つ目の `?` として書き換えられてしまいます。認証情報はヘッダーとして渡す必要があります。そのために `headers` や `auth` が用意されています。

### 本屋さんの居場所 — Cloudflare R2

サンプルは `BookServer/bookshop/` と `python3 -m http.server` を使用しています。デプロイメントでは同じツリーを **Cloudflare R2** から配信します。本セクションで説明するのはこのオプションです。バケットがプライベートに保たれ、その前段にある **Cloudflare Worker** がこのストアから送信される `Authorization` ヘッダーをチェックするため、これは有料のブックショップに最適な選択肢となります。

各環境に1つずつ、計2つのバケット。ストレージクラスはStandard：

| バケット | 〜向け | ライフサイクル |
| --- | --- | --- |
| `bookshop` | プロダクション | 有効期限なしのルール |
| `bookshop-sandbox` | テストベッド、および未出荷のすべてのもの | 有効期限なしのルール |

アカウントごとに1回のみ作成できます：

```bash
npx wrangler r2 bucket create bookshop-sandbox   # needs Workers R2 Storage: Edit
npx wrangler r2 bucket create bookshop
```

または、ダッシュボードの **R2 → Create bucket** からも同様です。Bookstoreのコンテンツは**アーティファクトではなくインベントリ（在庫）**です。本のコンテンツを、設計上 `art/` オブジェクトが30日後に期限切れとなるレンダー用バケット `kwik` / `kwik-sandbox` に入れてはいけません。どちらのbookshopバケットにもライフサイクルルールを設定しないでください。期限切れになった本は、お客様がダウンロードできなくなってしまうためです。削除する場合は、cronではなく、必ず明示的なワイプ（wipe）を行ってください。

#### オブジェクトキーはリクエストパスです

Workerは先頭のスラッシュを削除してそのキーを読み取るため、ストアが構築するURLとバケットのレイアウトは同一のものになります。

```
GET /bookshop/bookOne/assets.json       -> bookshop/bookOne/assets.json
GET /bookshop/bookOne/images/page1.zip  -> bookshop/bookOne/images/page1.zip
GET /bookshop/bookOne/bg.png            -> bookshop/bookOne/bg.png
```

生成されたツリー `kwik bookserver pack` を、そのレイアウトを維持したままアップロードしてください：

```bash
cd BookServer
for f in $(find bookshop -type f); do
  npx wrangler r2 object put "bookshop-sandbox/$f" --file "$f" --remote
done
```

#### Workerは4つのステータスに対応しています

```toml
# wrangler.toml
[[r2_buckets]]
binding = "BOOKS"
bucket_name = "bookshop-sandbox"    # bookshop in production
```

| リクエスト | 回答 | ストアの機能について |
| --- | --- | --- |
| `Authorization` ヘッダーなし | **401** | 再試行は行われません。ブックは「未購入」ではなく「アクセス不可」と表示され、ダイアログにメッセージが表示されます。 |
| トークンが拒否されたか、期限切れです | **403** | `auth()`を再度呼び出し、**一度だけ**リトライします |
| オブジェクトが本当に見つかりません | **404** | そのブックのみで失敗が発生します。403エラーとは無関係です。 |
| 有効なトークン | **200** | 拡張機能からオブジェクト `content-type` をストリームします |

```bash
openssl rand -hex 32 > .deploy-secret    # the secret the Worker verifies tokens against
npx wrangler secret put AUTH_SECRET      # paste that value; it is never in wrangler.toml or the app
npx wrangler deploy                      # -> https://<worker>.<account>.workers.dev
```

`openssl rand -hex 32` は、そのファイルに 64 文字の 16 進数のみを書き込みます。

```console
$ cat .deploy-secret
4f3a9c1e77b2d0a5c8e61f04d9b73a2c5e08f1d6b4a97c3e2f5d81b0a6c4e93f
```

その文字列は `AUTH_SECRET` です。ファイル名は、このチェックアウトが保持している場所にのみ存在し、そこには `AUTH_SECRET=…` ではなく、生の値を保持しています。すでにお持ちのシークレットも同様の方法で格納されます： `printf '%s' '<your value>' > .deploy-secret`。

`wrangler secret put`は**名前**を受け取り、値は別途入力する形式になっています。wrangler自身のヘルプでも、`key`について *"the variable name to be accessible in the Worker"* と説明されています。したがって、コマンド内の`AUTH_SECRET`はシークレットではなくキーであり、Workerはそれを`env.AUTH_SECRET`として読み取ります。値は、非表示のプロンプトで貼り付けるか、パイプで渡すことで設定できます。どちらの方法でも結果は同じです。

```bash
npx wrangler secret put AUTH_SECRET                                        # paste at "Enter a secret value:"
printf '%s' "$(cat .deploy-secret)" | npx wrangler secret put AUTH_SECRET   # or feed the file in
```

名前を使用するために、シェル変数や `AUTH_SECRET=` 行などの事前の準備は一切必要ありません。

ローカルの `wrangler dev` シークレット（`.dev.vars`、git-ignored）は、意図的に**異なる**値に設定されています。これは、一方のトークンでもう一方を検証することはできないためです。`.dev.vars` はキー（`AUTH_SECRET=<value>`）を指定するファイルであり、`.deploy-secret` は値のみを記述したものです。どちらも実行時に Worker によって読み込まれることはありません。Cloudflare が独自のコピーを保持し、`env.AUTH_SECRET` を注入します。

> App StoreやGoogle Playを通じてブックを販売する場合、ストアの取引を検証してトークンを発行するためのサーバーがもう一つ必要になります：[Store Purchases, Verified]({{% relref "paid_iap.md" %}})。

次に、有料のブックを指定します。`url`は**プレフィックス**であり、ストアが`<book><version>/`を付加します。

```lua
model.books.bookOne = {
  url  = "https://kwik-bookshop.<account>.workers.dev/bookshop/",
  auth = function(book) return { Authorization = "Bearer " .. mint(book) } end,
}
```

> Solar2DにはHMAC-SHA256が搭載されていないため、アプリ単体で署名付きトークンを発行することはできません。`auth()`で独自のエンポイントからトークンを取得するか、あるいは期限のない静的なトークンを`headers`に持たせる必要があります。

Worker、HS256チェック、`mint.mjs`、`upload.sh`、`wipe-bucket.sh`、`check-contract.sh`、および401/403/404/200のアサーションを含む、上記すべての完全な実装は [`kwik5-sample-bookstore/cloudflare/`](https://github.com/Kwik-Dev/kwik5-sample-bookstore/tree/main/cloudflare) です。そのREADMEには、同様のテーブルに加え、create/verifyコマンド（`wrangler r2 bucket list`、`wrangler r2 bucket lifecycle list <bucket>`）が記載されています。

----
## アセットを更新する

ブックをリパックします — マニフェストの `date` / `size` は、インストール済みのコピーに対して、サーバー上に新しいバージョンが存在することを通知するためのものです。

```bash
kwik bookserver pack bookOne
```

ストアにはブックが `update` (`statusOf` → `update`) として表示され、ダウンロードによってインストール済みの `Application Support/bookOne/` ツリーが置き換えられます。アセットごとの更新エントリーポイントは存在しません。旧バージョンの `compress_assets` アプリには `command.updateAsset` がありましたが、CLIのパッカーはブック全体を書き換えます。これはべき等であり、どのページが移動したかを追跡するよりも効率的です。

---
## アセットフォルダ

* スプライトシート
* 音声の単語
* ビデオ
    * PNGを使用します
* パーティクル
* Web View


