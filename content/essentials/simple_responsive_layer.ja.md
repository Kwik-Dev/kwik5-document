---
title: シンプルなレスポンシブ・レイヤー
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 268721d7afbc307b
translated_at: "2026-12-16"
---

レイヤーのプロパティに `attachToEdge` プロパティがあります


{{<img src="./img/2025-08-09-19-36-08.png" width="1000" class="popup-image">}}

テキストラベル「attachToEdge`」をクリックすると、チェックボックスグループのビューが表示されます。

{{<img src="./img/2025-08-09-19-37-51.png" width="600" class="popup-image">}}


例えば、**Left**にチェックが入っている場合、計算された以下の幅に基づいてレイヤーが変換されます。

```lua
(display.display.safeActualContentWidth -480)/2
```

選択したレイヤーは、このように境界線に固定されます。

各ボタンには、TOPまたはBottom、RightまたはLeftの設定があります。「Top Left」というテキストレイヤーは、TopとLeftの両方が設定されています。

{{<img src="./img/2025-08-09-19-39-42.png" width="600" class="popup-image">}}

iPhone 6

{{<img src="./img/2019-09-10-11-11-15.png" width="400">}}

iPhone Xにはノッチがあります。このノッチはsafeActualContentによって識別されます。

{{<img src="./img/2019-09-10-11-12-08.png" width="400">}}

iPad Pro

{{<img src="./img/2019-09-10-11-12-43.png" width="400">}}

---

「Continue」ボタンを押すとチェックボックスグループのビューが閉じられ、選択された値がattachToEdgeプロパティに設定されます。

{{<img src="./img/2025-08-09-19-40-23.png" width="600" class="popup-image">}}

レイヤーのプロパティを保存します！

---

[Photoshop > Screen Size Orientation]({{% relref "/Photoshop/screen_size_orientation" %}}) を参照してください。異なるデバイスの画面で Solar2D シミュレーターを使用して表示する場合の PSD のキャンバスサイズを確認します。
