---
title: Repeat
weight: 40
summary: "Repeatは、条件の判定を行う前に少なくとも一度はボディを実行する`repeat … until`ループを開始します。これは[While](while.md)との違いです。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 49f3377f4a8dfcc9
translated_at: "2026-12-16"
---

Repeat

条件を判定する前に少なくとも一度はボディを実行する `repeat … until` ループを開きます。これは [While](while.md) とは異なります。

パラメーターは以下の通りです：

* カタログには `loop._repeat` に対するキーが定義されていません。この条件は、終了時の [Until](until.md) に属しています。

動作の仕組み：レンダラー（`pageX/actionX.lua`、ブランチ `loop._repeat`）が生の `repeat` を出力し、それに対応する `until( … )` は、同じアクションリスト内の [Until](until.md) コマンドから取得されます。

{{<img src="img/repeat-props.png" width="600">}}
