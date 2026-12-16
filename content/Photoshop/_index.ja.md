---
title: "Photoshop"
chapter: true
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 1f731f172d4b4625
translated_at: "2026-12-16"
---

The rules a `.psd` has to follow before Kwik can read it: which blend modes survive the trip to Solar2D, how files and layers are named, and what canvas the art is composed on.

これらは**オーサリング**に関するルールです。エクスポートや kwik-CLI がファイルを処理する前の、Photoshop 上での作業に適用されます。エクスポート自体の詳細は [Kwik Exporter - UXP]({{% relref "/kwik_exporter" %}}) に、その結果を利用するパイプラインについては [Open-source repositories]({{% relref "/oss" %}}) に記載されています。

| ページ | 解決策 |
| --- | --- |
| [PSDのブレンドモード]({{% relref "/Photoshop/blend_mode" %}}) | Kwikがサポートしているモードです。それ以外の要素を使用する場合は、事前にマージしておく必要があります。そうしないと、SimulatorがPhotoshopとは異なる描画を行ってしまうためです。 |
| [PSDの命名規則]({{% relref "/Photoshop/naming_rule" %}}) | プロジェクト、ファイル、およびレイヤーの命名について |
| [PSD Screen Size Orientation]({{% relref "/Photoshop/screen_size_orientation" %}}) | 横向きと縦向きのキャンバスサイズ、およびそれらを設定する `.atn` アクション |
