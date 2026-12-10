---
title: Else
weight: 20
summary: "Else runs its commands when the preceding [If](if.md) was false and no [Else If](elseif.md) matched."
---

Else

runs its commands when the preceding [If](if.md) was false and no [Else If](elseif.md) matched.

Parameters are:

* none. The catalogue declares no keys for `condition._else`; the renderer emits a bare
  `else`.

How it runs: `pageX/actionX.lua` writes the single keyword. It is a fragment: it belongs
between an [If](if.md) and its [End If](end_if.md), and is not valid Lua on its own.

{{<img src="img/else-props.png" width="600">}}
