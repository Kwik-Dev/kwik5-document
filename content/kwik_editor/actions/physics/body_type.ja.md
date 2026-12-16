---
title: ボディタイプ
weight: 20
summary: "Body Typeは、実行中にボディの状態をstatic、dynamic、またはkinematicの間で切り替えます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 132b52dcc43ac505
translated_at: "2026-12-16"
---

ボディタイプ

実行中に、ボディの状態をstatic、dynamic、またはkinematicへと変更します。

パラメーターは以下の通りです：

* **target** — ボディが変化するレイヤー (`_target`, `""`)
* **type** — ボディタイプ：`"static"`、`"dynamic"`、または`"kinematic"`。

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`の次に`AC.Physics:setBodyType(obj, {{type}})`を実行し、`physicsAction.lua`と`M:setBodyType(obj, type)`によって`obj.bodyType`を割り当てます。

カタログでは `type` を空の文字列として定義しており、レンダラーはそれを**引用符なし**の状態で `setBodyType(obj, {{type}})` と置き換えます。そのため、保存される値は単なる文字列ではなく、引用符を含めた `"static"` のような Lua 式である必要があります。

{{<img src="img/body_type-props.png" width="600">}}
