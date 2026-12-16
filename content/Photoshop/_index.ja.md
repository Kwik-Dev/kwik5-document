---
title: "Photoshop"
chapter: true
weight: 4
translation: pending
translation_note: English body; Japanese pending
---

The rules a `.psd` has to follow before Kwik can read it: which blend modes survive the trip to
Solar2D, how files and layers are named, and what canvas the art is composed on.

These are **authoring** rules — they apply in Photoshop, before the exporter or the CLI sees the file.
The exporter itself is documented under [Kwik Exporter - UXP]({{% relref "/kwik_exporter" %}}), and the
pipeline that consumes the result under [Open-source repositories]({{% relref "/oss" %}}).

| page | what it settles |
| --- | --- |
| [PSD blend mode]({{% relref "/Photoshop/blend_mode" %}}) | the modes Kwik supports; anything else must be merged first, or the Simulator draws something Photoshop did not |
| [PSD Naming Rule]({{% relref "/Photoshop/naming_rule" %}}) | project, file and layer naming |
| [PSD Screen Size Orientation]({{% relref "/Photoshop/screen_size_orientation" %}}) | the canvas sizes, landscape and portrait, and the `.atn` actions that set them |
