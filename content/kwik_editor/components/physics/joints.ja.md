---
title: "Joints"
chapter: true
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a78f013f6da28e2e
translated_at: "2026-12-16"
---


## joints

https://docs.coronalabs.com/guide/physics/physicsJoints/index.html


### pivot

bodyA
  - bounce = 1 - density = 1 - friction = 1 - gravityScale = 1 - **isSensor = true** - radius = 0 --0を指定すると、circleが選択されている場合にオブジェクトの幅の半分を使用します - shape ="rectangle", -- "circle", -- rectangle, path - **type = "static"** -- kinematic, static, dynamic

    {{<img src="./img/2025-01-01-10-00-02.png" width="1080" class="popup-image">}}

bodyB
  - bounce = 1 - density = 1 - friction = 1 - gravityScale = 1 - **isSensor = false** - radius = 0, --0を指定すると、circleが選択されている場合にオブジェクトの幅の半分を使用します - shape ="rectangle", -- "circle", -- rectangle, path - **type = "dynamic"**, -- kinematic, static, dynamic

    {{<img src="./img/2025-01-01-10-00-31.png" width="400" class="popup-image">}}

joint A B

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

{{<img src="./img/2025-01-01-10-01-00.png" width="1600" class="popup-image">}}


## Handoff: Physics Joint Anchors と Scale の違い (App/physics)

## 確認された結果

- `Solar2D/main.lua` には現在 `env.props.scale = 1` があります。
- これを `2` に変更すると、ジョイントファイル内の `kwikGlobal.scale` ベースのアンカー式によって、幅と高さのオフセットが2倍になります。
- 楕円または円形のオブジェクトは、中心を基準としたジョイントアンカーに `anchorX, anchorY = 0.5, 0.5` を使用する必要があります。
- ジョイントアンカーが `width/2` と `height/2`（またはそのスケーリング後の値）を追加している限り、`anchorX, anchorY = 0, 0` の長方形オブジェクトは問題ありません。

---

## Scale=2 がジョイントアンカーの座標に与える影響

以下の方法で、左上アンカーから中心を計算するジョイントの場合：

```lua
obj.x + obj.width * kwikGlobal.scale * 0.5
obj.y + obj.height * kwikGlobal.scale * 0.5
```

`env.props.scale`を1から2に変更すると、ローカルオフセット項が2倍になります。

- scale=1: `obj.x + obj.width * 0.5`
- scale=2: `obj.x + obj.width * 1.0`

スケールを大きくすると、アンカーポイントが左上のアンカーから遠ざかるようになります。

中心にオブジェクトを直接配置する（`anchor=0.5,0.5`）および `anchor_x = ellipse.x` を使用するジョイントの場合、計算式にスケールは明示されません。

---

## ジョイントアンカーレポート（`App/physics/components/*/joints` 内のすべてのジョイントファイル）

| 結合ファイル | Type | `physics.newJoint`に渡されたアンカーポイント | Uses `kwikGlobal.scale` |
|---|---|---|---|
| `components/distance/joints/rect_0_rect_1_distance.lua` | distance | `anchorA=(rect_0.x + rect_0.width*kwikGlobal.scale*0.5, rect_0.y + rect_0.height*kwikGlobal.scale*0.5)`, `anchorB=(rect_1.x + rect_1.width*kwikGlobal.scale*0.5, rect_1.y + rect_1.height*kwikGlobal.scale*0.5)` | Yes |
| `components/friction/joints/rect_0_rect_1_friction.lua` | friction | `anchor=(rect_1.x + rect_1.width*kwikGlobal.scale*0.5, rect_1.y + rect_1.height*kwikGlobal.scale*0.5)` | Yes |
| `components/piston/joints/rect_0_rect_1_piston.lua` | piston | `anchor=(rect_1.x + rect_1.width*kwikGlobal.scale*0.5, rect_1.y + rect_1.height*kwikGlobal.scale*0.5)` | Yes |
| `components/pivot/joints/rect_0_rect_1_pivot.lua` | pivot | `anchor=(rect_0.x + rect_0.width*kwikGlobal.scale*0.5, rect_0.y + rect_0.height*kwikGlobal.scale*0.5)` | Yes |
| `components/pulley/joints/rect_0_rect_1_pulley.lua` | pulley | `groundA=(rect_0.x + rect_0.width*kwikGlobal.scale*0.5, rect_0.y + rect_0.height*kwikGlobal.scale*0.5 - 100)`, `groundB=(rect_1.x + rect_1.width*kwikGlobal.scale*0.5, rect_0.y + rect_0.height*kwikGlobal.scale*0.5 - 100)`, `bodyA=(rect_0.x + rect_0.width*kwikGlobal.scale*0.5, rect_0.y + rect_0.height*kwikGlobal.scale*0.5)`, `bodyB=(rect_1.x + rect_1.width*kwikGlobal.scale*0.5, rect_1.y + rect_1.height*kwikGlobal.scale*0.5)` | Yes |
| `components/rope/joints/rect_0_rect_1_rope.lua` | rope | `offsetA=(25*kwikGlobal.scale, 25*kwikGlobal.scale)`, `offsetB=(25*kwikGlobal.scale, 25*kwikGlobal.scale)` | Yes |
| `components/touch/joints/rect_0_touch.lua` | タッチ | `anchor=(rect_0.x + rect_0.width*kwikGlobal.scale*0.5, rect_0.y + rect_0.height*kwikGlobal.scale*0.5)` | Yes |
| `components/weld/joints/rect_0_rect_1_weld.lua` | weld | `anchor=(rect_0.x + rect_0.width*kwikGlobal.scale*0.5, rect_0.y + rect_0.height*kwikGlobal.scale*0.5)` | Yes |
| `components/wheel/joints/rect_0_ellipse_0_wheel.lua` | wheel | `anchor=(ellipse_0.x, ellipse_0.y)` | いいえ |
| `components/wheel/joints/rect_0_ellipse_1_wheel.lua` | wheel | `anchor=(ellipse_1.x, ellipse_1.y)` | いいえ |
| `components/gear/joints/rect_0_gearL_pivot.lua` | pivot | `anchor=(gearL.x, gearL.y)` | いいえ |
| `components/gear/joints/rect_0_gearR_pivot.lua` | pivot | `anchor=(gearR.x, gearR.y)` | いいえ |
| `components/gear/joints/rect_0_rect_1_piston.lua` | piston | `anchor=(rect_1.x + rect_1.width/2, rect_1.y + rect_1.height/2)` | No |
| `components/gear/joints/gearL_gearR_gear.lua` | gear | アンカー座標なし（既存のジョイント `rect_0_gearL_pivot` と `rect_0_gearR_pivot` をリンクします） | No |
| `components/gear/joints/gearR_rect_1_gear.lua` | gear | アンカー座標なし（既存のジョイント `rect_0_gearR_pivot` と `rect_0_rect_1_piston` をリンクします） | No |

---

## 参照オブジェクトのアンカー設定 (Wheel + Gear)

| オブジェクトファイル | Shape | anchorX, anchorY |
|---|---|---|
| `components/wheel/layers/rect_0.lua` | rectangle | `0, 0` |
| `components/wheel/layers/ellipse_0.lua` | 楕円/円 | `0.5, 0.5` |
| `components/wheel/layers/ellipse_1.lua` | 楕円/円 | `0.5, 0.5` |
| `components/gear/layers/rect_0.lua` | rectangle | `0, 0` |
| `components/gear/layers/rect_1.lua` | rectangle | `0, 0` |
| `components/gear/layers/gearL.lua` | 楕円/円 | `0.5, 0.5` |
| `components/gear/layers/gearR.lua` | 楕円/円 | `0.5, 0.5` |

---

## Recommendation

- 楕円や円は `anchorX, anchorY = 0.5, 0.5` に配置することを推奨します。
- 中心を基準としたホイール/ピボットアンカーを使用する場合、円形オブジェクトにおける `anchor=0,0` を回避してください。
- `anchor=0,0`の長方形は有効であり、ジョイントの公式における明示的なセンターオフセットによって、すでに正しく処理されています。
