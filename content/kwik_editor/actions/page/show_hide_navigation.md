---
title: Show/Hide Navigation
weight: 130
summary: "Show/Hide Navigation toggles the book's navigation bar, for pages that should run without visible chrome."
---

Show/Hide Navigation

toggles the book's navigation bar, for pages that should run without visible chrome.

Parameters are:

* none declared. The catalogue gives this command no keys, yet the renderer emits
  `AC.Page:showHideNavigation({{target}})` and `pageAction.lua` `M:showHideNavigation()` takes
  no argument at all — the target the template writes is ignored. That is a
  catalogue-versus-template mismatch worth knowing before adding a parameter.

How it runs: `pageAction.lua` calls `Navigation.show()` / `Navigation.hide()`, where
`Navigation` is `custom/components/page_navigation.lua`. That module exposes `show`/`hide` on
the instance it builds, so the call only works if the module also provides them at module
level (kwik5-plugin#44).

{{<img src="img/show_hide_navigation-props.png" width="600">}}
