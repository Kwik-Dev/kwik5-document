---
title: Set Master Volume
weight: 140
summary: "Set Master Volume sets the master volume of the whole app, not of one audio — the value every channel is mixed against."
---

Set Master Volume

sets the master volume of the whole app, not of one audio — the value every channel is
mixed against.

Parameters are:

* **volume** — `""`. The new master volume.

How it runs: `audioAction.lua` `M:setMasterVolume(volume)` calls `audio.setVolume(volume)`.

One thing the panel does not show: the renderer still opens with
`obj = UI.audios["{{target}}"]` (`pageX/actionX.lua`) and the catalogue declares **no**
`target` for this command, so that lookup is always empty and the object is never used.
The audio is set from the volume alone; the line is leftover from the sibling commands.

{{<img src="img/set_master_volume-props.png" width="600">}}
