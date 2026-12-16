---
title: Making a cat
weight: 30
translation: pending
translation_note: English body; Japanese pending
---

- [ ] search web for cat animation references, or rive tutorials/markets

  -  https://community.rive.app/c/staff-picks/math-is-a-croc

Step

1. rive tutorial layout with framer as template

    > Rive 101 - 8.5 Reflow With Dynamic Components

    timelines
    - portrait
    - landscape

    => export to the two movies or png sequences

1. replace background png for the main svg content: cat with headphone
1. can make the cat face forward? then make it like a robot

  [interactive robot in Rive](https://www.youtube.com/watch?v=r_468Xu6TNA)

```
Fefly an illustration of a cute cat listening music wearing headphones, musical wave, neon theme
```

framer
- https://www.framer.com/academy/

  - [Workshop: Designing fluid layouts in Framer](https://www.framer.com/academy/lessons/framer-fundamentals-designing-fluid-layouts)
  - [Workshop: Creating Breakpoints in Framer](https://www.framer.com/academy/lessons/framer-fundamentals-breakpoints)


rive
- [Bringing Human-Like Animation to Web Development with RIVE and React](https://medium.com/design-bootcamp/bringing-human-like-animation-to-life-with-rive-and-react-2a5de706c544)

  > control back which moves in the opposite direction

  > Firefly_cat3

- cursor as target
- control_front as group
  - constraints > translation
    - strength
    - target as cursor

- state machine > listener
   - hitbox align > pointer move > align cursor

  {{<img src="./img/2025-05-17-18-06-34.png" width="600" class="popup-image">}}

---

## Vending machine UI

### MAIN

{{<img src="./img/2025-05-17-19-31-59.png" width="800" class="popup-image">}}

- Main > Inputs >  Choosescreens

  - ChooseBuyScellenln
  - ChooseFlavor_mainSreen
  - QtyPrice
  - Pulse
  - Minus
  - Get
  - Cancel

  ### Choose screen


  {{<img src="./img/2025-05-17-19-38-42.png" width="800" class="popup-image">}}

  - choose by screen
  - choose flavor main screen

  #### Get Cancel Screen

  {{<img src="./img/2025-05-17-20-07-21.png" width="600" class="popup-image">}}

  - Listener:hit get > enjoy screen on

  #### Enjoy screen

  - Listener:
  {{<img src="./img/2025-05-17-20-00-50.png" width="600" class="popup-image">}}

  {{<img src="./img/2025-05-17-19-46-50.png" width="800" class="popup-image">}}


  #### Game screen

  - Listener: Hit here > Pressed

  {{<img src="./img/2025-05-17-20-14-31.png" width="600" class="popup-image">}}

  - IsTimerOn

  {{<img src="./img/2025-05-17-20-16-17.png" width="600" class="popup-image">}}

  {{<img src="./img/2025-05-17-19-50-49.png" width="800" class="popup-image">}}