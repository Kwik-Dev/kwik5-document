---
title: Set Language
weight: 10
summary: "Set Language switches the book's language and optionally reloads the page so the new strings take effect."
---

Set Language

switches the book's language and optionally reloads the page so the new strings take effect.

Parameters are:

* **lang** — `""`. The language code to switch to;
* **reload** — `true`. Reload the current page after switching.

How it runs: `AC.Language:setLanguage(UI, "{{lang}}", {{reload}})`; `languageAction.lua`
`M:setLanguage(UI, lang, reload)` stores the code on the page and, when `reload` is set,
reloads through `composer.gotoScene("page_reload")`.

That bare scene name is worth knowing: it differs from the reload used by
[Reload Page](../../Page/reload_page.md), which goes through `custom.commands.page_reload`. A book
without a `page_reload` scene logs `module 'page_reload' not found` (kwik5-plugin#44).

{{<img src="img/set_language-props.png" width="600">}}
