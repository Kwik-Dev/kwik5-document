---
title: Rewind Audio
weight: 40
summary: "Rewind Audio sends an audio back to its start without stopping it — the audio keeps its own playback state."
---

Rewind Audio

sends an audio back to its start without stopping it — the audio keeps its own playback
state.

Parameters are:

* **target** — the audio (`_target`, `""`).

How it runs: `obj = UI.audios["{{target}}"]` then `AC.Audio:rewind(obj)`;
`audioAction.lua` `M:rewind(target)` rewinds that channel.

{{<img src="img/rewind-props.png" width="600">}}
