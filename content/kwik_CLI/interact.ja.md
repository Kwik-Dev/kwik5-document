---
title: "Interaction dispatch"
chapter: true
weight: 11
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik interact` and `kwik request`
> (`lua/commands/interact.lua`, `lua/commands/request.lua`, `lua/lib/http.lua`,
> `host/http.go`), with `interact_test.go`, `host/http_test.go` and the
> interaction dispatch specs.

The Kwik Simulator's server exposes an **interaction endpoint**. It receives an
event for a named scene layer and synthesizes the matching pointer or touch event
onto it, so the layer's button, drag, swipe, … fires exactly as it would from real
input.

`kwik interact` lists the layer objects a project has, and dispatches one event
(or an ordered list) at them. It is how a coding agent can exercise a page's
interactions without a human at the mouse.

> **The endpoint is under construction**, so every request can be pointed at a
> stub with `--url`, and `--dry-run` prints the body and sends nothing.

```text
kwik interact [list] [--book <book>] [--page <page>] [--json]
kwik interact send <layer> [flags]
kwik interact sequence --file <events.json> | --events '<json>' [flags]
```

Aliases: `dispatch` → `interact`, `mouse` → `interact`, and `send` also answers to
`dispatch` / `tap` / `mouse`.

## `interact list`

`list` reads the **local project** — the same scenes [`kwik layer`]({{% relref "/kwik_CLI/layer_add" %}})
reads — so it works while the endpoint is under construction and names what a
dispatch may target.

```bash
$K interact list --book interaction --page button
$K interact list --json
```

It reports each page's layer objects. A malformed scene is warned about, not
fatal: the other pages may still be dispatchable.

## `interact send`

`send` builds the endpoint's request body and POSTs it to
`<base>/api/interaction/dispatch`.

```bash
# tap the kwkwitch button on the reference interaction/button page
$K interact send kwkwitch --book interaction --page button

# channel is tap by default; these are the rest
$K interact send ellipse_0 --book interaction --page drag --channel touch --phase began --x 960 --y 640
$K interact send readMe/en --channel release
$K interact send kwkwitch --table layerTable --channel select

# print the request body and send nothing
$K interact send kwkwitch --dry-run --json
```

- `--channel` is one of `tap`, `touch`, `swipe`, `accelerometer`, `release`,
  `select`, `alt`, `control`, `rightClick`. An unknown channel is exit 1 listing
  the valid ones — the CLI refuses rather than letting the server guess.
- `--page` defaults to the page in the same book that declares the layer, which is
  exactly what `list` is for. A layer the project does not know is **warned about
  and still sent**: the endpoint is authoritative, and nested or editor names are
  not all in the scene.
- `--table` names the editor table (`layerTable` is the default, and the only one
  the scene channels ignore). An unknown table is exit 1.
- `--no-target` sends the event with no `event.target`. The endpoint injects the
  layer by default because the interaction classes read their properties through
  it.
- `--expect-events` fails (exit 3) when the dispatch fired nothing — the
  endpoint's silent-failure mode has no other symptom. `--expect-no-events` is the
  inverse.
- A `--url` that already names a route is used as it stands; `--path` overrides
  the route. The default base is `http://127.0.0.1:9090`.

**Exit codes:** a `success: false` body is exit 3; an unreachable endpoint is
exit 4.

### Request body

The endpoint's body is built from the flags. There is no `universe` field — the
`channel` determines both the target table and the call.

| Field | Flag | Notes |
|---|---|---|
| `layer` | positional | resolved against the scene, or against an editor table |
| `channel` | `--channel` | default `tap` |
| `class` | `--class` | selects the class child of a layer |
| `book` / `page` | `--book` / `--page` | if given, select them first |
| `numTaps` | `--num-taps` | `tap` defaults to `1` — a tap-type button filters on it |
| `phase` | `--phase` | for `touch`: `began`, `moved`, `ended`, `cancelled` |
| `x` / `y` | `--x` / `--y` | content coordinates; default to the object's |
| `deltaX` / `deltaY` | `--delta-x` / `--delta-y` | end point relative to the object |
| `direction` | `--direction` | for `swipe`: `up`, `down`, `left`, `right` |
| `id` | `--id` | touch id for multitouch bookkeeping |
| `target` | `--no-target` | injects `event.target`; default on |
| `settleMs` | `--settle-ms` | delay before reading the response, for timer effects |

The response carries `route` (the actual call used), `stateBefore`/`stateAfter`,
and `sceneEvents` — the list of scene events the dispatch fired, which is the most
useful thing to assert on.

## `interact sequence`

One event is not enough for a drag or a pinch. `sequence` posts an ordered list to
`/api/interaction/sequence`, dispatched in order with an optional step delay:

```bash
$K interact sequence --file drag.json        # {"events":[…],"stepMs":50}
$K interact sequence --events '[{"channel":"touch","layer":"ellipse_0","phase":"began"}]'
```

Each event needs a valid `channel`; the body is either a bare list or an object
with an `events` list and an optional `stepMs`.

## `kwik request`

`kwik request` is the raw HTTP verb behind `interact`, useful for `/hprint` and
other routes on the Simulator's server:

```bash
$K request POST http://127.0.0.1:9090/hprint --json-body '"hello"'
$K request GET  http://127.0.0.1:9090/app --json
$K request POST http://127.0.0.1:9090/api/interaction/dispatch \
   --json-body '{"layer":"kwkwitch","channel":"tap"}' --json
```

```text
kwik request <method> <url> [--json-body <json>] [--body <text>] [--file <path>]
                           [--header name:value] [--timeout s] [--fail] [--json]
```

- `--json-body <json>` sends the body as JSON and sets `Content-Type:
  application/json`; `--body <text>` sends it verbatim; `--file <path>` reads it
  (`.json` is treated as JSON).
- `--header <name:value>` is repeatable; `--timeout <seconds>`; `--fail` exits 3
  on a non-2xx.
- `--json` prints `{status, ok, headers, body}`; otherwise the body is printed.

The exit code reflects the **exchange**, not the HTTP status — 0 for any completed
request (like `curl`), 4 when it could not be reached. Use `--fail` to also fail on
a non-2xx status.

The host binding behind it is `kwik.http.request(method, url, opts)`, which
returns `{status, ok, headers, body}`. A table body is JSON-encoded with
`Content-Type: application/json`, and a non-2xx status is a **result, not an
error**, so the caller can read the body the endpoint sent with it. `download` is
unchanged.

## Running the endpoint

The command needs the Simulator's HTTP server: `env.props.httpServer = true` in
`Solar2D/main.lua`, with the refresh watcher off. Without it, pointing `--url` at a
stub is the way to exercise the CLI.

**Testing without a Simulator.** The Go unit tests start a stub HTTP server with
`httptest`, point `interact send --url <stub>` at it, and assert the method, path,
`Content-Type` and JSON body the CLI sent, plus the exit codes for a failed
dispatch, a silent dispatch and an unreachable one. `./kwik test` also runs the
interaction dispatch spec, which drives the reference `interaction/button` page
(`kwkwitch`, `readMe/en`) through a Python stub endpoint. Neither needs a live
Simulator.

## Next

- [Commands]({{% relref "/kwik_CLI/commands" %}}) — the full command surface
- [Command actions]({{% relref "/kwik_CLI/command_actions" %}}) — what a dispatched event fires
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes
