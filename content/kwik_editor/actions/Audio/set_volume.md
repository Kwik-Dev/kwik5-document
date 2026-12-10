---
title: Set Volume
weight: 60
summary: "Set Volume changes one audio's volume without touching the rest of the mix — the per-channel counterpart of [Set Master Volume](set_master_volume.md)."
---

Set Volume

changes one audio's volume without touching the rest of the mix — the per-channel counterpart
of [Set Master Volume](set_master_volume.md).

Parameters are:

* **target** — the audio (`_target`, `""`);
* **volume** — `""`. The new volume.

How it runs: `obj = UI.audios["{{target}}"]` then `AC.Audio:setVolume(obj, {{volume}})`;
`audioAction.lua` `M:setVolume(target, volume)` sets that channel's volume.

The catalogue types `volume` as a string; the runtime wants a number.

{{<img src="img/set_volume-props.png" width="600">}}
