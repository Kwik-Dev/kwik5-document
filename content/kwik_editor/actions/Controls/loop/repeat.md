---
title: Repeat
weight: 40
summary: "Repeat opens a `repeat … until` loop, which runs its body at least once before testing the condition — the difference from [While](while.md)."
---

Repeat

opens a `repeat … until` loop, which runs its body at least once before testing the
condition — the difference from [While](while.md).

Parameters are:

* none. The catalogue declares no keys for `loop._repeat`; the condition belongs to the
  closing [Until](until.md).

How it runs: the renderer (`pageX/actionX.lua`, branch `loop._repeat`) emits a bare `repeat`; the matching `until( … )` comes from the
[Until](until.md) command in the same action list.

{{<img src="img/repeat-props.png" width="600">}}
