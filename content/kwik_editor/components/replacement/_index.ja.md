---
title: "置換ツール"
chapter: true
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 8386fc1e5be49a96
translated_at: "2026-12-16"
---

クラス
| アイコン | 名前 | アセット | アイコン | 名前 | アセット |
|--------------------------------------------------------------|-------------|------------------|----------------------------------------------------------|--------|--------------------|
| <img src="{{< ref-img "img/icons/repCounterColor_over.png" >}}" width="48" class="popup-image"> | カウンター |  | <img src="{{< ref-img "img/icons/repSpriteColor_over.png" >}}" width="48" class="popup-image"> | スプライト | assets/sprites |
| <img src="{{< ref-img "img/icons/repDynColor_over.png" >}}" width="48" class="popup-image"> | DynamicText |  | <img src="{{< ref-img "img/icons/repSyncColor_over.png" >}}" width="48" class="popup-image"> | 同期 | assets/audios/sync |
| <img src="{{< ref-img "img/icons/repInputColor_over.png" >}}" width="48" class="popup-image"> | 入力テキスト |  | <img src="{{< ref-img "img/icons/repTextColor_over.png" >}}" width="48" class="popup-image"> | テキスト |  |
| <img src="{{< ref-img "img/icons/repMapColor_over.png" >}}" width="48" class="popup-image"> | マップ |  | <img src="{{< ref-img "img/icons/repVectorColor_over.png" >}}" width="48" class="popup-image"> | ベクター |  |
| <img src="{{< ref-img "img/icons/repMaskColor_over.png" >}}" width="48" class="popup-image"> | マスク | assets/images | <img src="{{< ref-img "img/icons/repVideoColor_over.png" >}}" width="48" class="popup-image"> | ビデオ | assets/videos |
| <img src="{{< ref-img "img/icons/repMultiplierColor_over.png" >}}" width="48" class="popup-image"> | 倍率 |  | <img src="{{< ref-img "img/icons/repWebColor_over.png" >}}" width="48" class="popup-image"> | Web | assets/wwww |
| <img src="{{< ref-img "img/icons/repParticlesColor_over.png" >}}" width="48" class="popup-image"> | パーティクル | assets/particles |  |  |  |



<img src="{{< ref-img "./img/2025-02-10-11-43-24.png" >}}" width="400" class="popup-image">


## マスク

- [ ] TODO マスク作成時に、マスクオブジェクトにアニメーションが適用されるようにする

  ```lua
  function M:didShow(UI)
    local obj = UI.sceneGroup[self.properties.target]
    timer.performWithDelay(1000, function()
      obj.group.maskScaleX = obj.group.maskScaleX * 1.5
      obj.group.maskScaleY = obj.group.maskScaleY * 1.5
    end, 5)
  end
  ```

ref /Applications/Corona/SampleCode/Graphics/Flashlight/main.lua

