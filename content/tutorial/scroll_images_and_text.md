---
title: Scroll Images And Text
weight: 30
---


Learn how to use features: Scroll and Text replacements. You can find a sample page in interaction > scroll page

{{<img src="./img/2025-02-03-21-24-14.png" width="1600" class="popup-image">}}

## Scroll Images

1. Create a group

   Create a new group in the editor.  rect1, rect2 and rect3 into a new group. Select the three rectangles in the layer table, then click create group from project and pages

   {{<img src="./img/2025-02-03-21-27-46.png" width="1000" class="popup-image">}}

   Save it. The name is "group0" (default name automatically assigned)

   {{<img src="./img/2025-02-03-21-29-38.png" width="1000" class="popup-image">}}

     * name: group0

1. Create a scroll widget

   1. select a rect2 layer
   2. interaction > scroll

      {{<img src="./img/icons/intScrollColor_over.png" width="48" class="popup-image">}}

      {{<img src="./img/2025-02-04-16-23-34.png" width="400" class="popup-image">}}

the pink rectangle at the center is the view area of scroll object.
- Select rect2 and then click scroll object from Interactions on kwik panel.

{{<img src="./img/2025-02-04-16-36-10.png" width="1600" class="popup-image">}}

The width and height of rect2, and the position is used to create a scrollWiget.

- Input a group name to **"contents"** field. We have created a group named **"group0", so let's use it.

  > TODO select a group from groupTable for _type:group. For a layer image, _type is **"layer"**

  {{<img src="./img/2025-02-04-16-38-10.png" width="600" class="popup-image">}}

    - target : "rect2",
    - type  : "group",
    - height : (automatically set)
    - width : (automatically set)
    - area     : "layer",

        area: "page" is available if you want to use the entire page instead of a specified rectangle of a layer.

    - contents  : "group0", <===== please set this field
    - hideBackGround : true,
    - horizontalScrollDisabled : false,
    - isActive : "true",
    - positionX : nil,
        scrollToPosition X
    - positionY : nil,
        scrollToPosition Y
    - verticalScrollDisabled : true,


Done. Preview in the simulator

{{<img src="./img/2025-02-04-16-48-07.png" width="1600" class="popup-image">}}


----
## Scroll text

Let's create a scrollable text

{{<img src="./img/2025-02-04-17-20-05.png" width="1600" class="popup-image">}}

1. select **"Article"** layer, and click Replacement > Text Replacement.

     {{<img src="./img/icons/repTextColor_over.png" width="48" class="popup-image">}}

     {{<img src="./img/2025-02-04-17-22-27.png" width="600" class="popup-image">}}


    - Use native system font

    > if not checked, Kwik asks you where your custom font is during publishing.


2. Select Article layer again, and click Interaction > Scroll

  > the text color has been changed because of Text replacement.

   {{<img src="./img/2025-02-09-15-08-19.png" width="1600" class="popup-image">}}

   1. Create a scroll widget

   2. interaction > scroll

      {{<img src="./img/icons/intScrollColor_over.png" width="48" class="popup-image">}}

   3.  _type is **paragraph**
        {{<img src="./img/2025-02-09-15-31-30.png" width="600" class="popup-image">}}

   4. contents as "article"
       {{<img src="./img/2025-02-09-15-32-14.png" width="600" class="popup-image">}}

   5. disable vertical scrolling: **false**

      {{<img src="./img/2025-02-09-16-49-47.png" width="600" class="popup-image">}}

   6. save

       {{<img src="./img/Screenshot_2025-02-09.png" width="600" class="popup-image">}}


Done
