---
title: Actions
weight: 75
pre: "<b></b>"
chapter: true
summary: "Actions: the command panel, the JSON an action is stored as, and the 74 commands the editor offers."
---

An **action** is a named list of commands belonging to one page. The panel below builds that list;
this section documents every command the editor can put in it.

## What an action is

An action is stored next to the page it acts on, as JSON:

```
Solar2D/App/<Book>/models/<page>/commands/<action>.json
```

```json
{"actions":[{"command":"animation.play","params":{"_target":"","target":"rect_0_linear"}}],"name":"play"}
```

`command` is `<class>.<verb>` and names exactly one row of the catalogue (below); `params` are the
values that row runs with. An action with several commands stores several entries in `actions`, in
the order they were added. `Solar2D/App/<Book>/models/<page>/commands/` therefore holds one file per
action of that page.

## The panel

The action icon in the top bar toggles the action panel for the open page. Its parts
(`kwik/editor/action/index.lua`, `views`):

| part | what it is |
|---|---|
| action table | the page's actions — one row each, with **New** and **Edit** |
| `commandView` | the palette: one row per command class, grouped as the catalogue groups them |
| `commandbox` | the entries of the class you picked in the palette |
| actionCommandTable | the commands already in the open action, one row each |
| props table | the parameters of the selected command row |
| **Delete** / **Save** / **Cancel** | act on the open action |

<img src="{{< ref-img "./img/action-panel.png" >}}" width="960" class="popup-image">

Picking a class in `commandView` fills `commandbox` with that class's entries; picking an entry
adds it to the action and shows its parameters in the props table. A parameter marked `_target` in
the catalogue is what the command template substitutes as `{{target}}`.

Nothing is written until **Save** is pressed. Until then the panel is editing the in-memory model,
which is why a screenshot of the panel is a screenshot of a *stored* action, not of a template.

## The command catalogue

The classes and their commands are declared in `resources/template/commands/model.lua`
(`M.menu` → `M.commands`): **74 commands in 23 classes**. The section you are reading documents
each of them, and every command page ends with a capture of that command's props table.

### Top-level classes

| class | commands | |
|---|---|---|
| [Animation](Animation/) | 5 | pause, play, playRandom, playSequential, resume |
| [Audio](Audio/) | 11 | fade, fadeOut, muteUnmute, pause, play, record, resume, rewind, setMasterVolume, setVolume, stop |
| [Image](Image/) | 1 | edit |
| [Layer](Layer/) | 2 | frontBack, showHide |
| [Page](Page/) | 4 | autoPlay, gotoPage, reload, showHideNavigation |

### Controls

| class | commands | |
|---|---|---|
| [Action](Controls/action/) | 3 | play, playRandom, playSequential |
| [Condition](Controls/condition/) | 6 | __if, __if_, _else, _elseif, _elseif_, _end |
| [Loop](Controls/loop/) | 5 | _for_next, _for_pairs, _repeat, _until, _while |
| [External Code](Controls/code/) | 1 | code |
| [Language](Controls/language/) | 1 | set |
| [Timer](Controls/timer/) | 4 | cancel, create, pause, resume |
| [Variable](Controls/variable/) | 2 | editVar, restartTrackVars |

### Interactions

| class | commands | |
|---|---|---|
| [Button](Interactions/button/) | 1 | onOff |
| [Canvas](Interactions/canvas/) | 4 | brush, erase, redo, undo |
| [Screenshot](Interactions/screenshot/) | 1 | take |

### Replacements

| class | commands | |
|---|---|---|
| [Countdown](Replacements/countdown/) | 3 | play, reset, stop |
| [Filter](Replacements/filter/) | 4 | cancel, pause, play, resume |
| [Multiplier](Replacements/multipliers/) | 2 | play, stop |
| [Particles](Replacements/particles/) | 2 | play, stop |
| [Sprite](Replacements/sprite/) | 2 | pause, play |
| [Video](Replacements/video/) | 6 | muteUnmute, pause, play, resume, rewind, seek |
| [Web](Replacements/web/) | 1 | goto |

### Physics

| class | commands | |
|---|---|---|
| [Physics](physics/) | 3 | applyForce, gravity, setBodyType |

The `Replacements > ReadMe` row of the panel declares no commands, so it has no pages here.

## Reading a command page

Every page names the command as the catalogue declares it, lists the parameters with the
defaults from `resources/template/commands/model.lua`, and cites the two places the command
actually runs, so a divergence between the catalogue and the runtime is documented rather than
smoothed over:

- `pageX/actionX.lua` — the template, i.e. the placeholders (`{{target}}`) that are substituted
- `kwik/commands/kwik/*Action.lua` — the method and its argument order

Pages that document the sample project also quote the stored
`Solar2D/App/<Book>/models/<page>/commands/<action>.json`.
