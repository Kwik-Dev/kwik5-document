---
title: Play Audio
weight: 10
summary: "Play Audio starts an audio in the scene, with the channel, delay, loop count and fade-in folded into one call."
---

Play Audio

starts an audio in the scene, with the channel, delay, loop count and fade-in folded into one
call.

Parameters are:

* **target** — the audio (`_target`, `""`), as registered in the page's `audios` table;
* **channel** — `""`. Channel to play on; channels let two audios replace each other;
* **delay** — `""`. Seconds before playback starts;
* **loops** — `""`. How many times to repeat (`0` = play once);
* **fade in** — `""`. Fade-in length in milliseconds;
* **volume** — `""`. Playback volume;
* **listener** — `""`. Name of the listener to notify when the audio ends.

How it runs: `obj = UI.audios["{{target}}"]` then
`AC.Audio:play(UI, obj, {{channel}}, {{delay}}, {{loops}}, {{fadein}}, {{volume}},
"{{listener}}")`; `audioAction.lua` `M:play(UI, target, _channel, _delay, _loops, _fadein,
_volume, _listener)` forwards them to `audio.play`.

The catalogue types `channel`, `delay`, `loops`, `fadein` and `volume` as empty strings while
the runtime wants numbers — store numbers in the action model or the call receives strings.
`listener` is quoted by the template and is the only genuinely textual argument here.

{{<img src="img/play-props.png" width="600">}}
