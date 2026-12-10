---
title: Record Audio
weight: 110
summary: "Record Audio records from the microphone into a file and can start playing it as soon as it is written."
---

Record Audio

records from the microphone into a file and can start playing it as soon as it is written.

Parameters are:

* **filename** — `""`. File to write;
* **duration** — `0`. Recording length in milliseconds;
* **alpha** — `1`. Transparency of the recording indicator;
* **auto play** — `false`. Start playback when the recording finishes;
* **volume** — `1`. Playback volume;
* **listener** — `""`. Listener notified when the recording ends.

How it runs: `obj = UI.audios["{{target}}"]` then
`AC.Audio:record(UI, {{duration}}, "{{filename}}", {{alpha}}, {{autoPlay}}, {{volume}},
"{{listener}}")`; `audioAction.lua` `M:record(UI, duration, filename, alpha, autoPlay)`.

Two catalogue-versus-template gaps worth knowing: the template still looks up
`UI.audios["{{target}}"]` although the catalogue declares **no** `target` for this command,
and the implementation takes five arguments while the template passes six — `volume` and
`listener` never reach it.

{{<img src="img/record_audio-props.png" width="600">}}
