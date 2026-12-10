---
title: Apply Force
weight: 10
summary: "Apply Force pushes a physics body with a one-off impulse, for taps, blasts or jumps."
---

Apply Force

pushes a physics body with a one-off impulse, for taps, blasts or jumps.

Parameters are:

* **target** — the layer whose body receives the force (`_target`, `""`);
* **x force**, **y force** — the impulse on each axis.

How it runs: `obj = UI.sceneGroup["{{target}}"]` then
`AC.Physics:applyForce(obj, {{xForce}}, {{yForce}})`;
`physicsAction.lua` `M:applyForce(obj, xForce, yForce)` calls
`obj:applyForce(xForce, yForce, obj.x, obj.y)`.

`obj` has to be a display object that actually carries a physics body, so the page needs
physics started and the layer's body class attached; otherwise the method does not exist on
the object.

{{<img src="img/apply_force-props.png" width="600">}}
