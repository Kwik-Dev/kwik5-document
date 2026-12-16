---
title: 読み上げ機能
weight: 80
summary: "このコマンドは現在のカタログには**含まれていません**：`M.commands.audio` には `readToMe` (`resources/template/commands/model.lua`) がなく、レンダラーの `audio` ブランチにはセクションが..."
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 9e06b8cf3863829f
translated_at: "2026-12-16"
---

このコマンドは現在のカタログには**含まれていません**：`M.commands.audio` には `readToMe` (`resources/template/commands/model.lua`) がなく、レンダラーの `audio` ブランチにもそのセクションが存在しません。このページは古いマニュアルに記載されていたため残されていますが、コマンドが返されない限り、廃止されたものとして扱ってください (kwik5-plugin#49)。

読み上げ機能

このアクションにより、「読み上げ」機能（有効にすると、そのページのナレーション音声を再生します）のオン/オフの切り替えと、ページへの移動を行います。

パラメーターは以下の通りです：

* 「読み上げ機能」を有効にする：有効にすると、各ページのナレーション音声が再生されます。

* 次のページへ自動移動：最初のトランジションを即座に開始し、次のページへ進みます。

{{<img src="img/snapshot 0025.jpg" width="300">}}
