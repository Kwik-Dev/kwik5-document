---
title: Fade Out Audio
weight: 130
summary: "Fade Out Audio fades an audio to silence over a number of seconds and stops it, the counterpart of [Fade Audio](fade.md)."
---

Fade Out Audio

fades an audio to silence over a number of seconds and stops it, the counterpart of
[Fade Audio](fade.md).

Parameters are:

* **target** — the audio to fade out (`_target` in the catalogue, `""`);
* **duration** — `""`. How long the fade lasts.

How it runs: `obj = UI.audios["{{target}}"]` then `AC.Audio:fadeOut(obj, {{duration}})`;
`audioAction.lua` `M:fadeOut(target, duration)` calls
`audio.fadeOut{channel = target.audioChannel, time = duration}`.

As with [Fade Audio](fade.md), the catalogue types `duration` as a string while the runtime
wants a number.

{{<img src="img/fade_out-props.png" width="600">}}
