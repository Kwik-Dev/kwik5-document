---
title: A simple responsive layer
weight: 3
---

Layer properties has the `attachToEdge` property


{{<img src="./img/2025-08-09-19-36-08.png" width="1000" class="popup-image">}}

Click the text label: 'attachToEdge` shows the checkbox group view

{{<img src="./img/2025-08-09-19-37-51.png" width="600" class="popup-image">}}


For instance, **Left** is checked, it translates the layer by the following amount of width calculated by

```lua
(display.display.safeActualContentWidth -480)/2
```

the select layer will be stuck to the borders like this

and then each button has set with TOP or Bottom, Right or Left. "Top Left" text layer is set with Top & Left

{{<img src="./img/2025-08-09-19-39-42.png" width="600" class="popup-image">}}

iPhone 6

{{<img src="./img/2019-09-10-11-11-15.png" width="400">}}

iPhone X has a notch. The notch is identified with safeActualContent

{{<img src="./img/2019-09-10-11-12-08.png" width="400">}}

iPad Pro

{{<img src="./img/2019-09-10-11-12-43.png" width="400">}}

---

`Continue' button close the checkbox group view, and it sets the selected value to attachToEdge property

{{<img src="./img/2025-08-09-19-40-23.png" width="600" class="popup-image">}}

Save the layer properties!

---

See  [Photoshop > Screen Size Orientation]({{% relref "/Photoshop/screen_size_orientation" %}}). Review the canvas size of a PSD  to be viewed in Solar2D simulator with different device screens
