---
title: editor select
weight: 24
summary: "Address one row of the running editor — a layer, an asset, an action, or one actionCommand of an action — so its panel opens where a screenshot can be taken."
translation: pending
translation_note: English body; Japanese pending
---

`kwik editor select` addresses **one row of the table in the running editor** and drives that
row's own selection handler. It is how a screenshot of a populated panel is taken without a
human clicking.

```bash
kwik editor select --layer background            # a layer row (the default)
kwik editor select --class canvas                # the layer row whose component class is canvas
kwik editor select --asset button-atlas          # an asset row
kwik editor select --action autoPlay             # an action row in the action list
kwik editor select --action autoPlay --index 1   # the first actionCommand of that action
kwik editor select --action autoPlay --edit      # the Edit button, for that action
```

The editor must be running with its HTTP server on — `env.props.httpServer = true`, or
`kwik run --http-server`. Without it every row answers **exit 4** and says so.

## Address fields

| flag | addresses | table it resolves to |
|---|---|---|
| `--layer <path>` | a layer, `parent/child` for a nested one | `layerTable` |
| `--class <name>` | the layer row whose component class is `<name>`; with `--layer` it filters that row instead | `layerTable` |
| `--asset <name>` | an asset | `assetTable` |
| `--action <name>` | an action of the current page | `actionTable` |
| `--action <name> --index <n>` | the *n*th actionCommand of that action, 1-based | `actionCommandTable` |
| `--table <name>` | picks the table when two addresses are given, or names one of the editing surfaces below | any served table |

A row that is not there is a **miss, exit 3**, and the message names what it looked for — an
`--index` past the end reports how many actionCommands the action holds.

## The action panel's two editing surfaces

`commandView` is the command-class palette; `commandbox` is the per-class entry box. Both take
a **command class** (`page.autoPlay`), which is *not* the component class `--class` names for
`layerTable` — which is why `--table` is required here:

```bash
kwik editor select --table commandView --class page.autoPlay
kwik editor select --table commandbox  --class page.autoPlay --index 1
```

`--index` is `commandbox`-only; with `commandView` it is a usage error. `--new` records that you
are in the create flow.

> **These two show the catalogue's defaults, not what a command stores.**
> Both dispatch `selectActionCommand` with `isNew = true`, so the properties they publish come
> from `resources/template/commands/model.lua`. To document an existing command, use
> `--action <name> --index <n>` above: that decodes the action's stored model. The two can
> disagree — `page.autoPlay` stores `delay`, `duration` and `effect`, none of which the
> catalogue declares, while the catalogue's `time` is read by nothing.

## Opening an action

`--edit` is the human-equivalent click on the action list's **Edit** button. It has no row of
its own — its handler dispatches `editor.action.selectAction` for the selected action — so the
caller names that action:

```bash
kwik editor select --action autoPlay --edit
```

After it the action editor is open on the stored model, and a following
`--action autoPlay --index 1` publishes one command's properties.

## Exit codes

| code | meaning |
|---|---|
| 0 | the row was selected; the panel shows it |
| 1 | usage — a missing or contradictory address, or a flag the named table does not take |
| 3 | miss — no such layer, class, asset, action, or index |
| 4 | no server, or the table is not served by the installed plugin |

## Taking the screenshot

`select` changes the editor; it does not capture it. Use the endpoint's screenshot route, or
capture the window:

```bash
screencapture -x -o -l <windowid> panel.png
```

Quit the simulator with `osascript -e 'tell application "Corona Simulator" to quit'` rather than
`pkill` — a killed simulator makes macOS show its "unexpectedly quit, reopen windows?" dialog on
the next launch, and every following launch stalls behind it.
