---
title: External Code
weight: 20
summary: "External Code injects a line of Lua into the generated command module — the escape hatch for anything the editor's own commands cannot express."
---

External Code

injects a line of Lua into the generated command module — the escape hatch for anything the
editor's own commands cannot express.

Parameters are:

* **line** — the Lua statement, substituted as-is (`{{line}}` is a bare placeholder, not a
  quoted string).

How it runs: the renderer writes `{{line}}` straight into the module body
(`pageX/actionX.lua`, branch `externalcode.code`), so the text must be a complete, valid Lua
statement. An empty value produces an empty line, which is why an action with this command
and no code compiles but does nothing.

{{<img src="img/external_code-props.png" width="600">}}
