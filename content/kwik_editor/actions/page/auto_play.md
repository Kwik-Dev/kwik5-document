---
title: Auto Play
weight: 10
---

Auto Play

turns the pages by itself: after a delay the editor's runtime moves to the **next** page in
the book, which is what you want for a slide show, a picture book read without tapping, or
a title sequence.

Parameters are:

* **time** — seconds to wait before the page changes. The default is `10`
  (`resources/template/commands/model.lua`, class `page`, command `autoPlay`).

That is the only parameter the command defines. The older version of this page also
described a *Go to NEXT page automatically* switch. There is no such switch in the current
command: the action always advances to the next page, because that is what the runtime
does —

* `pageAction.lua:6` — `M:autoPlay(effect, delay, duration)` waits `delay` and, when an
  `effect` is given, passes `{effect = effect, time = duration}` on;
* `Application.lua:381` — `app:autoPlay(delay, _options)` finds the current page in
  `app.props.scenes` and opens the entry after it (`app.props.scenes[i + 1]`, wrapping to
  the first page on the last one) after `delay * 1000` ms.

`effect` and `duration` therefore belong to the page transition, not to this action's own
settings.

{{<img src="img/auto_play-action-props.png" width="600">}}

This is the editor with `autoPlay` selected in the action list of the `page` page of
`kwik5-sample-actions` (green row) and the `page.autoPlay` node open. The panel shows its
title only, and the reason is a chain of three files rather than a missing catalog entry
(the entry exists twice — `resources/template/commands/model.lua`, class `page`, command
`autoPlay`, `time = 10`, and the editor's own `kwik/editor/action/_model.lua`):

* `kwik/editor/action/actionCommandPropsTable.lua:create` renders one row per entry in
  `model.properties` and nothing when that list is empty;
* the list is filled by `kwik/editor/action/controller/selectActionCommand.lua`, which for
  an **existing** action walks `commandClass.params` (line 74) and for a **new** one walks
  `commandModel[commandClass]` (lines 52-64), then publishes it through
  `UI.editor.actionCommandPropsStore`;
* that controller is reached from the action table's Edit button —
  `kwik/editor/action/actionTableListener.lua:66-75`, which only dispatches
  `editor.action.selectAction` when `self.lastTarget` has been set by a real row click.

So the panel is empty when the props list was never published for that row, which is what
happens when the selection is driven programmatically: the live `select` verb cannot do it
either, because the interaction endpoint's `EDITOR_TABLES` has no action tables
(Kwik-Dev/kwik5-plugin#45). Clicking the row in the running editor does publish it.

{{<img src="img/auto_play-props-table.png" width="600">}}

The same action after a click on its `page.autoPlay` row: four property rows — `delay`,
`duration`, `effect`, `time` — which is exactly the key set stored in the action's model, not
the single `time` the catalog declares. The rows carry **names only**: the value field for
each property is created inside a commented-out block (`actionCommandPropsTable.lua:120-133`,
the `newTextField` branch), so there is no widget to type a value into. Reading the values
therefore means opening `models/<page>/commands/<action>.json`.

One consequence worth knowing: the stored action for the sample page,
`Solar2D/App/Page/models/page/commands/autoPlay.json`, carries four keys —

```json
{"actions":[{"command":"page.autoPlay","params":{"delay":0,"duration":0,"effect":0,"time":10}}],"name":"autoPlay"}
```

— while the catalog declares only `time`. `delay`, `duration` and `effect` come from the
renderer's template (`pageX/actionX.lua`, `AC.Page:autoPlay({{effect}}, {{delay}},
{{duration}})`) and are passed on to the page transition by `pageAction.lua:6`; the catalog
never declares them. That is an inconsistency in the plugin (template versus catalog), not
something the page sets.

Until the props list is populated for an existing action, the value has to be written in
the command's model (`models/<page>/commands/autoPlay.json`).
