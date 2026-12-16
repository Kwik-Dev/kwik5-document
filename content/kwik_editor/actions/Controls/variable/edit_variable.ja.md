---
title: 変数の編集
weight: 10
summary: "Edit Variableを使用すると、ページ変数を変更し、その変数に紐付けられたすべてのダイナミックテキストを書き換えます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 6751b48a431161de
translated_at: "2026-12-16"
---

変数の編集

ページ変数を変更し、それに関連付けられたすべてのダイナミックテキストを書き換えます。

パラメーターは以下の通りです：

* **target** — 変数名 (`_target`, `""`);
* **value** — `""`。新しい値、または値の型が `function` の場合の関数の本体。
* **value type** — `""`. 値の解釈方法: `function`、`string`、または数値。

動作の仕組み：レンダラーは値の型によって分岐し、`AC.Var:editVar(UI, "{{target}}", function(value) return {{value}} end)`、`AC.Var:editVar(UI, "{{target}}", "{{value}}")`、または数値形式のいずれかのコールを出力します。`variableAction.lua` `M:editVar(UI, name, _value)` は `UI:getVariable(name)` を読み取り、新しい値を適用して `UI.dynamictexts[name]` を更新した後、`UI:setVariable` を呼び出します。

既知の問題：`UI:getVariable(name)` が falsy の場合（ページ上ではなくアプリストアに登録された変数の場合は通常この状態になります）、フォールバックの `require("contoller. Application")` にタイポがあり、`module 'contoller.Application' not found` が発生します (kwik5-plugin#44)。

{{<img src="img/edit_variable-props.png" width="600">}}
