---
title: "Particles"
weight: 30
summary: "Particles assets: the texture in assets/particles plus the emitter parameter file the class loads, and the two commands that drive it."
---

A particle class needs two files:

| what | where |
|---|---|
| the emission parameters | any path under `App/<Book>/assets/`, named by the class's `filename` |
| the texture it sprays | `App/<Book>/assets/particles/` |

The Asset View lists the **texture** under Particles:

<img src="{{< ref-img "./img/particles-list.png" >}}" width="400" class="popup-image">

## The class

`resources/template/components/pageX/replacement/defaults/particles.lua`:

```lua
local M = {
  name  = "particles0",
  class = "particles",
  properties = {
    target   = NIL,     -- the layer the emitter is placed on
    filename = NIL,     -- the parameter file, .json or .lua
    autoPlay = true,
  }
}
```

`filename` is not the texture: it is the **emitter parameter file**. `layer_particles.lua` reads it
from `App/<Book>/assets/` and accepts either form:

- a `.json` file — decoded with `json.decode`
- a `.lua` module — `require`d, so a parameter set can be edited as code

Whatever it loads is handed to `display.newEmitter`, and `textureFileName` inside it is resolved
against `assets/particles/` (`kwik/controller/index.lua` sets `particleDir`), so the parameter file
names the texture relative to that folder.

The rest of the keys in the parameter file are **Solar2D emitter parameters**, not Kwik properties —
see [Solar2D's particle docs](https://docs.coronalabs.com/api/library/display/newEmitter.html) for
that list. The panel shows them for editing:

<img src="{{< ref-img "./img/particles-props.png" >}}" width="1080" class="popup-image">

## Playing it

- [particles.play](../actions/Replacements/particles/play.md)
- [particles.stop](../actions/Replacements/particles/stop.md)

Both look the emitter up as `UI.sceneGroup[target]`, while `layer_particles.lua` creates it without
registering it there — the lookup misses
([kwik5-plugin#44](https://github.com/Kwik-Dev/kwik5-plugin/issues/44)). The asset loads and the
emitter runs; an action cannot reach it by name.

> [!WARNING] Still to write
> The panel's parameter list — which keys it exposes and their defaults — is not documented here
> yet. The properties above are the class's own; everything below `filename` belongs to Solar2D.
