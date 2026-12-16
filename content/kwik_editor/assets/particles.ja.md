---
title: "パーティクル"
weight: 30
summary: "パーティクルアセット：assets/particles 内のテクスチャ、クラスが読み込むエミッターのパラメータファイル、およびそれを制御する2つのコマンドで構成されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 3e8bbdabd655ca9e
translated_at: "2026-12-16"
---

パーティクルクラスには2つのファイルが必要です：

| 何でしょうか？ | どこで |
|---|---|
| エミッションパラメータ | `filename`によって命名された`App/<Book>/assets/`の下にあるすべてのパス |
| スプレーされるテクスチャ | `App/<Book>/assets/particles/` |

Asset ViewのParticles内には、**texture**がリストされています：

<img src="{{< ref-img "./img/particles-list.png" >}}" width="400" class="popup-image">

## クラス

`resources/template/components/pageX/replacement/defaults/particles.lua`:

```lua
local M = {
  name  = "particles0",
  class = "particles",
  properties = {
    target   = NIL,     -- the layer the emitter is placed on
    filename = NIL,     -- the parameter file, .json or .lua
    autoPlay = true,
  }
}
```

`filename`はテクスチャではなく、**エミッターのパラメータファイル**です。`layer_particles.lua`は`App/<Book>/assets/`からこのファイルを読み込み、以下のいずれの形式にも対応しています。

- `json.decode`でデコードされた`.json`ファイル
- a `.lua` module — `require`d、パラメータセットをコードとして編集できます

ロードされた内容はすべて `display.newEmitter` に渡されます。その中の `textureFileName` は `assets/particles/` に対して解決され（`kwik/controller/index.lua` が `particleDir` を設定します）、パラメータファイルは、そのフォルダを基準とした相対パスでテクスチャを指定します。

パラメーターファイル内の残りのキーは、Kwikのプロパティではなく**Solar2Dのエミッターパラメーター**です。詳細なリストについては、[Solar2Dのパーティクルに関するドキュメント](https://docs.coronalabs.com/api/library/display/newEmitter.html)をご参照ください。パネル上に編集用の項目が表示されます：

<img src="{{< ref-img "./img/particles-props.png" >}}" width="1080" class="popup-image">

## プレイ中

- [particles.play](../actions/Replacements/particles/play.md)
- [particles.stop](../actions/Replacements/particles/stop.md)

どちらの場合もエミッターを `UI.sceneGroup[target]` として検索しますが、`layer_particles.lua` はそこに登録せずに作成するため、検索に失敗します ([kwik5-plugin#44](https://github.com/Kwik-Dev/kwik5-plugin/issues/44))。アセットはロードされ、エミッターも動作しますが、アクションから名前でアクセスすることはできません。

> [!WARNING] パネルのパラメータリスト（公開されているキーとそのデフォルト値）については、まだここに記載されていません。上記のプロパティはクラス独自のものです。`filename` 以降のすべては Solar2D に属します。
