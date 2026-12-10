---
title: Resume Audio
weight: 30
summary: "Resume Audio continues an audio paused with [Pause Audio](pause.md), from where it stopped."
---

Resume Audio

continues an audio paused with [Pause Audio](pause.md), from where it stopped.

Parameters are:

* **target** — the audio (`_target`, `""`).

How it runs: `obj = UI.audios["{{target}}"]` then `AC.Audio:resume(obj)`;
`audioAction.lua` `M:resume(target)` resumes the channel. (An earlier version of
`pageX/actionX.lua` called `AC.Audio:rewind` here, which restarted the audio instead of
resuming it; the template and the class now agree.)

{{<img src="img/resume-props.png" width="600">}}
