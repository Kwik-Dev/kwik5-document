---
title: "ユーティリティ"
chapter: true
weight: 18
translation: machine
translated_model: gemma4:26b-mlx
source_hash: ebf8f0caba6ff21f
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** `kwik install`、`kwik font`、および `kwik psd`（SPEC.md §27）について、詳細は `docs/UTILITIES.md` を参照してください。

`Kwik-Dev/kwik5-project-template`に同梱されていた3つのスクリプトを、以下の3つのコマンドで置き換えることができます：

| 旧スクリプト | コマンド |
|---|---|
| `update_kwik.sh` / `.bat` | **`kwik install`** — リタイア済み |
| `fetch_google_fonts.sh` | `kwik font` |
| `create_layered_psd.py` | `kwik psd` |
| `BookServer/compress_assets/main.lua` (Solar2Dアプリ) | **`kwik bookserver pack`** |

このワークは、バンドルされたスクリプト `pack_assets.py` です。`kwik bookserver pack` はその入り口となるため、このステップは「スクリプトを実行する」というよりも、ストアのパイプラインの一部として機能します。

```bash
kwik bookserver pack bookFree bookOne            # no names: every app with an assets/ folder
kwik bookserver pack bookOne --server /tmp/shop --json
```

これは `Solar2D/App/<book>/assets/` を走査し、`bookshop/<book>/assets.json`、`bookshop/<book>/<assetDir>/<page>.zip`（それぞれがランタイムの想定場所である `<page>/` をルートとするアーカイブ）、およびオンラインのサムネイルである `bookshop/<book>/bg.png` を書き込みます。これはストアが取得するツリー構造であり、各アーカイブにはインストール済みのコピーに対してアップデートが可能であることを示す `date` と `size` が含まれています。テンプレートの Solar2D アプリは、生成された `.command` を外部コマンドとして実行することで同様の処理を行っていたため、Simulator が必要でした。しかし、本ツールは `python3` さえあれば動作します。サンプルプロジェクトにもテンプレートにも、もはやパッカーは含まれていません。

> **`update_kwik` スクリプトは廃止されました。** モジュールのインストールは、**CLIのネイティブ機能**になりました。`kwik install` がリリースを解決してアセットの sha256 を検証し、一時的なツリーに展開して `lua_modules/kwiksher` を入れ替え、リリースの他の `lua_modules` をコピーした上で、Simulator のスキンをインストールします。
>
> **スクリプトのパスが指定されていません**。`--installer` を渡すことは**使用上の誤り**であり、単にフラグが無視されるわけではありません。以前に別のインストーラーを選択した呼び出しが、成功したかのように見えてしまうことがあってはなりません。

## `kwik install`

```text
kwik install [path] [--tag <tag>] [--plugin <file.tgz>] [--no-modules] [--no-skins]
                    [--yes] [--force] [--dry-run] [--json]
```

インストールを実行すると、プロジェクト内とマシン全体のグローバルなSkinsディレクトリの両方に書き込みが行われるため、コマンド実行時には**まず承認が求められ**、デフォルトの設定は**「いいえ（no）」**になっています。

0. **承認を求めます。** プロンプトには、リリース名、ダイジェストのプレフィックス、ターゲットの `lua_modules`、および skins ディレクトリが表示されます。`--yes` は非対話形式で受け付けます。`--dry-run` はプロンプトを表示しません。回答できない stdin が入力された場合は、処理を続行した上でその旨を表示します。
1. **リリースを解決します。** `--tag` がピン留めされている場合はそれを、そうでない場合は **プラグインのtarballを公開している最新のリリース**（`latest`ではなく、リリースを順に辿ります）を使用します。指定がない場合は **5** となります。
2. アセットを一時ファイルに**ダウンロード**します。ダイジェストを検証し、不一致がある場合は `sha256` → **4** となります。
3. **一時的なツリーに展開**してから `Solar2D/lua_modules/kwiksher` を置き換えます。これは唯一のアトミックなステップであり、展開に失敗した場合でも元のツリーはそのまま保持されます。
4. `--no-modules`でない限り、リリースの他の`lua_modules`（`kwiksher`以外のすべて）を**コピー**します。
5. `--no-skins`でない限り、**スキンを**Simulator skinsディレクトリにインストールしてください。
6. マニフェストに `plugin.tag`、`plugin.digest`、および `plugin.installedAt` を記録してください。

```bash
$K install --dry-run           # show the plan, prompt nothing, write nothing
$K install --yes               # accept the prompt non-interactively
$K install --tag 20260601-1200 # pin a release
$K install --plugin ./kwik5-plugin.tgz
```

`--plugin <file.tgz>`はローカルのtarballをインストールするため、ダウンロードをスキップします。オフライン環境や開発用途に適しています。`--force`は、タグが一致している場合でも再インストールを行います。

`kwik new` ステップ5と同様に、`kwik update` も自身のコンテキスト内で同じ作業を行います。`new` は**プロンプトを表示しません**（プロジェクトの作成自体がリクエストとなります）。また、このコマンドによって `kwik update` が `--tag`、`--force`、および `--no-skins` を取得します。

> **注意点：** `lua_modules` のコピーは**加算方式**です。以前のシェルスクリプトでは削除されていたアップストリームのモジュールが、そのまま残ってしまうことがあります。プラグインツリーの入れ替えのみがアトミック（不可分）に行われます。

## `kwik font`

```text
kwik font [list] [--json]                       # the pinned catalog
kwik font fetch [--font <name>]… [--target <dir>] [--force] [--dry-run] [--json]
```

カタログには、旧スクリプトの**正確なファイル名**（`Roboto-Regular.ttf`、`Roboto-Bold.ttf`、`Roboto-Italic.ttf`、`Roboto-Medium.ttf`、`NotoSansJP-{Regular,Bold,Medium}.ttf`）に加え、それぞれのURLと`sha256`が保持されています。`--font`はファイル名（`Roboto-Regular`）を選択するもので、繰り返し実行が可能です。

- `fetch` は sha256 検証を伴うダウンロードを行います。すでに一致するファイルが存在する場合は **`skipped`** と表示されるため、2回目以降の実行で変更は発生しません。
- ブックの解決時にはデフォルトのターゲットは`Solar2D/App/<book>/assets/fonts`となり、それ以外の場合は`Solar2D/fonts`となります（スクリプトの互換性を維持していますが、警告が表示されます）。
- **`list`はオフラインで動作し**、プロジェクトを作成する必要もありません。

```bash
$K font                                              # the catalog
$K font fetch --font Roboto-Regular --font NotoSansJP-Regular
```

## `kwik psd`

```text
kwik psd [new] <config.yaml> [--out <scene.psd>] [--layers-dir <dir>]
                    [--size WxH] [--script <path>] [--dry-run] [--json]
kwik psd check <config.yaml> [--json]
```

- **`check`はネイティブ環境で動作します** — Pythonは不要です。YAML形式のシーン仕様を読み込んで検証し、プロジェクトの`build.settings`の向き（デフォルトは横向き **1920 × 1280** / 縦向き **1280 × 1920**。旧スクリプトの1920 × 1080とは異なります）に基づいてキャンバスを解決します。さらに、各レイヤーの境界を報告し、範囲外のレイヤーをフラグで通知します。
- **`new`** は、**CLI同梱版**のスクリプト上で Python ツールチェーン（`psd-tools` / `Pillow` / `PyYAML`）を実行します。`--script <path>` を使用すると、この動作を上書きできます。出力として `scene.psd` と、レイヤーごとに 1 枚の PNG ファイルが書き出されます。

**再実装ではなくラッパーを採用しているのは、意図的な設計です：** レイヤー構造を持つPSDを作成するには、PSDライターとテキストラスタライザーが必要となり、軽量なGoホストの規模が膨らんでしまうためです。`kwik psd`は`python3`をラップし、`kwik record`は`ffmpeg`をラップ、そして`doctor`がツールをチェックします。

インタープリタや依存関係の不足は、**診断済み**の失敗です。Pythonのエラーは終了コード8、設定ミスは1または3となります。

## `kwik icon`

```text
kwik icon [list]
kwik icon new <source.png> [--out <dir>] [--target …] [--fit …] [--padding %] [--dry-run] [--json]
kwik icon render <dir|psd>      # re-cut every image from the edited PSD
kwik icon check <dir>           # sizes + the iOS no-alpha rule (exit 3)
kwik icon install <dir>         # copy into Solar2D/ (Images.xcassets, AndroidResources/res, …)
```

SPEC.mdの§29および`kwik5-CLI`内の`docs/ICONS.md`を参照してください。これは、1枚の正方形のアートワークから、iOS / Android / ローンチ / スプラッシュ / デスクトップ用のすべてのアイコン画像を生成し、レイヤー構造を持つ`icon.psd`へと変換してインストールします。`check`はネイティブ環境（Python不要）で動作しますが、`new`/`render`の実行には`pillow`、`numpy`、および`psd-tools`が必要です。PSD内の指定されたレイヤー名（`background`、`icon`、`foreground`、`splash`）が「信頼できる唯一の情報源（source of truth）」となるため、`render`は常にPhotoshopの状態と一致します。自動生成されるサイズ表については[App Icon Launch/Splash image]({{% relref "/essentials/app_icon_launch_splash" %}})を、フラグについては[Commands]({{% relref "/kwik_CLI/commands" %}})を確認してください。

## エラーとフラグ

§13の分類（変更なし）:

| コード | 意味 |
|---|---|
| 1 | 使用方法（削除された `--installer` を含む） |
| 3 | 競合が発生しています（ターゲットが存在しますが、`--force` がありません） |
| 4 | ネットワーク / API / **チェックサムの不一致** |
| 5 | 利用可能なリリースアセットがありません |
| 8 | インストール / ツールの失敗 |
| 9 | プロジェクトではありません |

これら3つはすべて `--dry-run` と `--json` を受け取り、`--force` で上書きを行います。`kwik install` は承認プロンプトのために `--yes` を取得します。すべての外部ダウンロードは**ピン留めされ、sha256によって検証されます**。不一致が発生した場合は exit 4 で終了し、ファイルがサイレントに読み込まれることはありません。

## エディターコマンド

このリポジトリには、エディターコントローラーを制御する**`kwik editor`**（詳細は`docs/EDITOR.md`に記載）も含まれています。これは、実行中のSimulatorに対しては1つの`noun [verb]`コマンド、JSONLセッションに対しては`--headless`を使用します。これは（`lua/commands/editor.lua`）として実装されていますが、本稿で扱うSPECセクションの範囲外となります。

## 次へ

- [kwikのインストール]({{% relref "/kwik_CLI/install" %}}) — バイナリ自体の取得
- [プロジェクトの作成]({{% relref "/kwik_CLI/new" %}}) — 現在は `kwik install` と呼びます
- [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}}) — `kwik update`
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコード
