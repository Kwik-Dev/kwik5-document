---
title: "Kwik Exporter"
chapter: true
weight: 2
---

Step1 and Step2 are described in [the chapter top page](../introduction/index)

- Step 1 – Install the Photoshop UXP Plugin (.ccx)
- Step 2 – Using the Kwik Exporter in Photoshop

### Menu

1. Go to the Menu tab – Photoshop Files

    - Use the "Open" button to select the folder containing your `.psd` files.

      {{<img src="./img/2026-10-27-16-30-07.png" width="600" class="popup-image">}}

    - Click a PSD file name to open it.

      {{<img src="./img/2026-10-27-16-30-49.png" width="600" class="popup-image">}}

    - Guide Layouts are created by Kwik_ATN actions, but you can use your own.

      {{<img src="./img/2025-03-23-16-29-02.png" width="300" class="popup-image">}}

    - Settings Tab > Tools

      Safe area guidelines are also available.

      {{<img src="./img/2025-07-14-13-04-39.png" width="600" class="popup-image">}}

2. Solar2D Project

    Select the `App/{book}` folder where the Kwik exporter will create images and Lua files.

    {{<img src="./img/2025-07-14-13-12-09.png" width="600" class="popup-image">}}

### Publishing

1. Select the PSD files you want to publish. You can use the **all** checkbox, then click the "Publish" button. By default, only checked files will be published.

  {{<img src="./img/2026-10-27-16-31-53.png" width="400" class="popup-image">}}
  
  1. Publish dialog

        {{<img src="./img/2025-03-23-16-34-23.png" width="400" class="popup-image">}}

      Due to a known Photoshop UXP bug, you should check that image export works before using scripts to automate export. If it doesn't work, restart Photoshop.

      To check, just try exporting a PNG manually:

      - Select a layer, right-click, and choose "Quick Export as PNG". Once this works, you don't need to repeat the check.

        {{<img src="./img/2025-03-23-16-38-23.png" width="400" class="popup-image">}}

      If export works, select "Publish" again and click **Continue** to publish the selected PSD files.

      Make sure to check the publish options and the App/book folder path.

      {{<img src="./img/2025-03-23-16-42-02.png" width="400" class="popup-image">}}

      The Kwik exporter processes the PSD files and layers, and shows a dialog when finished.

      {{<img src="./img/2025-03-23-16-47-50.png" width="300" class="popup-image">}}

 1. Load Simulator

    You can open the Solar2D simulator with the **Load Simulator** button.

    {{<img src="./img/2025-07-14-13-18-08.png" width="600" class="popup-image">}}

    When prompted for permission, select "Allow".

    {{<img src="./img/2025-03-23-20-29-59.png" width="400" class="popup-image">}}

    #### Windows

      The root folder opens in File Explorer; open a terminal there and run
      **`kwik run`** to launch the Solar2D simulator.

      ```bat
      kwik run
      ```

      > On Windows, the Kwik exporter (UXP extension) cannot open Solar2D.exe automatically.

      {{<img src="./img/2025-07-17-16-22-04.png" width="600" class="popup-image">}}

    When the Solar2D Simulator opens, use Window > View As to change the skin to Kwik Editor Landscape or Portrait.

    {{<img src="./img/2025-03-23-20-47-38.png" width="600" class="popup-image">}}

---

 ### Active Document

{{<img src="./img/2025-07-14-13-19-35.png" width="600" class="popup-image">}}

  - **Validate Name & Opacity**

    Japanese katakana is converted to alphabet.

    Opacity zero is adjusted because Photoshop does not export transparent layers as PNG.

  - **Export Code**

    Only exports Lua files.

  - **Skip scenes:** Useful if you open a PSD file not in the list of Photoshop files.

      If unchecked, the scenes (pages) index is always updated with the list of Photoshop files (default behavior).

  - **Export Images**

    - (Optional) Hold the Shift key

      Only exports the single selected layer when using **Export images** in Active Document.

    - Layer names starting with "-" (hyphen) are ignored when exporting code & images.

 ### Layer Groups

{{<img src="./img/2025-07-14-13-20-09.png" width="600" class="popup-image">}}

  - **Unmerge**

    Select a layer group in the Layer panel to export each child layer individually.

  - **Cancel**

    Cancel Unmerge.

  - **Refresh**

    If there is a subfolder with the same name as the layer group in App/book/assets/images/page, Unmerge is triggered. You can manually create subfolders and use the Refresh button.

---