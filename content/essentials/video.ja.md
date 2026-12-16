---
title: ビデオとアニメーションの再生
weight: 110
summary: "Kwikが動画やアニメーションを再生する7つの方法（ネイティブビデオ、フルスクリーンメディア、Webビュー、Ogg Theora、スプライトシート、PNGシーケンス、WebP）と、それらすべてを実演する kwik5-sample-books / biscuit-comes-home のサンプルページをご紹介します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a49094d0bf87e161
translated_at: "2026-12-16"
---

## ビデオ

動画またはアニメーションファイルを再生する方法には7つのパターンがあります。web viewとMedia Playを除くすべては、エディター上のレイヤーにアタッチして使用する**Kwik layer class**です。Media Playとweb viewは、外部コードまたは`web`クラスによって制御されます。

| メソッド | Kwikクラス | リモートURL | ローカルファイル | フォーマット | 備考 |
|---|---|---|---|---|---|
| ネイティブ再生 | `video` | Please provide the text you would like me to translate. | Please provide the text you would like me to translate. | MP4, MOV | `native.newVideo`; iOSではMOV形式で透過背景を保持できます |
| メディア再生 | — (外部コード) | Please provide the text you would like me to translate. | Please provide the text you would like me to translate. | MP4, MOV | `media.playVideo`, フルスクリーン、システムコントロール |
| Webビュー | `web` | Please provide the text you would like me to translate. | Please provide the text you would like me to translate. | ブラウザでサポートされているあらゆるフォーマット | `native.newWebView`により、YouTubeなどのストリーミングサービスも利用可能です |
| プラグインムービー | `ogv` (サンプル内のカスタムクラス) | 申し訳ありませんが、翻訳対象となるテキストが入力されていないようです。翻訳が必要な英文をご提示ください。 | Please provide the text you would like me to translate. | OGV / OGG (Theora) | `plugin.movie`; カスタムフィルターを適用できます |
| スプライトシート | `sprite` | 申し訳ありませんが、翻訳対象となるテキストが入力されていないようです。翻訳が必要な英文をご提示ください。 | Please provide the text you would like me to translate. | PNG (+ `.lua` / `.json` フレーム) | TexturePacker、Adobe Animate、または均一なタイル |
| 連番PNG | `video_png` | 申し訳ありませんが、翻訳対象となるテキストが入力されていないようです。翻訳が必要な英文をご提示ください。 | Please provide the text you would like me to translate. | 連番のPNG | 1フレームにつき1ファイル（コーデックなし） |
| プラグインによる画像の拡張 | — (plugin_gfxe) | 申し訳ありませんが、翻訳対象となるテキストが入力されていないようです。翻訳が必要な英文をご提示ください。 | Please provide the text you would like me to translate. | WebP (QOI, SVG も含む) | アニメーションはWebP形式のみ対応しています |

## サンプル内における各メソッドの配置場所

| メソッド | サンプルプロジェクト / ブック / ページ |
|---|---|
| ネイティブ再生 | `kwik5-sample-books` → `replacement/video` (2プレイヤー) および `biscuit-comes-home` → `biscuit_design/video` (再生/一時停止/再開/ミュート) |
| メディア再生 | サンプルページなし — 外部コードのみ (スニペットは以下) |
| Webビュー | `kwik5-sample-books` → `replacement/web` |
| プラグイン動画 (OGV) | `biscuit-comes-home` → `biscuit-video` (ページをめくるごとに1シーン) |
| スプライトシート、uniform | `biscuit-comes-home` → `biscuit_design/sprite` |
| スプライトシート、TexturePacker | `biscuit-comes-home` → `biscuit_design/sprite_texturepacker` |
| スプライトシート、Adobe Animate | `biscuit-comes-home` → `biscuit_design/sprite_animate` |
| 連番PNG | `biscuit-comes-home` → `biscuit_design/video_png` |
| WebP / QOI / SVG | どちらのプロジェクトにもサンプルページはありません。`Kwik-Dev/Solar2D-Graphics-Extensions` を参照してください。 |
| ビデオ終了時のアクション | サンプルページなし：以下の `video` クラスにおける `actions.onComplete` |

## サンプルを実行する

**`kwik5-sample-books`** は `kwik` プロジェクトではなくコンテンツです。まず `env.book` / `env.page` で対象のブックとページを指定してから、Simulator で `Solar2D/main.lua` を開いてください。

```bash
"/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator" \
  -no-console YES "$PWD/Solar2D/main.lua"
```

**`biscuit-comes-home`** は完全な `kwik` プロジェクトです。`Solar2D/main.lua` 内の `env.book` / `env.page` を編集した後、`kwik run .` を行ってください。使用されているブックはこちら：

- `biscuit_design` — デザインサンプルごとに1ページ： `video`, `video_png`, `sprite`, `sprite_texturepacker`, `sprite_animate`, `sync`, `audio`, …
- `biscuit-video` — Ogg Theoraのブック。ページをめくるごとに1シーンが表示されます。

## ネイティブ再生 — `video`

`video` レイヤー クラスによって制御される、ページ内の `native.newVideo` です。これはムービーをページレイアウト内に保持するための唯一のメソッドであり、これにより UI をムービーの上や横に配置することが可能になります。

**`biscuit_design/video`** — `class = { "video" }`と`url = "videos/design_slate.mp4"`、`isLocal = true`を含む`screen`レイヤーに加え、ページの`go_vplay` / `go_vpause` / `go_vresume` / `go_vmute`のactionCommandsに紐付けられた4つのボタンレイヤーで構成されています。最初の3つは`AC.Video:play` / `:pause` / `:play`を呼び出します。`go_vmute`のレンダリング済みモジュールは、このプロジェクトでは空の状態です（ミュートボタン用に、最新のプラグインから再レンダリングしてください）。クリップにはタイムコードが焼き込まれているため、一時停止、再生、ループの状態がフレーム上で確認できます。

{{<img src="./img/video-native.png" width="600" class="popup-image">}}

**`replacement/video`** (kwik5-sample-books) は、最小限の構成です。2つのレイヤー（`rect_0`、`ellipse_0`）の両方に `class = { "video" }`、`isLocal = true`、`url = "videos/kwikplanet.mp4"`、`loop`、`rewind` が設定されています。ボタンはなく、クラス単体で再生されます。

クラスが読み取るレイヤーオプションは、`url`、`isLocal`、`autoPlay`、`loop`、`rewind`、`target`です。リモートファイルでは`isLocal = false`とURLを使用し、ローカルファイルは`App/<book>/assets/`からの相対パスを使用するため、`"videos/kwikplanet.mp4"`は`App/<book>/assets/videos/kwikplanet.mp4`を意味します。

> エディターモードでは、`env.props.turnOffNativeVideo = true`（プロジェクトテンプレートのデフォルト）に設定されている場合、クラスは**通知を表示して何も描画しません**。ネイティブビデオはプラットフォームビューとして動作し、エディターのUIよりも前面に表示されるためです。このページでは、`biscuit-comes-home`を`false`に設定しています。ページのデザイン作業中にビデオを確認したい場合は、`false`に設定してください。

## メディア再生 — 全画面表示

どちらのプロジェクトにも、このメソッドの**サンプルページ**はありません。これはレイヤークラスではないため、**External Code**を使用するボタンを使用してください。

```lua
local onComplete = function( event )
   print( "video session ended" )
end

local showControls = true

-- remote
media.playVideo(
    "https://example.com/kwikplanet.mp4",
    media.RemoteSource, showControls, onComplete )

-- or a file bundled in App/<book>/assets/videos/
media.playVideo( "videos/kwikplanet.mp4", showControls, onComplete )
```

再生中はプレイヤーがフルスクリーンになり、システムコントロールのみが表示されます。ページ上の他の要素は一切表示されません。

## Web view — `web`

レイヤー内の `native.newWebView` を使用します。これは、他の方法では再生できない HTML ページやストリーミングサービス（YouTube、Vimeo）での使用に適しています。

**`replacement/web`** (kwik5-sample-books) — `rect_0`（`class = { "web" }`および`url = "index.html"`を使用）: このページにはコマンドが含まれていません。HTMLがアプリ内にコピーされ、レイヤーの長方形内に表示されます。

{{<img src="./img/video-web.png" width="600" class="popup-image">}}

ストリーミングURLを使用する場合、`url` でプレイヤーを埋め込んだHTMLページ（従来の `youtube.html` で使用されていたパターン）を指定するか、ボタンの **Web ▸ Go to URL** インタラクションを使用してブラウザを直接開いてください。

## プラグインムービー — OGG / Theora

Kwikは**https://github.com/Kwik-Dev/plugin_movie**（アップストリーム：`ANSH3LL/plugin_movie`）**をフォークして使用しています。フォークの理由、インストール方法、およびサイズ確認については、[Plugins and build.settings]({{% relref "/introduction/plugins" %}}#pluginmovie-the-ogg-theora-video-plugin) をご覧ください。

**`biscuit-comes-home` → `biscuit-video`** のサンプル：1ページにつき1シーンで構成され、各ページには背景レイヤーと、プロジェクト独自の `custom/components/ogv.lua`（`plugin.movie` をラップした軽量なラッパー）である `<page>_video` レイヤーが含まれています。ムービーはページ内に描画され、その下には独自の再生コントロール（巻き戻し、一時停止、停止、ループ）が配置されます。

{{<img src="./img/video-ogv.png" width="600" class="popup-image">}}

プロジェクトのメモ：

- `plugin.movie`はネイティブプラグインです。`build.settings`で宣言する必要があります。プロジェクト内で宣言されていない場合、シミュレーターが`plugin.movie is not configured in build.settings`に対して警告を表示します。
- 絶対パスではなく、**リソース相対**のファイル名（`assets/videos/<page>.ogv`）を指定する必要があります。
- OGV形式のみ対応しています。事前にffmpegで変換してください：

```bash
ffmpeg -i video.mp4 -c:v libtheora -q:v 7 -c:a libvorbis -q:a 5 -pix_fmt yuv420p video.ogv
```

## スプライトシート — `sprite`

1枚のPNGとフレームの説明：均一なタイル、TexturePacker `.lua`、またはAdobe Animate `.json`。`biscuit_design`には、これら3つが同じアートワーク、同じボタン（`views`、`pairs`、`pause`、`play`）で並んでいます。

**`assets/sprites/ellie_views.lua`** および共有の`ellie_views.png`から読み込まれた`biscuit_design/sprite_texturepacker`フレーム：

{{<img src="./img/video-sprite-texturepacker.png" width="600" class="popup-image">}}

**`biscuit_design/sprite_animate`** — Animate ローダー（`ellie_views.json`、`spriteSourceSize` オフセット）を使用した同じ PNG:

{{<img src="./img/video-sprite-animate.png" width="600" class="popup-image">}}

**`biscuit_design/sprite`** はユニフォームタイル版です。`kwik5-sample-books` には `replacement/sprite` と `asset/sprite` も含まれています。

クラス自体の説明にもある通り、このパスではフレームは画像として描画されます。`display.newSprite` はレンダリングしたフレームを表面化させないため、サンプルではフレームごとに1つの画像オブジェクトを使用しています。

## 連番PNG — `video_png`

番号付きのPNGが格納されたフォルダ。コーデックやオーディオは含まれません。**`biscuit_design/video_png`** — `screen` レイヤーに `class = { "video_png" }`、`url = "videos/design_seq"`、およびフレーム `img0001.png … img0024.png`（クラスの `prefix = "img"`）が含まれています。ページがこれを自動再生します（クラスにはコマンド入力面がないため、接続する要素はありません）。

{{<img src="./img/video-video-png.png" width="600" class="popup-image">}}

## WebP、QOI、および SVG — plugin_gfxe

これら2つのプロジェクトにはサンプルページが存在しません。このプラグインはQOI、SVG、およびアニメーションWebPをレンダリングします。詳細は [Solar2D Graphics Extensions](https://github.com/Kwik-Dev/Solar2D-Graphics-Extensions) (upstream: `ANSH3LL/Graphics-Extensions-for-Solar2D`) をご覧ください。

| フォーマット | 概要 | アニメーション |
|---|---|---|
| SVG | XML形式のベクター画像 | 申し訳ありませんが、翻訳対象となるテキストが入力されていないようです。翻訳が必要な英文をご提示ください。 |
| SVGZ | gzipped SVG | 申し訳ありませんが、翻訳対象となるテキストが入力されていないようです。翻訳が必要な英文をご提示ください。 |
| WebP | アルファチャンネルを持つGIFのような、非可逆/可逆画像 | Please provide the text you would like me to translate. |
| QOI | 「Quite OK Image」：高速なロスレス形式 | 申し訳ありませんが、翻訳対象となるテキストが入力されていないようです。翻訳が必要な英文をご提示ください。 |

## ビデオの再生終了時にアクションを実行する

これに対応するサンプルページは用意されていませんが、`video` クラスでサポートされています。具体的には、ムービーの `ended` フェーズが実行され、**かつ** レイヤーに `loop` または `rewind` が設定されているときに、このクラスは `actions.onComplete` で指定されたシーンイベントをディスパッチします。そのエントリをレイヤーのクラスファイルに追加し、指定された actionCommand（レイヤーの表示/非表示、アニメーションの再生、ナビゲーションストリップの切り替えなど）を作成してください。

```lua
local M = {
  properties = { target = "videoFrame", isLocal = true, url = "videos/kwikplanet.mp4",
                 loop = false, rewind = true },
  actions = { onComplete = "videoFinished" },
  layerProps = layerProps,
}
```

このプロジェクトで確認された2つの注意点：

- 生成されたクラスのテンプレートではフィールド名が `onCompelete` となっていますが、ランタイムでは `onComplete` として読み込まれます。テンプレートが修正されるまでは、手動で設定するか、クラスファイルを修正して対応してください。
- リスナーは `loop` または `rewind` が truthy の場合にのみインストールされます。そのため、「一度再生してからアクションを実行する」ビデオには `rewind = true` が必要です（ランタイムが自動的に巻き戻しを行います）。

---

## リファレンス — 標準の Solar2D

ページ外のコードで使用できる、クラスの基盤となるAPI：

```lua
-- Native video in a rectangle
video = native.newVideo( videoFrame.x, videoFrame.y, videoFrame.width, videoFrame.height )
video:load( "https://coronalabs.com/video/bbb/BigBuckBunny_640x360.m4v", media.RemoteSource )
video:addEventListener( "video", videoListener )

-- Full-screen player
media.playVideo( "https://coronalabs.com/video/bbb/BigBuckBunny_640x360.m4v",
                 media.RemoteSource, true )

-- Spritesheet: TexturePacker frames
local umaSheet = graphics.newImageSheet( "uma.png", options )
local sprite   = display.newSprite( sceneContainer, umaSheet,
                                    { name = "uma", start = 1, count = 8, time = 1000 } )

-- Spritesheet: uniform tiles
local characterSheet = graphics.newImageSheet( "sprites.png", {
  width = 50, height = 50, numFrames = 64,
  sheetContentWidth = 800, sheetContentHeight = 200,
} )
```

### プラグイン・ムービー API

```lua
-- returns a texture object
movie.newMovieTexture{
    filename = string, -- the video's filename [required]
    baseDir  = userdata, -- e.g. system.ResourceDirectory [optional]
    channel  = number,   -- audio channel [optional]
}

-- returns an imagerect
movie.newMovieRect{
    x = number, y = number,          -- [required]
    width = number, height = number, -- [required]
    filename = string,               -- [required]
    baseDir  = userdata,
    channel  = number,
    listener = function,             -- receives this object's events
}

-- returns a group with two imagerect objects; the channels must differ
movie.newMovieLoop{
    x = number, y = number,
    width = number, height = number,
    channel1 = number, channel2 = number,
    filename = string,
    baseDir  = userdata,
    listener = function,
}
```
