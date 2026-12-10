---
title: Until
weight: 50
summary: "Until closes a [Repeat](repeat.md) loop and decides when it stops."
---

Until

closes a [Repeat](repeat.md) loop and decides when it stops.

Parameters are:

* **condition** — the Lua condition, substituted as `until( {{condition}} )`.

How it runs: `pageX/actionX.lua` emits `until( {{condition}} )`. On its own the line is not
valid Lua, so a page's action list must pair it with [Repeat](repeat.md).

{{<img src="img/until-props.png" width="600">}}
