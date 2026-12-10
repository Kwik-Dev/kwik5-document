---
title: Pause Audio
weight: 20
summary: "Pause Audio pauses an audio that is playing, keeping its position for [Resume Audio](resume.md)."
---

Pause Audio

pauses an audio that is playing, keeping its position for [Resume Audio](resume.md).

Parameters are:

* **target** — the audio (`_target`, `""`).

How it runs: `obj = UI.audios["{{target}}"]` then `AC.Audio:pause(obj)`;
`audioAction.lua` `M:pause(target)` pauses that channel.

If the page's `audios` table has no entry for the name, `obj` is nil and the call fails —
the audio has to be declared on the page, not just in the model.

{{<img src="img/pause-props.png" width="600">}}
