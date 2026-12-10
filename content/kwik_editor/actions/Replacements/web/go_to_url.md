---
title: Go To URL
weight: 10
summary: "Go To URL opens a web page in the device's browser."
---

Go To URL

opens a web page in the device's browser.

Parameters are:

* **url** — the address to open. The template quotes it:
  `system.openURL("{{url}}")`, so no escaping is needed in the model.

How it runs: straight to `system.openURL`, with no action class in between — which is why the
command needs no entry in `pageAction.lua` and works even when other actions of this class do
not.

{{<img src="img/go_to_url-props.png" width="600">}}
