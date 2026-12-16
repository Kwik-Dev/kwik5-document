---
title: "Video"
weight: 50
summary: "Video assets: the videos folder, its sub-folders, and which commands play a video layer."
---

Video files go under `App/<Book>/assets/videos/`. Sub-folders are allowed and become part of the
asset name — a set of clips for one scene can keep to itself:

<img src="{{< ref-img "./img/video-list.png" >}}" width="400" class="popup-image">

The row `videos/myvideo/kwikplanet.mp4` is `assets/videos/myvideo/kwikplanet.mp4` on disk:

<img src="{{< ref-img "./img/video-subfolder.png" >}}" width="400" class="popup-image">

Applying the video class to a layer and linking a clip is what makes a video layer. The class's
properties (`resources/template/components/pageX/replacement/defaults/video.lua`):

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

`url` is the clip: the Asset View writes the path it lists, e.g. `videos/myvideo/kwikplanet.mp4`.
With `isLocal = true` that path is resolved under `App/<Book>/assets/` (`layer_video.lua` prefixes
`UI.props.assetDir`); with `isLocal = false` the same field is a remote address and the clip is
loaded from the network instead. `keepImage` leaves the layer's image in place under the clip.

Unlike an audio bed, a video is a layer: the clip is drawn where the layer sits, which is why the
class goes on a layer that already has the position and size you want.
