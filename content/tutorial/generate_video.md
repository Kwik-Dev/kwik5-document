---
title: "Generate: a video clip"
weight: 3
---

The reference is one shot of `biscuit-comes-home`, page 2: the puppy bounds out of the grass. Its
provenance is committed — `out/biscuit-bounds-out/meta.json` and `chroma.json` — and the exact bodies
sent to the backend are in `Photoshop/biscuit/video/requests/`. The clips themselves are not: `*.mp4`
and `*.ogv` are gitignored, because they are regenerable and large.

| door | state | cost |
| --- | --- | --- |
| `kwik script run render_local` → your Guaardvark (`wan22-14b-i2v`) | **Available** | free, ~110 s a clip |
| `kwik script run to_ogv` (encode + verify) | **Available** | free |
| cloud `video_clip` | **Decided, not built** — catalogued at 5 credits per second, no worker: it refuses with `tool_unavailable` and holds no credits | — |

## Two profiles, and why you must not "fix" one to match the other

There is a **local** render profile and a **delivery** profile. They are different models on purpose.

| | local (`out/biscuit-bounds-out/meta.json`) | delivery (`video/requests/biscuit-bounds-out.json`) |
| --- | --- | --- |
| model | `wan22-14b-i2v` | `wan22-5b` |
| canvas | 512 × 288 | 1280 × 720 |
| fps | 16 | 24 |
| frames | 25 | 97 |
| inference steps | 4 | 30 |
| speed / polish | `speed_profile: lightx2v-4` | `interpolation_multiplier: 2` → 48 fps master |
| wall clock | 110.6 s a clip | not this machine |

`wan22-5b` produces black or noise under MPS — it is the delivery model, rendered where the card can
take it. Raising the local profile to match the delivery numbers does not buy quality, it buys a black
frame. What the local profile proves is *the direction and the motion*; the delivery body is the same
authored direction rendered properly, which is why both are derived from one source
(`Scripts/book.video.yaml` + `book.fountain`) rather than edited by hand.

## The recorded request

`Photoshop/biscuit/video/requests/biscuit-bounds-out.json` holds the exact body, its endpoint, and what
the shot should come out as:

```json
{
  "endpoint": "POST /api/batch-video/generate/image",
  "body": {
    "model": "wan22-5b", "width": 1280, "height": 720, "fps": 24,
    "duration_frames": 97, "num_inference_steps": 30,
    "interpolation_multiplier": 2, "prompt_style": "hand_drawn",
    "enhance_prompt": false, "seed": 960940644,
    "image_paths": ["…/Photoshop/biscuit/video/frames/biscuit-bounds-out.png"],
    "prompt": "<art direction + the motion + the camera + the keep-the-frame clause>",
    "negative_prompt": "text, lettering, subtitles, watermark, … flicker, camera shake, colour shift"
  },
  "expect": { "frames": 97, "seconds": 4.042, "master": "1920x1080" }
}
```

97 frames is not a round number: the authored beat is 4.0 s, and the story records
`clamped_to_model_max: true` with `duration_s: 4.042`. `plan.json` carries the master — 1920 × 1080 at
48 fps, 48.42 s, `wan22-5b`, `render_fps: 24`, `interpolation_multiplier: 2` — and it states in the file
that the master has no alpha: *"Guaardvark writes H.264/H.265 yuv420p only."*

The prompt is assembled from three authored things and nothing else: the art direction (one clause,
shared by every page), the motion and camera from `book.video.yaml`, and a keep-the-frame clause that
pins characters, faces, palette, brushwork and layout to the reference image. Regenerate the tree with:

```bash
kwik script run video_stories          # writes stories.yaml, plan.json, requests/*.json, frames/*.png
kwik script run video_stories --check  # exit 1 if any of it is stale
```

## The reference frame is rebuilt, not cropped

The page is 3:2 (1920 × 1280). Every installed video model declares 16:9, and Guaardvark reshapes a
request to the nearest declared ratio inside a 6 % tolerance — so a 3:2 request comes back 16:9 whether
or not you asked. Cropping the approved art would cut the caption plate and the figures' feet.

So `video_stories.py --frames` recomposes the frame **on the page's own bleed plate** (2776 × 1440, which
is 1.928 and therefore genuinely 16:9): each layer goes to its authored PSD coordinate shifted by the
plate offset, the result is cropped to 2560 × 1440, then scaled to the 1280 × 720 render canvas. The
frame is a real photograph of the page as the device sees it, not a slice of it. `frames/` is derived and
gitignored.

## A clip that has to sit over a moving plate

Guaardvark writes no alpha, and Theora has no alpha plane, so a moving character over a moving
background is rendered on a flat field and keyed. `requests/chroma_puppy_bounds.json` is that variant:
one uniform `#00B140`, no gradient, no floor, no cast shadow, full body head to toe. Its `expect.keying`
block is the contract the take is judged against, and `out/biscuit-bounds-out/chroma.json` is what the
take actually measured:

```json
"keying": { "color": "#00B140", "similarity": 0.14, "blend": 0.06,
            "despill": "mixed", "despill_mix": 0.55,
            "min_key_purity": 0.9, "margin_px": 8 }
```

What a keyed take looks like — a frame decoded from `out/biscuit-comes-home/alpha/clip.webm`, the split
take with the flat field removed:

{{<img src="./img/generate_keyed_frame.png" width="512" class="popup-image">}}

The dark ground is not the page: this file carries its transparency in VP9 side data, and `ffmpeg`
decodes it without that alpha, so the cut-outs land on the transparent field's residual colour. In the
book the same pixels sit over the plate, which is the whole point of keying rather than baking the
characters into the background.

**Probe before you key.** A clip whose "flat green" is really a gradient keys badly no matter what you
do afterwards, so the field is measured first and the take is rejected rather than fixed in post:

```bash
kwik script run chroma_key probe out/biscuit-bounds-out/clip.mp4 --color '#00B140'
```

At runtime the same job is done per frame by the `ogv` class's own `chromaKey` effect, with the key
colour and tolerance as layer properties — Theora cannot carry the alpha, so the book keys it while it
plays.

## Where the clip goes

`kwik script run render_local` drives the whole chain in this order, and the order matters:

```text
render  →  out/<slug>/raw/<stamp>.mp4    verbatim download, never edited
        →  out/<slug>/clip.mp4           the chosen take
encode  →  out/<slug>/clip.ogv (+ clip_b.ogv)
emit    →  Solar2D/App/<book>-video/…    assets/videos/<slug>.ogv,
                                         assets/images/<slug>/<slug>_video.png (poster),
                                         layers/<slug>_video.lua + <slug>_video_ogv.lua
```

```bash
kwik script run render_local --list            # what is pending
kwik script run render_local --page p1         # one page
kwik script run render_local --page p1 --chroma   # flat #00B140 take for keying
kwik script run render_local --all-pending
kwik script run to_ogv all                     # or: encode <in> -o <out.ogv> | verify <file.ogv>
kwik script run video_stories --app            # emit into the app tree
```

`video_stories --app` refuses to run when `clip.ogv` is older than `clip.mp4`, so a skipped encode fails
loudly instead of shipping a stale clip. The `.ogv` is not a codec preference — `plugin_movie` decodes
Ogg Theora and nothing else, through theoraplay, which accepts exactly one pixel format:

| constraint | why |
| --- | --- |
| `yuv420p` | theoraplay maps only `TH_PF_420` |
| no alpha | Theora has no alpha plane — key it at runtime |
| ≤ 2 audio channels | the plugin mixes into one Solar2D audio channel |
| even dimensions | 4:2:0 chroma subsampling |
| fps well under `config.lua`'s `fps` | playback advances one decoded frame per `enterFrame` |

## The two traps worth knowing before you debug for an hour

From `Solar2D/custom/components/ogv.lua`, both found the hard way:

1. **`plugin.movie` wants a resource-relative filename.** Hand it an absolute path — what
   `system.pathForFile` returns — and it fails with *"attempt to index a nil value"*, because it calls
   `pathForFile()` again internally and gets nil back.
2. **`MovieRect` is built from `texture.filename`**, and in a Kwik layer that produced an object with a
   nil texture and no parent: nothing ever decoded. The class therefore uses the plugin's documented DIY
   path — create the `MovieTexture`, create the `ImageRect` from the path it resolved itself, and hand
   the rect the texture.

## What is in git, and what is not

`*.mp4`, `*.ogv`, `frames/` and the emitted `assets/` trees are all gitignored. What the repository keeps
is the *provenance* and the *code*: `out/<slug>/meta.json` (page, takes, batch id, render profile, keyed
colour, seconds), `out/<slug>/chroma.json` (shot, reference frame, purity, crop) and the generated layer
`.lua`. That is why this page can quote a clip's numbers without shipping the clip — and why
`kwik script run render_local` is the thing you re-run, not something you download.

## Where this goes next

- the format and duration rules the book can absorb:
  [Media specs](https://kwiksher.com/cloud-sandbox/guides/05-media-specs/)
- the whole pipeline, page and video, from one Fountain file:
  [Building a repository by hand]({{% relref "/oss/build" %}})
- what a take costs in the cloud, once there is a worker: [The cloud](https://kwiksher.com/cloud-sandbox/guides/03-cloud/)
