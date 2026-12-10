---
title: Resume Video
weight: 40
summary: "Resume Video continues a paused video from where it stopped."
---

Resume Video

continues a paused video from where it stopped.

Parameters are:

* **target** — the video, as declared by `_target` (`""`).

How it runs — and this is worth knowing, because the command's name and the call disagree:
the renderer emits `obj = UI.videos["{{target}}"]` and then `AC.Video:play(obj)`, with the
comment *“the class has no resume; play() resumes”* in `pageX/actionX.lua`. The catalogue
lists the command as `video.resume`, the implementation has no `M:resume`, and `play` is what
actually continues playback.

{{<img src="img/resume-props.png" width="600">}}
