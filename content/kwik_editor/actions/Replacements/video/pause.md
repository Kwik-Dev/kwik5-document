---
title: Pause Video
weight: 20
summary: "Pause Video pauses a playing video and keeps its position."
---

Pause Video

pauses a playing video and keeps its position.

Parameters are:

* **target** — the video (`_target`, `""`).

How it runs: `obj = UI.videos["{{target}}"]` then `AC.Video:pause(obj)`;
`videoAction.lua` `M:pause(obj)` pauses playback.

{{<img src="img/pause-props.png" width="600">}}
