---
title: カウントダウンをリセット
weight: 20
summary: "Reset Countdownを使用すると、カウントダウンを初期値に戻すことができます。これにより、後続のページやリトライ時にも同じタイマーを再度実行することが可能です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 7e604b29b3143fda
translated_at: "2026-12-16"
---

カウントダウンをリセット

カウントダウンを初期値に戻します。これにより、同じタイマーを後のページで再実行したり、リトライ後に再度使用したりすることが可能です。

パラメーターは以下の通りです：

* **target** — カウンターの名前（カタログ内では `_target`、`""`）。カウンター自体は、`UI.timers[<name>__counter]` として登録されているタイマー `create` です。

動作の仕組み：`AC.Countdown:reset(UI, "{{target}}")`では、`countdownAction.lua` `M:reset(UI, target)`を実行するためにカウンター独自のレイヤーモジュール（`…components.<page>.layers.<target>_counter`）が必要となり、そのモジュールに対して`destory` / `create` / `didShow`を呼び出します。カタログとテンプレートは現在`(UI, target)`で一致していますが、以前のバージョンでは代わりにタイマーオブジェクトが渡されていたため、正常に動作しませんでした。

{{<img src="img/reset-props.png" width="600">}}
