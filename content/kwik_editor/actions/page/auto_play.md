---
title: Auto Play
weight: 10
summary: "Turns the pages by itself: after a delay the editor's runtime moves to the next page, for a slide show or a picture book read without tapping."
---

**Auto Play** turns the pages by itself: after a delay the runtime moves to the **next** page in
the book, wrapping to the first page when the last one finishes. It is what a slide show, a
picture book read without tapping, or a title sequence is built from.

Parameters are:

* **effect** — the page transition to use. Leave it empty for no transition; a transition name
  (`"fade"`, `"slideLeft"`, …) is passed to the runtime's page switch.
* **delay** — seconds to wait before the page changes.
* **duration** — length of the transition, and the value the runtime uses as the page-change
  timer.

{{<img src="img/auto_play-props-table.png" width="600">}}

The action always advances to the next page; there is no separate switch for it. With no
`effect`, `delay` is the whole story: the runtime waits `delay` seconds and switches.
