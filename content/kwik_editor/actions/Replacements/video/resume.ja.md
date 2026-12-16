---
title: 動画の再開
weight: 40
summary: "Resume Videoは、一時停止した位置から動画の再生を再開します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: ec19e6355a661aae
translated_at: "2026-12-16"
---

動画の再開

一時停止した位置から動画の再生を再開します。

パラメーターは以下の通りです：

* **target** — `_target` (`""`) によって指定されたビデオ

動作の仕組みについて説明します。コマンド名と実際の呼び出しが一致していないため、ここは注意が必要です。レンダラーは `obj = UI.videos["{{target}}"]` を出力した後に `AC.Video:play(obj)` を出力し、`pageX/actionX.lua` には *“the class has no resume; play() resumes”* というコメントが添えられています。カタログにはコマンドは `video.resume` と記載されていますが、実装には `M:resume` が存在せず、実際に再生を継続するのは `play` です。

{{<img src="img/resume-props.png" width="600">}}
