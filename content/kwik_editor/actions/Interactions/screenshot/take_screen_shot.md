---
title: Take Screen Shot
weight: 40
summary: "Take Screen Shot saves a picture of the running page — the command behind a 'share this page' feature."
---

Take Screen Shot

saves a picture of the running page — the command behind a "share this page" feature.

Parameters are:

* **title** — `""`. Title shown on the confirmation;
* **message** — `""`. Text shown on the confirmation;
* **shutter** — `true`. Play the camera shutter animation;
* **hide layers** — a list of layers to leave out of the picture.

How it runs: `AC.Screenshot:take("{{title}}", "{{message}}", {{shutter}}, { … })`, where the
template expands `hideLayers` into a `"{{name}}",` list; `screenshotAction.lua`
`M:take(title, pmsg, shutter, hideLayers, listener)` saves the file and calls the listener — a
fifth argument the template never passes.

{{<img src="img/take_screen_shot-props.png" width="600">}}
