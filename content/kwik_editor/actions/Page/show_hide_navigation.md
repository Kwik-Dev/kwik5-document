---
title: Show/Hide Navigation
weight: 130
summary: "Show/Hide Navigation shows, hides or toggles the book's navigation strip, for pages that should run without visible chrome."
---

Show/Hide Navigation

shows, hides or toggles the book's navigation strip — the row of page thumbnails that
`custom/components/thumbnailNavigation.lua` builds — for pages that should run without
visible chrome.

Parameters are:

| key | value | meaning |
|---|---|---|
| `mode` | `""` (default) | **toggle**: visible → hidden, hidden → visible |
| `mode` | `"show"` | always show |
| `mode` | `"hide"` | always hide |

`""` is the one a single button wants; `"show"` / `"hide"` are for a page that must
leave the strip in a known state regardless of what a previous page did.

How it runs: `pageAction.lua` `M:showHideNavigation(mode)` resolves
`custom/components/page_navigation.lua` and calls the **module-level** `show()` / `hide()`.
That module keeps the last instance it built and mirrors its `isVisible`, so the action
(which cannot know which page's instance exists) and the panel on screen always agree.
A project without that component does not crash the page: the action prints
`[kwik] page.showHideNavigation: custom/components/page_navigation.lua is missing` and
returns false.

Prerequisites, all of them easy to miss:

1. **the panel must exist.** `custom/components/thumbnailNavigation.lua` must be in the
   book's `common.components` list in `Solar2D/main.lua` (it is, in the template), and the
   book name must resolve in its `navigationProps` — the template now has a default for
   every book, with `navigationProps[book] = false` to opt out;
2. **one module, not two.** `thumbnailNavigation` and `pageAction` must require the same
   `custom.components.page_navigation`; the old `kNavi` copy under
   `Solar2D/lua_modules` is a different object and show/hide can never reach the panel;
3. **a trigger.** the catalogue only defines what the action does — a layer must dispatch
   it, e.g. `kwik layer add navToggle --class button --action onTap=showHideNavigation`;
4. the strip's thumbnails are `Solar2D/App/<book>/assets/thumbnails/<scene>.png`, one per
   scene in `App/<book>/index.lua` (see [Navigation thumbnails]({{% relref
   "/essentials/navigation_thumbnails" %}})).

{{<img src="img/show_hide_navigation-props.png" width="600">}}
