---
title: "Screenshots"
chapter: true
weight: 13
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented.** `kwik screenshot` (`lua/commands/screenshot.lua`), an
> alias `shot`, with the capture route served by the plugin's
> `kwik/server/index.lua`.

`kwik screenshot` saves a PNG of what the Simulator is showing, so the CLI — and
an agent reading the image — can inspect the UI instead of guessing at it.

```text
kwik screenshot [path] [--out <file>] [--url <base>]
kwik screenshot [path] --book <book> --page <page> [--out <file>]
                        [--timeout <s>] [--json]
```

```bash
$K screenshot test/sample-books --book interaction --page button
# -> .kwik/logs/screenshot.png

$K screenshot test/sample-books --out /tmp/button.png --json
```

The file defaults to `<project>/.kwik/logs/screenshot.png` — the same fixed-path
convention as `.kwik/logs/simulator.log`, so a caller can find it without being
told.

## The capture happens inside the Simulator

The Simulator's server exposes `GET /api/screenshot`, which does
`display.captureScreen` and returns the bytes.

The OS-level alternative (macOS `screencapture`) needs **Screen Recording
permission** and a window id — which a CLI often cannot get — and it would include
the window chrome. This way the CLI needs neither, and gets exactly the stage
pixels.

The route lives in the plugin (`kwik/server/index.lua`), next to the other
`serve*` helpers, so it is available whenever the HTTP server is.

## Selecting the page first

`--book` / `--page` issue the same `GET /<book>/<page>` selection the other routes
do **before** the capture, because a cold Simulator shows the previous page.

A failed selection is a **warning, not an error** — the command still returns what
is on screen. `--book` without `--page` is exit 1.

## Exit codes and validation

- The command checks the **PNG signature** before writing, so a server that
  answers with an error body is **exit 3** rather than a corrupt file.
- An unreachable server is **exit 4**.
- A non-2xx response is exit 3, naming the status.
- A write failure is exit 10.

```bash
$K screenshot --json
# {"path":".../screenshot.png","bytes":123456,"book":"interaction","page":"button","url":"..."}
```

## `--url`

`--url <base>` (default `http://127.0.0.1:9090`) points at the running Simulator —
or at the same address a stub is listening on. `--timeout <seconds>` defaults to
30.

The Simulator's HTTP server has to be on: `env.props.httpServer = true` in
`Solar2D/main.lua`.

## Next

- [Running a project]({{% relref "/kwik_CLI/run" %}}) — launching the Simulator this captures
- [Interaction dispatch]({{% relref "/kwik_CLI/interact" %}}) — driving the page before you capture it
- [HTTP requests]({{% relref "/kwik_CLI/request" %}}) — the generic verb behind both
