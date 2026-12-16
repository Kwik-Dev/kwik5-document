---
title: ボタンの有効化・無効化
weight: 50
summary: "Enable or Disable Buttonは、ボタンの有効/無効を切り替え、オプションで反転させることもできるため、ページ独自のコントロールを制御できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 680f41390bacddb4
translated_at: "2026-12-16"
---

ボタンの有効化/無効化

ボタンのON/OFFを切り替え、オプションで反転させることも可能です。これにより、各ページで独自のコントロールを制御できます。

パラメーターは以下の通りです：

* **target** — ボタンのレイヤー (`_target`, `""`);
* **enable** — `true`. `true`で有効、`false`で無効にします。
* **toggle** — `true`. 現在の状態を固定するのではなく、反転させます。

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`の後に`AC.Button:enableDisableButton(obj, {{enable}}, {{toggle}})`を実行します。`buttonAction.lua`によって`M:enableDisableButton(obj, enable, toggle)`が更新され、ボタンの`enabled`フラグが変更されます。無効化されている場合は、ボタンが暗い状態で再描画されます。

{{<img src="img/enable_disable_button-props.png" width="600">}}
