---
title: Fade Audio
weight: 120
summary: "Fade Audio ramps an audio's volume to a target value over a number of seconds instead of cutting it, which is what you want for background music under a page transition."
---

Fade Audio

ramps an audio's volume to a target value over a number of seconds instead of cutting it,
which is what you want for background music under a page transition.

Parameters are:

* **target** — the audio to fade, as declared by `_target` in the catalogue (`""`);
* **duration** — `""`. How long the ramp lasts;
* **volume** — `""`. The volume to ramp to.

How it runs: `obj = UI.audios["{{target}}"]` then `AC.Audio:fade(obj, {{duration}},
{{volume}})` (`pageX/actionX.lua`); `audioAction.lua` `M:fade(target, duration, volume)`
passes them to `audio.fade{channel = target.audioChannel, time = duration, volume = volume}`.

Template and catalogue disagree on **types**: the catalogue declares `duration` and
`volume` as empty strings, but the implementation hands them to `audio.fade` as `time` and
`volume` numbers. Store numbers in the action model
(`models/<page>/commands/fade.json`) or the call gets strings.

{{<img src="img/fade-props.png" width="600">}}
