---
title: "オーディオ"
weight: 10
summary: "オーディオアセット：audiosフォルダ、エディタがサウンドごとに生成するpropsファイル、およびページが使用するサウンドを指定する方法について。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5c9e009d78fc9fa0
translated_at: "2026-12-16"
---

音声ファイルは `App/<Book>/assets/audios/` に格納されます。サブフォルダは通常のフォルダと同様です。通常、プロジェクト内では短い効果音と長い環境音（ベッド）を分けて管理します。Asset View では、フォルダ名の一部として表示されます。

<img src="{{< ref-img "./img/audio-list.png" >}}" width="400" class="popup-image">

`short/Crickets.wav` はディスク上に `audios/short/Crickets.wav` として存在します。

## ページの音を指定する

ページには、使用されているサウンドがシーンファイル内で `App/<Book>/<page>.lua` として名前付けられており、同じフォルダ名ごとにグループ化されています。

```lua
components = {
  layers = { },
  audios = {
    long  = { "GentleRain", "Tranquility" },
    short = { },
  },
  groups = {}, timers = {}, variables = {}, page = { }
},
```

## propsファイル

各サウンドには、そのフォルダのパスに基づいてエディタが作成する小さなコンポーネントファイルが保存されます。

```
App/<Book>/components/<page>/audios/<folder>/<Name>.lua
```

```lua
local name = ...

local props = {
  name     = "GentleRain",
  type     = "stream",
  autoPlay = false,
  channel  = 1,
  folder   = nil,
  filename = "GentleRain.mp3",
}

local M = {
  -- name        = {{aname}},
  -- type        = {{atype}},
  -- language    = nil  -- or {"en", "jp"},
  -- filename    = "{{fileName}}",
  -- folder      = nil
  -- allowRepeat = false,
  -- autoPlay    = {{aplay}},
  -- deplay      = {{adelay}},
  -- volume      = {{avol}},
  -- channel     = {{achannel}}
  -- loops       = {{aloop}},
  -- fadein      = {{tofade}},
  -- retain      = {{akeep}}
}
-- you can play it with UI.audios[self.name]:play()

return require("components.kwik.page_audio").set(props)
```

コメントアウトされたブロックはプロパティのリファレンスセットです。上部にあるライブのプロパティは、パネルで設定した際にエディタによって書き込まれるものです。`folder`はファイルがサブフォルダ内にある場合に設定され、`type`は通常のサウンドの場合の`"stream"`、またはナレーション付きの場合の`"sync"`となります（[SyncText](sync.md)を参照してください）。

実行時に、モジュールは音声を `UI.audios` に登録します。これは [audio action commands](../actions/Audio/_index.md) の `target` パラメータで指定する対象となります。

## リンク設定

`kwik asset link <asset> <layer> --class audio --book <book>`は、ターミナルから同じpropsファイルと`model.lua`エントリを書き込みます。`kwik asset check --book <book>`は、ページで宣言されているものの、ディスク上に存在しないサウンドを報告します。
