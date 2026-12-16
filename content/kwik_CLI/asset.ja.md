---
title: "アセットライブラリ"
chapter: true
weight: 15
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 98439ffb3956d6d5
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** `kwik asset list|show|check|link|unlink|sync|html` (SPEC.md §23, §23.12)、および `layer add` / `layer set` の `--asset` ショートカット。

`kwik asset`を使用すると、CLI上でエディターの**asset editor**と同等の機能を利用できるようになります。これにより、`audio`、`video`、`particles`、`sprite`、`web`、および`sync`の各クラスが`<book>/assets/`内の実際のファイルを指すようになり、その使用状況が`<book>/assets/model.lua`に記録されます。

**この課題を解決します。** 現在、`kwik layer add --class video`は`properties.url`にプラグインのデフォルトのプレースホルダーが設定されたクラスファイルをレンダリングしますが、ランタイムに対してどのビデオファイルを再生するかを伝える仕組みがなく、`assets/model.lua`を書き込むこともできません。そのため、ユーザーは`layer add`のたびに、クラスファイルを編集して手動で`model.lua`を行う必要があります。

```text
kwik asset [list] [<book>] [<folder>]           list the files under <book>/assets
        [--page <p>]                            only images/<page>/ (or the page's audio)
        [--linked] [--orphans]                  annotate with / filter by model.lua links
        [--json] [--project <path>]

kwik asset show [<book>] [<folder>]             print model.lua: entries, paths, links
kwik asset check [<book>]                       report broken links and inconsistencies (exit 3)
kwik asset link <asset> [<layer>] --class <c>   set an asset on a layer (or a page, for audio)
kwik asset unlink <asset> [<layer>] --class <c> drop a link (and, with <layer>, the class reference)
kwik asset sync [<book>]                        reconcile model.lua with the code and the files
kwik asset html [<book>]                        write <book>/DESIGN-BOOK-ASSET.html
        [--out <path>]                          output path (default <book>/DESIGN-BOOK-ASSET.html)
        [--no-durations] [--json] [--project <path>]
```

エイリアス: `ls` → `list`, `use` → `link`, `doctor` → `check`, `page`/`report` → `html`. `--folder <name>` は `<folder>` 位置指定子のロングフォームです。

## `model.lua` はアセットモデルです

ファイルは `Solar2D/App/<book>/assets/model.lua` です。`path` は `assets/` の下にあるフォルダで、ファイルは `assets/<path>/<name>` です。また、`links` はページ/レイヤーのマップです。

```lua
local M = {
  audios = {}, sprites = {},
  videos = {
    { name = "kwikplanet.mp4",  path = "videos",         links = {} },
    { name = "logo_393645.mp4", path = "videos/myvideo", links = {} },
  },
}
return M
```

```lua
links = { { page = "video", layers = { "rect_0" } } }
```

1ページにつき、**クラスごとにレイヤー1つにつき1つのアセット**のみを使用してください。`link`は、同じセクション内の他のエントリから該当するレイヤーを削除することで、このルールを強制します。

## どのクラスがどの資産を指しているか

プロパティはクラスごとに異なります：

| クラス | アセット | 例 |
|---|---|---|
| `video` | `properties.url` | `videos/kwikplanet.mp4` |
| `video_png` | `properties.url` — 拡張子なしの**フォルダ**キー | `url = "videos/my_png_seq"` |
| `particles` | `properties.filename` （テクスチャではなく、**エミッター**） | `particles/air_stars.json` |
| `sprite` | `properties.filename` **および** `properties.sheetInfo` | `sprites/uma.png` / `sprites/uma.lua` |
| `web` | `properties.url`（`isLocal`を含む）、サブパスを保持 | `pages/app/index.html` |
| `audio` | `properties.filename` **および** `properties.folder` | `Crickets.wav` + `short` |
| `sync` | `audioProps.filename` **および** `textProps.sentenceDir` | `sync/alphabet.mp3` / `sync/alphabet` |

実際のビデオリンクは、1つのレイヤーと1つのクラスファイルで構成されます：

```lua
-- App/replacement/components/video/layers/rect_0_video.lua
properties = {
  target   = "rect_0",
  url      = "videos/kwikplanet.mp4",   -- <path>/<name> under assets/
  isLocal  = "true", autoPlay = "true", loop = "true", rewind = "true",
},
```

## `list`、`show`、および`check`

- **`list`** はコンソールの資産テーブルです。エディタと同様に `<book>/assets/` をスキャンし、フォルダごとに 1 セクションずつ出力します。`audios` は short/long/sync に分割され、`images` はページごとにグループ化されます。また、独自のファイルを持たない **folder asset**（`video_png` シーケンス）として `videos/<dir>/` もリストされます。`--linked` は各ファイルのリンクを `<page>/<layer>` として出力し、`--orphans` はリンクがないファイルのみを出力します。Lua は読み込まないため、`model.lua` がないブックでも動作します。実行のたびに再スキャンが行われるため、キャッシュはありません。
- **`show`** は `model.lua` を Lua として読み込み、各セクションのエントリを `name`、`path`、ファイルやフォルダの有無、およびそのリンクと共に表示します。書き込み処理は一切行いません。
- **`check`** は読み取り専用のヘルスレポートです。書き込み処理は行わず、問題が検出された場合は終了コード 3 で終了します。

| 検索中 | テスト |
|---|---|
| `broken` | エントリのファイルまたはフォルダが `assets/` の配下にありません |
| `dangling` | プロジェクト内に存在しないページ（またはレイヤー）の名前がリンクされています |
| `unlinked` | クラスファイルに `model.lua` エントリのないキーが指定されています |
| `stale` | コード内に参照されているエントリーやリンクはありません |
| `duplicate` | 同じキーを持つ2つのエントリ、または1つのセクション内の2つのエントリに含まれるレイヤー |
| `bad-entry` | 空の `name`、空のページ、`@2x`/`@4x` のみが含まれるファイル、フォルダではない `video_png` エントリ、`assets/www/` の下にない `web` エントリ |

## `link` — ファイルを選択し、レイヤーに設定します

`kwik asset link <asset> <layer> --class video --book <book> --pages <pages>`はエディターのワークフローをコンソール版にしたものです。レイヤーを選択し、アセットテーブルを開いて、ファイルを選び、保存します。

1. アセットとページを解決します。
2. 各ページのシーン内にレイヤーが必要です（存在しない場合は終了コード3で終了します）。
3. `components/<page>/layers/<layer>_<class>.lua`: - プラグインのデフォルト設定とクラステンプレートから**生成**されます。
     `layer add --class`, with the asset property filled in and any `key=value`
     applied; or
   - ファイルが存在する場合は、その場で上書き編集されます — `layer set`のテキストルールに基づいています。
     comments, ordering and every other key survive a re-link;
4. `--no-attach`でない限り、シーン内のレイヤーの`class={ … }`に`<class>`を追加します。
5. アップデート `<book>/assets/model.lua`: クラスのセクション内にあるエントリを検索または作成し、その `path` を設定して `links` に `<page>/<layer>` を追加します。その際、まず同じページのそのセクション内にある**他の**エントリから `<layer>` を削除してください。

**アセットの解決**は、以下の順序で試行されます。まずプロジェクト内の絶対パス、次にブックの `assets/` (`videos/kwikplanet.mp4`) からの相対パス、最後にすべてのフォルダを対象としたファイル名による検索です。ファイル名が複数のファイルに一致する場合は、**候補となるファイルをリストアップして exit 3** を返します。一致するファイルが見つからない場合は、検索したフォルダ名を提示して exit 3 を返します。ただし、`--copy` が指定されている場合は、ファイルは `<book>/assets/<folder>/` へコピーされます。

### `--class audio` にレイヤーがありません

```bash
$K asset link Thunder.wav --class audio --type short --page page1
```

これにより、`components/<page>/audios/short/Thunder.lua`とペアとなる`models/<page>/audios/short/Thunder.json`が書き込まれ、シーンの`components.audios.short`に`Thunder`が追加されます。`model.lua`では、`audios`は`{ page = "page1" }`のリンクを持つエントリを取得します（`layers`は含まれません）。

`--type` のデフォルト値は `short` です。その他のサブクラスには `long` と `sync` があります。`--page` は**必須**です（推論するためのレイヤーが存在しないため）。また、`<layer>` を渡すと終了ステータス 1 が返されます。

オーディオはレイヤー単位ではなく、ページ単位で管理されます。例外は `sync` **class** です。これにはレイヤー形式と `syncs` モデルセクションがあり、`--class audio --type sync` ではなく `<layer>` を使用します。

`--copy`は、CLIがピクセルやオーディオを書き込む唯一の場所であり、それは指示があった場合に限られます。`--force`がない限り、既存のファイルを上書きすることはありません。

## `unlink`および`sync`

- **`unlink <asset>`** は、エントリーからページ/レイヤーのリンクを削除します。さらに、明示的に `<layer>` と `--class` を使用することで、クラスファイルのアセットプロパティもクリアします。これにより、クラスはアタッチされたまま、他のプロパティは保持されます。これは `layer remove` ではなく、`link` の逆の動作です。**メディアファイル自体が削除されることはありません**。メディアファイルは、複数のページやブックで共有される可能性があるためです。
- **`sync`** は、手動での編集、エクスポート、またはマージの後に `model.lua` を信頼できる状態にします。各ページのシーンと各レイヤーのクラスファイルを読み取り、各クラスが指定するアセットと各ページの `components.audios[<type>]` リストを抽出して、それらを `model.lua` と比較します。

| レポート | 意味 | アクション |
|---|---|---|
| `linked` | 両方に記載されている | 翻訳対象のテキストを入力してください。 |
| `missing` | クラス名が指定されたアセット `model.lua` に存在しません | エントリーを追加してリンクを貼ります |
| `broken` | エントリが、`assets/` 配下にないファイルを指しています | レポート：終了コード3、または `--prune` によってドロップされます |
| `stale` | コード内で参照されていないエントリまたはリンク | レポート：`--prune` によってドロップされました |

`--prune`がない場合、`sync`は追加のみを行い、削除される予定の項目を表示します。エントリの並べ替えやセクションの新規作成は一切行われません。ファイルはテキストとしてマージされます。解析できない`model.lua`がある場合は、修正が必要な行とともに終了コード3で終了します。

## `html` — `assets/` ツリー全体を1つのページとして

`kwik asset html [<book>]`は`<book>/DESIGN-BOOK-ASSET.html`を書き出します。これは`<book>/assets/`内のすべてのファイルを、レビュアーの閲覧順にグループ化したものです。これには`ls`では確認できない3つの重要な要素が含まれています。**ピクセルサイズ**（1280×960以外のシートはビルドエラーとなります）、**固有の色**（単色のみのPNGはアートではなく、レンダリングの失敗を意味します）、そして**再生時間**（`ffprobe`。0.2秒のアンビエンスは20秒のループではありません）です。

```bash
$K asset html --book biscuit_design
# /…/Solar2D/App/biscuit_design/DESIGN-BOOK-ASSET.html
# 104 files · 32.7 MB · 79 images, 1 video, 9 audio, 15 sidecars
# 13 page folders hold no images
```

セクションは固定されており、以下の順序で構成されます：

| セクション | 表示内容 |
|---|---|
| **概要** | ファイル、合計サイズ、および種類別の内訳 |
| **スプライトシート** | 各シートの `width × height`、バイト数、およびカラー数 — サイズが異なるシートが含まれている場合にエラーとなる行です |
| **ビデオ** | 1ファイルにつき1つのプレイヤーを使用し、再生時間は `ffprobe`、PNGフレーム数は別途 `design_seq/` としてカウントされます。 |
| **オーディオ** | ファイルごとに、再生時間、サイズ、プレイヤーを表示する一覧表 |
| **サムネイル**、**共有画像** | どちらもページには属していないため、`thumbnails/` および `images/shared/` フォルダは対象外となります |
| **ページ画像** | 1ページにつき1つのフォルダを使用します。また、画像が**一切**含まれていないページフォルダ（シェイプのみ、またはテキストのみのページの場合に一般的です）には、警告名が付与されます。 |
| **サイドカー** | すべての `.lua` / `.json` / `.yaml` / `.md5` / … ファイルとそのサイズ |

単色のPNGには**赤い境界線**が表示されますが、これはほぼ確実にレンダリングの失敗を意味します。ページ内のパスは相対パス（`assets/…`）であるため、サーバーを介さずファイルシステムから直接開かれます。画像は `loading="lazy"` であり、ツリーのサイズが数十メガバイトに及ぶため、base64による埋め込みは行われていません。埋め込みを行うと、次のビルドの際にデータが古くなってしまうためです。

フラグ:

- `--out <path>` — `<book>/DESIGN-BOOK-ASSET.html`以外の場所に書き込みます。
- `--no-durations` — `ffprobe` パスをスキップすると、ページ上に再生時間が省略されている旨が表示されます。これは `ffprobe` が `PATH` にない場合にも自動的に発生します（その際、コマンドが警告を表示します）。
- `--json` — サマリー行の代わりにレポートを出力します：`book`, `out`, `files`, `bytes`, `counts{image,video,audio,sidecar,other}`, `pages`, `empty_pages`, `ffprobe`。HTML自体は引き続き書き込まれます。`--json` は出力内容を変更するものであり、生成される内容そのものを変更するものではありません。

このページは `lib.asset_html.build()` によって構築されており、印刷機能は持たないため、エディタは後で同じ関数を呼び出すことができます。そのために2つのホストプリミティブが追加されており、単独でも使用可能です。一つは `kwik.image.info(path)`（width, height, format, color count — Lua 5.1 では数メガピクセルの PNG をデコードできないため、Go のデコーダーを使用します）、もう一つは `kwik.fs.stat(path)`（bytes / is-dir / mtime — これにより、レポートは中身を読み込むことなくツリーのサイズを特定できます）です。外部ツールの調査は `lib.shell.which(name)` であり、**`shell.available` ではありません**。後者は `<name> --version` を実行しますが、これは `ffmpeg` と `ffprobe` によって拒否されるため、誤ったネガティブ結果を報告してしまいます。

**終了コード:** `assets/`が含まれていないブック、不明なブック、または書き込み不可能な出力パスを指定した場合は 3、ディレクトリがプロジェクトではない場合は 9 が返されます。

## エディターは共同執筆者ではありません

エディターの `renderAssets` は、**`videos` のみを保持する**テンプレートから `assets/model.lua` 全体を再レンダリングします。これは `video`/`sprite`/`particles`/`audio` クラスが公開された時にのみ実行されます。そのため、エディターに対してファイルをそのままにするよう指示しない限り、CLIによる操作や手動での編集内容は失われ、non-`videos` セクションも保存されません。

**合意された修正案はエディタ側での対応です**：設定（`env.props.assetModelWrite = false`）によってエディタによる`model.lua`の書き込みを完全に停止させることで、`link`/`sync`が安定します。このフラグがリリースされるまでの間、`kwik asset`は書き込みが有効な状態でブックのシミュレーターにアクセス可能な場合に警告を表示し、`check`はエディタの旧形式で書き込まれた`model.lua`を、黙って修復するのではなく`bad-entry`としてフラグ立てします。

`sync`は修理、`check`はレポートを指しており、どちらもそのように記載されています。

## ルール

- 1ページにつき、**クラスごとにレイヤー1つにつき1つのアセット**のみ使用可能です。`link`がこれを強制し、`sync`はどちらを採用するかを判断するのではなく、違反を報告します。
- **アセットが削除されることはありません。** `kwik asset` には `remove` という動詞はありません。`assets/` にあるファイルは、共有されている場合や再生成にコストがかかる場合があるため、`unlink` がその参照を停止したとしても、ファイル自体は保持されます。
- **エディター内の古いシェイプは、黙って書き換えられるのではなく、報告されます** — `name = ""`、種類別のフォルダから削除された `path`、および空の `layers` リストを持つリンク。
- `--dry-run`は、書き込み予定のすべてのファイルと、追加または削除予定のすべてのエントリを表示しますが、実際には何も書き込みません。`link`/`unlink`/`sync`は、選択されたページと`model.lua`に対して**オール・オア・ナッシング**で動作します。つまり、`model.lua`が更新できない場合、クラスファイルは一切書き込まれません。
- **終了コード:** 9 プロジェクトではありません; 3 競合が発生しました（不明なクラス、レイヤーの不足、アセットの不足または曖昧さ、解析不能な `model.lua`、`sync` 内の `broken` エントリ）; 1 使用法のエラー（`--class` が不足、またはオーディオリンクに `<layer>` が指定されています）

## `--asset` ショートカット

一般的なケースでは、個別の作業を行う必要はありません — `--asset` on `layer add` / `layer set`:

```bash
$K layer add rect_0 --class video --asset kwikplanet.mp4  --book MyBook --pages video
$K layer set rect_0 --class video --asset logo_393645.mp4 --book MyBook --pages video
```

- `layer add … --class video --asset <file>`は、アセットプロパティを**含めた**クラスファイルをレンダリングし、1回のパスで`model.lua`のリンクを書き込みます。実行には`--class`が必要であり、これがない場合はエラー（exit 1）となります。
- `layer set … --class video --asset <file>`はリポイント（re-point）です。これは既存のクラスファイルのプロパティを編集し、リンクを移動させます。エディタ上では「このレイヤーの別のビデオを選択」と表示されます。これには、他の`key=value`ペアが伴う場合があります。
- `--asset`は、`assets/images/<page>/`によってピクセルが解釈される`--image`、またはシェイプには使用できません。アセット名が指定されていない`--class`は、警告が表示された上で無視されます。

## 次へ

- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}}) — クラス、テンプレート、およびダミーアセット
- [Layer properties]({{% relref "/kwik_CLI/props" %}}) — クラスのプロパティが格納される場所
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコード
