---
title: "ビデオ"
weight: 50
summary: "ビデオアセット：videosフォルダ、そのサブフォルダ、およびビデオレイヤーを再生するコマンドについて"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 47774461317708a5
translated_at: "2026-12-16"
---

動画ファイルは `App/<Book>/assets/videos/` に格納されます。サブフォルダの使用も可能です。サブフォルダはアセット名の一部として扱われるため、1つのシーンに必要なクリップをまとめて管理することができます。

<img src="{{< ref-img "./img/video-list.png" >}}" width="400" class="popup-image">

行 `videos/myvideo/kwikplanet.mp4` はディスク上では `assets/videos/myvideo/kwikplanet.mp4` です。

<img src="{{< ref-img "./img/video-subfolder.png" >}}" width="400" class="popup-image">

レイヤーにビデオクラスを適用し、クリップをリンクさせることでビデオレイヤーが作成されます。このクラスのプロパティ (`resources/template/components/pageX/replacement/defaults/video.lua`):

```lua
local M = {
  name  = "video0",
  class = "video",
  properties = {
    target    = NIL,
    autoPlay  = true,
    isLocal   = true,
    keepImage = true,
    loop      = true,
    rewind    = true,
    url       = "",   -- when isLocal is false
  },
  actions = { actionName = "" },
}
```

`url`はクリップです。Asset Viewには、例えば`videos/myvideo/kwikplanet.mp4`のようなパスが記載されます。`isLocal = true`を使用する場合、そのパスは`App/<Book>/assets/`（`layer_video.lua`が`UI.props.assetDir`に付与されます）に基づいて解決されます。一方、`isLocal = false`を使用すると、同じフィールドがリモートアドレスとなり、クリップはネットワークからロードされます。`keepImage`を使用すると、クリップ内のレイヤーの画像はそのまま保持されます。

オーディオベッドとは異なり、ビデオはレイヤーとして扱われます。クリップはそのレイヤーが配置されている場所に描画されるため、あらかじめ希望のサイズと位置を設定したレイヤーに対してクラスを適用してください。
