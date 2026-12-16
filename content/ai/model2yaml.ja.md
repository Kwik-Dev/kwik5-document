---
title: モデルからアセットへの生成
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 9f094c5fff5b7be1
translated_at: "2026-12-16"
---

Modelからレイヤーとオーディオ仕様を抽出します

- kwik5-sample-books/Solar2D/App/TheLastSpark/asset_guide_and_yamls.prompt.md

  1. forest_scene_audios.yaml

     ```yaml
     - name: sfx_rustling_cloth.wav
       description: ""
     - name: sfx_wind_gentle.wav
       description: ""
     - name: sfx_footsteps_forest.wav
       description: ""
     - name: sfx_crow_caw_distant.wav
       description: ""
     - name: sfx_wolf_growl_corrupted.wav
       description: ""
     - name: music_Tension_Builds.mp3
       description: "A slow-building, suspenseful track"
     - name: music_Tension_Sting.mp3
       description: "A short, sharp, startling sound"
     ```

  2. forest_scene_layers.yaml

       ```yaml
       - name: bg_cabin_interior
        x: 0
        y: 0
        width: 1280
        height: 720
        color: "#8B7355"
        text: "Cabin Interior Background"
        font_size: 24
        text_color: "#FFFFFF"

      - name: bg_forest
        x: 0
        y: 0
        width: 1280
        height: 720
        color: "#2D5016"
        text: "Forest Background"
        font_size: 24
        text_color: "#FFFFFF"

      # Characters - Elara (Left/center positioning)
      - name: elara_neutral
        x: 320
        y: 110
        width: 300
        height: 500
        color: "#D4A574"
        text: "Elara (Neutral)"
        font_size: 18
        text_color: "#FFFFFF"
        ...
        ...
     ```

    3. forest_scene_asset_guide.md

        ```
        #### 2. Generating Images
         **A. Backgrounds**
         *   **Prompt for `bg_old_cabin_interior.png`:**
             `"interior of an abandoned, small wooden cabin, a dusty sunbeam shines through a broken window, dust motes in the air, highly detailed, painterly style, fantasy, soft lighting, wide-angle shot"`

         *   **Prompt for `bg_forest_path.png`:**
             `"an overgrown forest path, daytime but gloomy, muted colors, eerie and quiet, fantasy, digital painting, cinematic, Unreal Engine 5"`

        ```

## モデルからモックアップファイルへ

以下のスクリプトを使用して、モックアップのオーディオと画像を作成します。これらのモックアップファイルを用意しておくことで、アセット不足によるエラーを防ぐとともに、クリエイターや開発者がファイル名を定義・整理するための明確なリファレンスとして活用できます。バージョンを更新する際は、PSDファイルについては Kwik Exporter 拡張機能を使用して、画像を Solar2D プロジェクトへ書き出すことができます。

- Misc/espeak_ng/create_wav_mp3.py

このスクリプトは、名前とオプションの記述を含むエントリが記載されたYAMLファイルを読み込み、espeak-ngを使用して各エントリの音声ファイル（WAVまたはMP3）を生成します。出力ファイルには、エントリの名前が付けられます。

これは、「sfx rustling cloth」というテキストを音声合成（text to speech）に入力することで、sfx_rustling_cloth.wav が作成されたことを意味します。

> eSpeak ng は TTS です https://github.com/espeak-ng/espeak-ng

  ```sh
  python create_wav_mp3.py forest_scene_audios.yaml
  ```

- Misc/psd_tools/create_layered_psd.py

このスクリプトは、レイヤー（位置、サイズ、色、テキストなど）を記述したYAMLファイルを読み込み、psd-toolsとPillowを使用してレイヤー構造を持つPSDファイルを生成します。また、各レイヤーはPNGとしても保存されます。

  ```sh
  python3 create_layered_psd.py forest_scene_layers forest.psd
  ```

    {{<img src="./img/2025-10-11-21-10-25.png" width="300" class="popup-image">}}

    {{<img src="./img/2025-10-11-21-07-26.png" width="300" class="popup-image">}}

    forest.psd in Photoshop

    {{<img src="./img/2025-10-11-21-08-48.png" width="1000" class="popup-image">}}