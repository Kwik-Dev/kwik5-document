---
title: ブラシの色
weight: 10
summary: "Brush Colorは、キャンバスに描画する際のブラシの色を設定します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 987e544c477bc61d
translated_at: "2026-12-16"
---

ブラシの色

キャンバスの描画色を設定します。

パラメーターは以下の通りです：

* **color** — カタログ内では `NIL`（`pairs()` によって非表示となっている未指定の値）として定義されており、レンダラーはこれを `canvasAction.lua:15` および `M:brushColor(canvas, r, g, b, a)` と一致する `unpack({{color}})` の4つの数値からなる**table**として使用します。

動作の仕組み：テンプレートは `obj = UI.sceneGroup[UI.canvas]` で開き、次に `AC.Canvas:brushColor(obj, unpack({1,1,1,1}))` を呼び出します。注意点が2つあります。まず、キャンバスクラスで登録されていない限り `UI.canvas` は nil になります。次に、nil のキャンバスを渡した `AC.Canvas:*` は、キャッチ可能な Lua エラーを発生させるのではなく、C ブリッジを介して Simulator を終了させます (kwik5-plugin#44)。

{{<img src="img/brush_color-props.png" width="600">}}
