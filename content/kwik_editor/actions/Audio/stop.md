---
title: Stop Audio
weight: 50
summary: "Stop Audio stops an audio and rewinds it, so the next play starts from the beginning — unlike [Pause Audio](pause.md)."
---

Stop Audio

stops an audio and rewinds it, so the next play starts from the beginning — unlike
[Pause Audio](pause.md).

Parameters are:

* **target** — the audio (`_target`, `""`).

How it runs: `obj = UI.audios["{{target}}"]` then `AC.Audio:stop(obj)`;
`audioAction.lua` `M:stop(target)` stops and releases that channel.

{{<img src="img/stop-props.png" width="600">}}
