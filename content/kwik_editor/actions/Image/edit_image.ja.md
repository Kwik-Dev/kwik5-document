---
title: 画像を編集
weight: 40
summary: "Edit Imageは、アニメーションシステムによる移動ではなく、実行時にイメージレイヤーのジオメトリ（位置、サイズ、スケール、回転）を変更します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 3f5856047ed694d2
translated_at: "2026-12-16"
---

画像を編集

アニメーションシステムによる移動ではなく、実行時に画像レイヤーのジオメトリ（位置、サイズ、スケール、回転）を変更します。

パラメーターは以下の通りです：

* **target** — `UI.sceneGroup`で参照される画像レイヤー (`_target`, `""`)
* **x**, **y** — position;
* **width**、**height** — サイズ
* **x scale**、**y scale** — 倍率
* **回転** — 度

動作の流れ：まず `obj = UI.sceneGroup["{{target}}"]` が実行され、次に `AC.Image:edit(obj, {{x}}, {{y}}, {{width}}, {{height}}, {{xScale}}, {{yScale}}, {{rotation}})` が実行されます。その後、`imageAction.lua` と `M:edit(obj, x, y, width, height, xScale, yScale, rotation)` がそれらを適用します。カタログは7つの数字すべてを空の文字列として分類します。レンダラーはこれらをクォートなしで置換するため、フィールドが設定されていない場合はデフォルト値ではなく構文エラーとなります。

{{<img src="img/edit_image-props.png" width="600">}}
