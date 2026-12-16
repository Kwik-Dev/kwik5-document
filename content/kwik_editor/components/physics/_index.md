---
title: "Physics Tool"
chapter: true
weight: 4
---

Classes

| Name               | Icon                                                      | Description                                                                                    |
|--------------------|-----------------------------------------------------------|------------------------------------------------------------------------------------------------|
| Physics Body       | <img src="{{< ref-img "./img/icons/phyBodyColor_over.png" >}}" width="48" class="popup-image">  | Defines the physical properties of an object, enabling it to interact with the physics engine. |
| Physics Collision  | <img src="{{< ref-img "./img/icons/phyCollColor_over.png" >}}" width="48" class="popup-image">  | Sets up collision properties between objects.                                                  |
| Physics Force      | <img src="{{< ref-img "./img/icons/phyForceColor_over.png" >}}" width="48" class="popup-image"> | Applies forces to objects, influencing their movement and behavior.                            |
| Physics Joint      | <img src="{{< ref-img "./img/icons/phyJointColor_over.png" >}}" width="48" class="popup-image"> | Connects two physics bodies together, creating constraints and relationships between them.     |
| Physics Properties | <img src="{{< ref-img "./img/icons/phyPropColor_over.png" >}}" width="48" class="popup-image">  | Modifies global physics properties.                                                            |

## joints

https://docs.coronalabs.com/guide/physics/physicsJoints/index.html


### pivot

bodyA
  - bounce = 1
  - density = 1
  - friction = 1
  - gravityScale = 1
  - **isSensor = true**
  - radius = 0 --0 means use object width/2 if circle is selected
  - shape   ="rectangle", -- "circle", -- rectangle,  path
  - **type = "static"** -- kinematic, static, dynamic

bodyB
  - bounce = 1
  - density = 1
  - friction = 1
  - gravityScale = 1
  - **isSensor = false**
  - radius = 0, --0 means use object width/2 if circle is selected
  - shape   ="rectangle", -- "circle", -- rectangle,  path
  - **type = "dynamic"**, -- kinematic, static, dynamic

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
