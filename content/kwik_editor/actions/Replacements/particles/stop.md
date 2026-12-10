---
title: Sop Particles
weight: 20
summary: "Stop Particles stops a running particle emitter."
---

Stop Particles

stops a running particle emitter.

Parameters are:

* **target** — the layer the emitter belongs to (`_target`, `""`).

How it runs: `obj = UI.sceneGroup["{{target}}"]` then `AC.Particle:stopParticle(obj)`;
`particleAction.lua` `M:stopParticle(obj)` calls `obj:stop()`. The same registration gap as
[Play Particles](play.md) applies: the emitter is not in the scene group under a name.

{{<img src="img/stop-props.png" width="600">}}
