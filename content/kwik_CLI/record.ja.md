---
title: "Recording"
chapter: true
weight: 14
translation: pending
translation_note: English body; Japanese pending
---

> **Status: implemented and verified.** `kwik record` (SPEC.md §25), with the
> capture routes served by the plugin's `kwik/server/` and the end-to-end
> integration at `kwik test test/e2e --record`.

`kwik record` records the running Simulator to a video: it starts a frame-capture
loop inside the Simulator, waits, stops it, and assembles the frames with `ffmpeg`
into an `.mp4`.

It works **without OS Screen Recording permission** and without window chrome, and
is usable both by hand and from the end-to-end spec — so an animation or
interaction can be reviewed, and analyzed by an AI, after the fact.

```text
kwik record [path] [--out <file>] [--url <base>] [--book <b> --page <p>]
                   [--fps <n>] [--seconds <s> | --frames <n>]
                   [--keep-frames] [--timeout <s>] [--force] [--stop] [--json]
```

Alias: `rec` → `record`.

```bash
$K record test/sample-books --book animation --page blink --fps 15 --seconds 3 --out /tmp/blink.mp4
$K record --stop                         # stop and report a hand-run recording (no assembly)
$K record --book animation --page blink --frames 60 --keep-frames --json
```

## Why the capture is inside the Simulator

The OS route (`screencapture`) needs Screen Recording permission and a window id,
and captures the whole desktop. Polling `/api/screenshot` from the CLI would cost
one HTTP round trip per frame.

Instead the Simulator captures its **own** frames on a timer — the same
`display.captureScreen` + `display.save` pair `screenshot` uses — the CLI asks when
to stop, and reads the frames off disk. No new Solar2D API.

## Plugin routes

```
GET    /api/recording/start?fps=<n>&maxFrames=<n>[&force=1]  -> {id, dir, pattern, fps, frame}
GET    /api/recording/stop                                    -> {id, dir, pattern, fps, frames}
GET    /api/recording/status                                  -> {recording=true, id, frame, maxFrames}
DELETE /api/recording                                         -> {removed=true}
```

- `start` refuses with `{error="already recording", …}` while one is running, unless
  `force=1` (cancel and restart). `maxFrames` is mandatory and capped (1800).
- `stop` cancels the timer and reports the frame count, the **absolute** directory,
  and the filename pattern. A Simulator restart loses an in-flight recording —
  that reports `frames=0`, not an error.
- `status` lets `kwik record --stop` find and stop a hand-run recording.
- `DELETE` removes the frame files.

The frames land in `system.TemporaryDirectory` under a flat name
(`<id>-frame-%05d.png`), so no `mkdir` is needed and the CLI reads them directly
with `kwik.fs`.

## Flow

1. Require a project; default `--out` is
   `<project>/.kwik/logs/recording.mp4` (the fixed-dir convention of
   `simulator.log` and `screenshot.png`).
2. With `--book` / `--page`: select and render the page first (a cold Simulator
   shows the previous page).
3. `GET …/api/recording/start`.
4. Wait `--seconds` (**default 5**) or until `--frames` are reported, bounded by
   `--timeout` (default duration + 10 s).
5. `GET …/api/recording/stop`.
6. Assemble with `ffmpeg`.
7. Unless `--keep-frames`: `DELETE …/api/recording`.

`--json` prints `{path, frames, fps, requestedFps, seconds, bytes, frames_dir}`.

## `ffmpeg` assembly

```
ffmpeg -y -framerate <fps> -i <dir>/<pattern> -c:v libx264 -pix_fmt yuv420p \
       -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" <out>
```

- `libx264` + `yuv420p` needs **even** width and height; the stage is 480 × 295, so
  the `scale` filter is required.
- `-framerate <fps>` is the *input* rate, kept equal to the recording fps so
  playback is real-time even if the Simulator dropped frames. `--json` reports both
  `requestedFps` and the effective `frames/seconds` — **dropped frames are not a
  failure**.
- `.mp4` by default; an `--out` ending `.mov` keeps H.264 in mov.
- A non-zero `ffmpeg` exit is exit 3 with the last stderr lines.

## Exit codes

**1** usage, **3** the server or `ffmpeg` failed, **4** the server is unreachable.
A missing `ffmpeg` is exit 3 with the frames **kept**, and the directory named.

## Guardrails

- **Frames are capped** — by `maxFrames`, by `stop`, and by the route's absolute
  cap. A Simulator restart means "no frames", not an error.
- **`captureScreen` is synchronous and allocates a texture per call.** 15 fps is a
  safe default; 60 will drop frames.
- **One recording at a time.**
- **No audio** — out of scope.

## In the test suite

`kwik test test/e2e --record` records every e2e page: `--record` (with
`--record-fps`, default 15, and `--record-hold`, default 2 s) makes the e2e support
layer record each page around its `kwik run`, then stop, assemble, and write
`<project>/.kwik/logs/record/<page>.mp4`.

A failed recording is a **warning**, not a page failure, and the normal e2e result
is unchanged.

## Next

- [Screenshots]({{% relref "/kwik_CLI/screenshot" %}}) — the single-frame version of this
- [Running a project]({{% relref "/kwik_CLI/run" %}}) — launching and observing the Simulator
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes
