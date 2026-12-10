---
title: Mute / Unmute Video
weight: 50
summary: "Mute / Unmute Video flips the sound of the video that is playing."
---

Mute / Unmute Video

flips the sound of the video that is playing.

Parameters are:

* none. The catalogue declares no keys for `video.muteUnmute`, and the renderer substitutes
  nothing — it emits `AC.Video:muteUnmute(UI)`.

How it runs: `videoAction.lua` `M:muteUnmute(UI)` acts on the page, not on a named video,
which is why there is no target to pick in the panel.

{{<img src="img/mute_unmute-props.png" width="600">}}
