---
title: Play Particles
weight: 10
summary: "Play Particles starts a particle emitter on the page."
---

Play Particles

starts a particle emitter on the page.

Parameters are:

* **target** — the layer the emitter belongs to (`_target`, `""`).

How it runs: `obj = UI.sceneGroup["{{target}}"]` then `AC.Particle:playParticle(obj)`;
`particleAction.lua` `M:playParticle(obj)` calls `obj:start()`.

Known issue: `layer_particles.lua` creates the emitter with `display.newEmitter` and inserts
it into the scene group, but never registers it under a name — so the `UI.sceneGroup[target]`
the template passes is the display object, which has no `start`, and the action fails with
`attempt to call method 'start' (a nil value)` (kwik5-plugin#44).

{{<img src="img/play-props.png" width="600">}}
