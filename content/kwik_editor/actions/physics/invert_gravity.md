---
title: Invert Gravity
weight: 30
summary: "Invert Gravity flips or sets the world gravity for the whole scene."
---

Invert Gravity

flips or sets the world gravity for the whole scene.

Parameters are:

* **x gravity**, **y gravity** (catalogue keys `xg`, `yg`, both `0`).

How it runs: `AC.Physics:gravity({{xg}}, {{yg}})`, and `physicsAction.lua`
`M:gravity(gx, gy)` calls `physics.setGravity(gx, gy)`. Note the template and the method both
take the two numbers directly — the declared `_target` is never used, so there is no layer to
pick for this action.

{{<img src="img/invert_gravity-props.png" width="600">}}
