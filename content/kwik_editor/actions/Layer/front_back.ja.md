---
title: 表面または裏面
weight: 60
summary: "Front または Back を使用すると、レイヤーをグループ内で最前面または最背面に移動できます。これにより、ページのレイヤー順序を変更することなく、オーバーレイを他のすべての要素の上に表示させることができます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 84e64d087b88d205
translated_at: "2026-12-16"
---

表面または裏面

レイヤーをグループの最前面または最背面に移動します。これにより、ページのレイヤー順序を変更することなく、オーバーレイを他のすべての要素の上に表示させることができます。

パラメーターは以下の通りです：

* **target** — レイヤー (`_target`, `""`);
* **front** — `true`. `true`で最前面へ、`false`で最背面へ移動します。

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`の後に`AC.Layer:frontBack(obj, {{front}})`を実行します。`layerAction.lua`が`M:frontBack(obj, front)`を呼び出し、`obj:toFront()`または`obj:toBack()`を実行します。

{{<img src="img/front_back-props.png" width="600">}}
