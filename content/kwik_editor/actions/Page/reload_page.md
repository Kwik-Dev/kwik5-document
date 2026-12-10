---
title: Reload Page
weight: 110
summary: "Reload Page reloads the current page — the way to reset a scene's state without leaving it."
---

Reload Page

reloads the current page — the way to reset a scene's state without leaving it.

Parameters are:

* **canvas** — `true`. Also reset the page's canvas state.

How it runs: `AC.Page:reloadPage({{canvas}})`; `pageAction.lua` `M:reloadPage(canvas)` sets
`app.reloadCanvas` when `canvas` is true and then goes to `custom.commands.page_reload`.

Known issue: with the catalogue's default `canvas = true` the action raises
`attempt to index global 'app' (a nil value)` at `pageAction.lua:31`, because the module reads
a global `app` instead of `Application.get()`; `canvas = false` avoids that path
(kwik5-plugin#44).

{{<img src="img/reload_page-props.png" width="600">}}
