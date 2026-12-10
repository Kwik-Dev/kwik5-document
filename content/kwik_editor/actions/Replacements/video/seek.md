---
title: Seek Video
weight: 60
summary: "Seek Video jumps a video to a position instead of playing through to it."
---

Seek Video

jumps a video to a position instead of playing through to it.

Parameters are:

* **target** — the video (`_target`, `""`);
* **seconds** — the position to jump to.

How it runs: `obj = UI.videos["{{target}}"]` then `AC.Video:seek(obj, {{seconds}})`; the
implementation is `videoAction.lua` `M:seek(obj, seconds)`.

{{<img src="img/seek-props.png" width="600">}}
