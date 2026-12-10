---
title: Play Video
weight: 10
summary: "Play Video starts a video layer."
---

Play Video

starts a video layer.

Parameters are:

* **target** — the video (`_target`, `""`), looked up in `UI.videos`.

How it runs: `obj = UI.videos["{{target}}"]` then `AC.Video:play(obj)`;
`videoAction.lua` `M:play(obj)` starts playback. It is also what
[Resume](resume.md) ends up calling, since the class has no `resume`.

{{<img src="img/play-props.png" width="600">}}
