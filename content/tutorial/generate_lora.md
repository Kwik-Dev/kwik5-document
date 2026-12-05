---
title: "Generate: a Cast LoRA"
weight: 5
---

A Cast LoRA is how a character stays the same character across pages: a small adapter trained on one
subject, addressed not by a phrase typed into a prompt but by a **number** and a **trigger word** the
backend owns.

The reference is Biscuit and Ellie, from `biscuit-comes-home`. The book's own record of them is in
`Photoshop/biscuit/p2/page.model.md`:

```text
### biscuit
- Cast: 16 · Trigger: biscuit_v1 · Mode: layered
### ellie
- Cast: 15 · Trigger: ellie_v1 · Mode: layered
```

| door | state | cost |
| --- | --- | --- |
| using a trained LoRA — `subject_ids` in a render | **Available** | free locally |
| cloud `cast_train` | **Catalogued, no worker**: 40 credits per LoRA (D13), but the API refuses it with `503 tool_unavailable` and holds no credits | — |
| local training — Guaardvark's Cast Library | **Available** (upstream project's feature) | free, your GPU |
| local training — RunPod LoRA trainer plugin | **Available** (upstream project's plugin) | your RunPod bill |
| a dataset layout to train from | **Available** — `kwik script run cast_sheets --dataset` | free |

## What is actually being addressed

Three things travel together, and only one of them is text:

| layer | value for Biscuit | where it lives |
| --- | --- | --- |
| cast id | `16` | the Cast registry: `book.yaml` → `cast.biscuit.subject_id`, or the model's `- Cast: 16` |
| trigger | `biscuit_v1` | the same entry, applied **by the backend**, never typed into a prompt |
| description | *a small scruffy terracotta-coloured puppy with one white ear, a knotted teal bandana…* | the prompt, as words |

That split is the discipline: the description tells the model what it is drawing, the id tells it *whose*
version of that to draw. Typing `biscuit_v1` into a prompt does nothing useful — it is not a magic word to
the text encoder, it is a registry key.

In a `book.yaml` project the registry is one block, read by every generator (`render_pages`,
`cast_sheets`, `render_layered`, `identity_check`):

```yaml
cast:
  biscuit:
    name: Biscuit
    kind: character
    subject_id: 16
    trigger: biscuit_v1
    description: a small scruffy terracotta-coloured puppy with one white ear, …
  porch:
    name: Farmhouse Porch
    kind: environment      # no LoRA, no trigger — an environment id must never be sent
```

`biscuit-comes-home` does not commit a `book.yaml`; its cast is generated from the Fountain tags into each
`page.model.md`, which is why the ids are readable page by page. Both routes end at the same place — a
`subject_ids` array in a render body:

```json
{ "prompts": ["<the page prompt>"], "subject_ids": [15, 16], … }
```

Get that array wrong in either direction and you get a different book: an id for the wrong character puts
Ellie's face on the puppy, an environment id gets the request rejected outright, and a missing id gets a
generic dog that looks nothing like page 1.

## The dataset a LoRA is trained on

You do not need to render character sheets by hand. `cast_sheets` produces the training set from the
Cast's own subject ids — no retraining to make the sheet, triggers applied by the backend:

```bash
kwik script run cast_sheets --render              # 8 views per character, 1024x1536
kwik script run cast_sheets --assemble --dataset   # PSD from the views, plus datasets/<trigger>/
kwik script run cast_sheets --render hero          # one character only
```

Biscuit's eight views, the set a dataset is cut from (`docs/evidence/cast_biscuit.png` in the book):

{{<img src="./img/generate_cast_views.png" width="1000" class="popup-image">}}

The eight views and their order are fixed, so two characters' sheets are comparable:

```text
face_forward, body_front, face_threequarter, body_threequarter,
face_profile, body_side, body_back, detail_outfit
```

`--dataset` writes one directory per trigger — `datasets/biscuit_v1/` — containing `<view>.png`,
`<view>.txt` (the caption, which carries the registered trigger word) and a `dataset.yaml`. That directory
is the input to a trainer; the invariants in the prompt tail (one outfit, one hairstyle, one palette, one
light direction, one medium, flat neutral backdrop, no text, no props the character does not own) are what
keep a dataset from teaching the trainer two different characters.

In `biscuit-comes-home` the training sets are real but **not in the public repository**: `datasets/` is
gitignored, because a dataset is derived from cast sheets that are themselves derived. The trigger names
survive in every `page.model.md`, so the artefact you can check is the identity, not the images.

## Training: local, and who wrote it

Local training belongs to **Guaardvark**, not to Kwik — Kwik addresses the result. Two paths, both the
upstream project's:

- the **Cast Library** in Guaardvark (the registry the ids above point into), and
- the **RunPod LoRA trainer** plugin (`plugins/runpod_lora_trainer/`), which renders a training run on
  rented hardware and returns an adapter.

A plugin that is switched off answers `503` for its route; that is the contract, not a fault. Setup and
environment variables are documented where the fork is:
[Guaardvark]({{% relref "/oss/guaardvark" %}}) and
[its fork features]({{% relref "/oss/guaardvark/cloud-plus" %}}).

Cloud training is the job a laptop should not do — D12 calls `cast_train` the canonical cloud job, and
D13 prices it at **40 credits per LoRA** — but the catalogue entry is ahead of the worker: today every
non-render tool, `cast_train` included, is refused before a hold is placed:

```json
{ "error": "tool_unavailable", "message": "cast_train has no worker yet; no credits were held." }
```

So the priced path is real, the implementation is not, and nothing is charged for asking.

## Using it

`subject_ids: [16]` is the whole API. Then the book consumes the result like any other image: the sprite
placement in `page.layers.yaml`, the `Cast:` line in the model, the render body. Identity checks
(`Scripts/identity_check.py`) compare a cast sheet against a page render, which is how a drifted character
is caught before it reaches eleven pages.

## Where this goes next

- the image call that consumes `subject_ids`: [Generate: an image]({{% relref "/tutorial/generate_image" %}})
- where the character is placed on the page: [Layers]({{% relref "/kwik_editor" %}})
- the price list in one table: [The cloud](https://kwiksher.com/cloud-sandbox/guides/03-cloud/)
