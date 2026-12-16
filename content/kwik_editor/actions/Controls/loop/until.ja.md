---
title: Until
weight: 50
summary: "Untilが[Repeat](repeat.md)ループを終了させ、停止のタイミングを決定します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c93a65a240cb74a7
translated_at: "2026-12-16"
---

Until

[Repeat](repeat.md) ループを閉じ、終了のタイミングを決定します。

パラメーターは以下の通りです：

* **condition** — Luaの条件式。`until( {{condition}} )`として置換されます。

動作の仕組み：`pageX/actionX.lua`は`until( {{condition}} )`を出力します。この行単体では有効なLuaコードではないため、ページの「アクションリスト」内で[Repeat](repeat.md)と組み合わせて使用する必要があります。

{{<img src="img/until-props.png" width="600">}}
