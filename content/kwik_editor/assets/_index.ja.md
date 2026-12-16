---
title: "アセットビュー"
chapter: true
weight: 80
summary: "アセットビュー：App/<book>/assets 内のメディアライブラリ、5つのテーブル、およびアセットとレイヤーを紐付ける model.lua を表示します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: d9002f657291db0f
translated_at: "2026-12-16"
---

ブックのメディアはすべて `Solar2D/App/<Book>/assets/` という一箇所に保存されており、エディタの **Asset View** にその内容が表示されます。Finder や File Explorer を使用してファイルを追加してください。エディタはメディアをプロジェクト内にコピーするのではなく、フォルダを直接読み取ります。

フォルダ名は固定されています。コントローラーは、種類ごとに1つのディレクトリをランタイムに渡します（`kwik/controller/index.lua`）：

| kind | directory |
|---|---|
| オーディオ | `App/<Book>/assets/audios/` |
| images | `App/<Book>/assets/images/` |
| sprites | `App/<Book>/assets/sprites/` |
| thumbnails | `App/<Book>/assets/thumbnails/` |
| videos | `App/<Book>/assets/videos/` |
| particles | `App/<Book>/assets/particles/` |
| www | `App/<Book>/assets/www/` |

エディタは `App/<Book>/assets/` をフォルダごとに（`kwik/editor/asset/assetHelper.lua`、`scanAssetFolders`）スキャンします。エディタが認識できないフォルダは、テーブルとはみなされません。サブフォルダの作成は可能です。その場合、リストには `folder/name` として表示されます。

<img src="./img/asset-folders.png" width="400" class="popup-image">

## 5つのテーブル

上部のバーにあるアセットアイコンをクリックしてください

<img src="./img/icons/toolAssets.png" width="48" class="popup-image">

また、パネルにはアセットの種類ごとにタブが用意されています（`kwik/editor/asset/model.lua`）：

<img src="./img/asset-tabs.png" width="400" class="popup-image">

| tab | folder | 行とは何か |
|---|---|---|
| [Audio](audio.md) | `audios/` | 音声ファイル — `.mp3`, `.wav`, … |
| [Particles](particles.md) | `particles/` | パーティクルテクスチャ (`.png`) |
| [Sprites](spritesheet.md) | `sprites/` | 画像シート `.png` **および**、そのフレームを説明する同名の `.lua` |
| [SyncText](sync.md) | `audios/sync/` | `.mp3`とその`.txt`の書き起こし |
| [Video](video.md) | `videos/` | 動画ファイル |

これら2つのうち、レイヤーには描画されません。その違いによって、アセットが機能するために事前に何が存在する必要があるかが決まります。

- **Audio**は、[action](../actions/_index.md)によって再生されます。これは、ボタンへの割り当て、ページの読み込み、タイマー（またはアセット自体の`autoPlay`）、あるいは`audio.play`のようなコマンドを指します。
- **Particles, Sprites, SyncText, および Video** は [layer replacements](../components/replacement/_index.md) です。これは、レイヤーの位置とサイズを維持したまま、その画像をメディアに置き換えるレイヤーのクラスです。

## assets/model.lua

ライブラリには独自のデータファイル `Solar2D/App/<Book>/assets/model.lua` が存在します。これはアセットとそれを使用するコンポーネントを紐付けるもので、2種類のセクション（`kwik5-CLI`、`lua/lib/asset.lua`）で構成されています。

| kind | sections | 意味 |
|---|---|---|
| linkable | `audios`, `syncs`, `videos`, `particles`, `sprites`, `www` | クラスが参照しているアセット。各エントリには `links = {}` が含まれます。 |
| registry | `images`, `fonts`, `thumbnails` | エディタのスキャンによって作成される、プレーンテキスト形式のファイルリストです。 |

```lua
local M = {
  audios = {}, sprites = {},
  videos = {}
}
return M
```

エディタとCLIはこのファイルを共有しているため、ターミナルからも同様の操作が可能です。

```
kwik asset list   [<book>] [<folder>]      # the filesystem scan, as the Asset View sees it
kwik asset show   [<book>] [<folder>]      # model.lua plus the asset each class names
kwik asset check  [<book>]                 # bad-entry / broken / dangling / duplicate / stale / unlinked
kwik asset sync   [<book>] [--prune]       # rescan the folders into the registry sections
kwik asset link   <asset> <layer> --class <c> --book <b> [--pages …]
kwik asset unlink <asset> <layer> --class <c> --book <b> [--pages …]
```

ファイルを直接手動で移動した後に実行するのが `check` です。`dangling` というエントリは `model.lua` が指定しているファイルが存在しないことを意味し、`unlinked` はどのファイルからも参照されていないことを意味します。

## リンクの表示例

アセットをレイヤーにリンクさせることで、ファイルはコンポーネントへと変わります。レイヤー上のクラスが、名前によってアセットを参照する仕組みです。以下の各ページでは、種類ごとの具体的なプロパティについて説明しています。オーディオプロパティファイルの場合は [`audio`](audio.md)、イメージシートの場合は [`sprite`](spritesheet.md) といった具合です。一連の流れについては、Essentialsチャプターの [Component & Asset](../../essentials/component_with_asset.md) で詳しく解説しています。
