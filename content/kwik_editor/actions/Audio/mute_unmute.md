---
title: Mute on/Off
weight: 70
summary: "Mute on/Off flips the mute state of the whole app, not of one audio."
---

Mute on/Off

flips the mute state of the whole app, not of one audio.

Parameters are:

* none. The catalogue declares no keys for `audio.muteUnmute`, and the renderer substitutes
  nothing — it emits `AC.Audio:muteUnmute()` with no arguments.

How it runs: `audioAction.lua` `M:muteUnmute()` toggles `audio.setMuted` for the app, which
is why the panel has nothing to fill in.

{{<img src="img/mute_unmute-props.png" width="600">}}
