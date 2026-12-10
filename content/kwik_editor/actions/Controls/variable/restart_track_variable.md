---
title: Restart Tracking Var
weight: 20
summary: "Restart Tracking Var restarts tracking of the page's variables, so their 'after' behaviour — running a command when a value changes — is evaluated again from the current state."
---

Restart Tracking Var

restarts tracking of the page's variables, so their "after" behaviour — running a command when
a value changes — is evaluated again from the current state.

Parameters are:

* none. `variable.restartTrackVars` declares no keys and the renderer substitutes nothing: it
  emits `AC.Var:restartTrackVars()`.

How it runs: `variableAction.lua` `M:restartTrackVars(params)` resets the tracked values on
the page, which is what makes a variable's *isAfter* command fire again on the next change.

{{<img src="img/restart_track_variable-props.png" width="600">}}
