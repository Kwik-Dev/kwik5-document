---
title: End If
weight: 30
summary: "End If closes a conditional block — every [If](if.md), [Else If](elseif.md) and [Else](else.md) needs one."
---

End If

closes a conditional block — every [If](if.md), [Else If](elseif.md) and [Else](else.md) needs one.

Parameters are:

* none. `condition._end` declares no keys; the renderer emits a bare `end`.

How it runs: `pageX/actionX.lua` writes `end`. It also closes the `loop` fragments, because
the catalogue gives `loop` no `_end` of its own — [While](../loop/while.md), [For in next](../loop/for_next.md)
and [For in pairs](../loop/for_pairs.md) are closed with this command.

{{<img src="img/end_if-props.png" width="600">}}
