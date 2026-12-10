---
title: Rewind Video
weight: 30
summary: "Rewind Video sends a video back to its first frame."
---

Rewind Video

sends a video back to its first frame.

Parameters are:

* **target** — the video (`_target`, `""`).

How it runs: `obj = UI.videos["{{target}}"]` then `AC.Video:rewind(obj)`;
`videoAction.lua` `M:rewind(obj)` rewinds playback without starting it again.

{{<img src="img/rewind-props.png" width="600">}}
