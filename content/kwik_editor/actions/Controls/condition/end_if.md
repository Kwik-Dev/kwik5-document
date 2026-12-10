---
title: End If
weight: 30
summary: "End If closes a conditional block — every [If](if), [Else If](elseif) and [Else](else) needs one."
---

End If

closes a conditional block — every [If](if), [Else If](elseif) and [Else](else) needs one.

Parameters are:

* none. `condition._end` declares no keys; the renderer emits a bare `end`.

How it runs: `pageX/actionX.lua` writes `end`. It also closes the `loop` fragments, because
the catalogue gives `loop` no `_end` of its own — [While](while), [For in next](../loop/for_next)
and [For in pairs](../loop/for_pairs) are closed with this command.

{{<img src="img/end_if-props.png" width="600">}}
