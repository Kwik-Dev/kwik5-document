---
title: "物理演算ツール"
chapter: true
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 59ac95a042e28325
translated_at: "2026-12-16"
---

クラス

| 名前 | アイコン | 概要 |
|--------------------|-----------------------------------------------------------|------------------------------------------------------------------------------------------------|
| 物理ボディ | <img src="{{< ref-img "./img/icons/phyBodyColor_over.png" >}}" width="48" class="popup-image"> | オブジェクトの物理的特性を定義し、物理エンジンとの相互作用を可能にします。 |
| 物理衝突 | <img src="{{< ref-img "./img/icons/phyCollColor_over.png" >}}" width="48" class="popup-image"> | オブジェクト間の衝突プロパティを設定します。 |
| 物理演算の力 | <img src="{{< ref-img "./img/icons/phyForceColor_over.png" >}}" width="48" class="popup-image"> | オブジェクトに力を加え、その動きや振る舞いに影響を与えます。 |
| 物理ジョイント | <img src="{{< ref-img "./img/icons/phyJointColor_over.png" >}}" width="48" class="popup-image"> | 2つの物理ボディを接続し、それらの間に制約と関係性を構築します。 |
| 物理プロパティ | <img src="{{< ref-img "./img/icons/phyPropColor_over.png" >}}" width="48" class="popup-image"> | グローバルな物理プロパティを変更します。 |

## ジョイント

https://docs.coronalabs.com/guide/physics/physicsJoints/index.html


### ピボット

bodyA
  - bounce = 1 - density = 1 - friction = 1 - gravityScale = 1 - **isSensor = true** - radius = 0 --0を指定すると、circleが選択されている場合にオブジェクトの幅の半分を使用します - shape ="rectangle", -- "circle", -- rectangle, path - **type = "static"** -- kinematic, static, dynamic

bodyB
  - bounce = 1 - density = 1 - friction = 1 - gravityScale = 1 - **isSensor = false** - radius = 0, --0を指定すると、circleが選択されている場合にオブジェクトの幅の半分を使用します - shape ="rectangle", -- "circle", -- rectangle, path - **type = "dynamic"**, -- kinematic, static, dynamic

AとBの結合

    - bodyA = "rect_0"
    - bodyB = "rect_1"
    - type = "pivot", --piston, distance, pulley, + defaultSet
    - anchor_x = rect_0.x + rect_0.width/2
    - anchor_y = rect_0.y + rect_0.height/2
    - isMotorEnabled= true
    - maxMotorTorque = 1000
    - motorForce = 1
    - motorSpeed = 10
    - isLimitEnabled = false
    - rotationX = rect_0.x
    - rotationY = rect_0.y
