---
title: Body Type
weight: 20
summary: "Body Type changes a body between static, dynamic and kinematic while the page runs."
---

Body Type

changes a body between static, dynamic and kinematic while the page runs.

Parameters are:

* **target** — the layer whose body changes (`_target`, `""`);
* **type** — the body type: `"static"`, `"dynamic"` or `"kinematic"`.

How it runs: `obj = UI.sceneGroup["{{target}}"]` then
`AC.Physics:setBodyType(obj, {{type}})`, and `physicsAction.lua` `M:setBodyType(obj, type)`
assigns `obj.bodyType`.

The catalogue declares `type` as an empty string, and the renderer substitutes it **unquoted**
(`setBodyType(obj, {{type}})`) — so the stored value has to be a Lua expression such as
`"static"` with its quotes, not a bare word.

{{<img src="img/body_type-props.png" width="600">}}
