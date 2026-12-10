---
title: Resume Filter
weight: 30
summary: "Resume Filter continues a paused filter animation."
---

Resume Filter

continues a paused filter animation.

Parameters are:

* **target** — the filter layer (`_target`, `""`).

How it runs: `obj = UI.sceneGroup["{{target}}"]` then `AC.Filter:resume(obj)`;
`filterAction.lua` `M:resume(obj)` resumes the transition. (Earlier builds rendered
`AC.Audio:resume` from this branch; the template now calls the filter class.)

{{<img src="img/resume-props.png" width="600">}}
