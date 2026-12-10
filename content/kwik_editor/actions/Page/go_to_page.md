---
title: Go To Page
weight: 30
summary: "Go To Page opens another page of the book, with an optional transition."
---

Go To Page

opens another page of the book, with an optional transition.

Parameters are:

* **page name** — `""`. Target page; besides a page's name it accepts `next` and `previous`;
* **effect** — `""`. Transition name;
* **delay** — `0`. Seconds to wait before switching;
* **duration** — `0`. Transition length.

How it runs: `AC.Page:gotoPage("{{pageName}}", "{{effect}}", {{delay}}, {{duration}})`;
`pageAction.lua` `M:gotoPage(pageName, effect, delay, duration)` resolves `next`/`previous`
against the book's page list and calls `composer.gotoScene` with those options.

{{<img src="img/go_to_page-props.png" width="600">}}
