---
translation: pending
translation_note: English body; Japanese pending
---

https://console.cloud.google.com/vertex-ai/studio/media

```
Close-up portrait of an Asian fashion model with bob hair, she is wearing a sleeveless A-line summer dress with square neck, medium-width shoulder straps. Fabric is pale yellow with small African violets. Semi formal. She is wearing pearl studs
```

1. prompt
```
Close-up portrait of a Japanese fashion model with bob hair, she is wearing a sleeveless A-line summer dress with square neck, medium-width shoulder straps. Fabric is dark blue with white polkadots . Semi formal. She is wearing  pearl studs
```

  - export
    - upscale x2

      {{<img src="./img/2025-05-10-19-11-47.png" width="600" class="popup-image">}}

1. from history to select it in new prompt

  {{<img src="./img/2025-05-10-19-19-55.png" width="600" class="popup-image">}}

1. inpaint with

  - use the exported image
  - inpaint

    ```
    A beautiful parl necklace
    ```

1. Subject Reference from 1:1 to 9:16

    - Subject- person

    ```
    Long shot photo of a fashion model [1] wearing a midi floral dress in glamour pose.
    ```

    Enhance (Replace prompt)

    ```
    A long shot photo of a fashion model, pos sibly of Southeast Asian descent, with long, dark, slightly wavy hair styled in loose curls, wearing a vibrant midi floral dress. The dress has a fitted bodice and a flowing skirt with a high waist and bold floral patterns in deep reds and blues, against a bright white background. The model is posed in a glamour shot with a graceful, confident stance, one leg slightly bent at the knee. Her expression is radiant with a soft, gentle smile, and her makeup is sophisticated and radiant with highlighters. The scene is bathed in soft, natural light that enhances her features and the intricate details of her dress. The background is a minimalist white space that creates a stark contrast against the vibrant tones of the dress and the fashion model. The overall impression is a photo that is both elegant and captivating.
    ```

    - fashion model to fashion model[1]

1. change color with Subject Reference

    ```
    change the dress color of the fashion model[1] to blue
    ```

    Enhance

    ```
    Change the dress color of the fashion model [1] to a deep shade of blue, replacing the current color with a rich, vibrant blue hue. The model's pose and styling, including the accessories and makeup, remain the same, focusing on this key change to the dress color. Ensure that the blue of the dress is a striking color, contrasting against the existing backdrop and model's skin tone. Keep the image within a high-fashion editorial aesthetic, showcasing the blue dress with style and impact, using photography of high-quality, and high resolution.
    ```

    - blue to pastel blue


1. background

    - Product Background

    ```
    Outdoor setting of a botanical garden with a nature-inspired theme
    ```

    - change portrait to landscape 16:9

1. veo2 in AI studio

    https://aistudio.google.com/generate-video

    ```
    She relaxes her left hand down to be slightly closer to her skirt, then start walking forward gracefully with a smile
    ```


----

Photoshop

1. generative expand

  https://www.adobe.com/products/photoshop/generative-expand.html


  ```
  Long shot photo of a fashion model in glamour pose.
  ```

  {{<img src="./img/2025-05-11-12-36-48.png" width="600" class="popup-image">}}


1. merge the layers in a new psd

  - content aware fill for inpainting to fix parts

  {{<img src="./img/2025-05-11-12-46-00.png" width="600" class="popup-image">}}

1. remove background

1. change background