---
title: "Kwik Exporter"
chapter: true
weight: 4
---

## Kwik Exporter Panel

This is the main panel for the Kwik Exporter plugin in Photoshop.

{{<img src="./img/2026-10-28-09-45-55.png" width="400" class="popup-image">}}

- Click the book path shows kwikconfig.json for editing, this is useful for changing the order of psd files manually in vscode

  {{<img src="./img/2026-10-28-09-42-59.png"  width="600" class="popup-image">}}

### Settings

{{<img src="./img/2025-07-18-16-03-41.png" width="400" class="popup-image">}}

### Photoshop Files

Each row in the list carries a **thumbnail preview** of the page, so a long book reads as a strip of pages rather than a list of file names. The preview comes from the image Photoshop embeds in the `.psd`; for PSDs written by a script (which embed none), the panel falls back to `<page>/thumbnail.png`, then to the plate under `<page>/art/`. Rows with no preview at all show an empty placeholder.

Previews are read once and cached by `(path, size, mtime)` — a PSD is 20 MB+, and UXP's file read has no byte range, so reading every file on every repaint would stall the panel. After a publish the panel re-reads only what changed.

- **Open**

  Click "Open" to pick a folder containing your PSD files. The demo project includes two sample PSDs. A `kwikconfig.json` file will be created to save your settings.

  {{<img src="./img/2025-07-18-16-05-22.png" width="400" class="popup-image">}}

- **Double-click** a PSD name in the list to open it in Photoshop.

{{<img src="./img/2026-10-27-16-23-33.png" width="800" class="popup-image">}}

For example, the `sample-projects/SingleBook/photoshop` folder contains:

  - landscape.psd
  - portrait.psd
  - kwikconfig.json

    ```json
    {
      "name": "book single",
      "output": "../../Solar2D/src/App/book",
      "pages": [
        {"psd": "portrait.psd", "name": "portrait"}
      ],
      "ignored": [
        {"psd": "landscape.psd", "name": "landscape"}
      ]
    }
    ```

  > `kwikconfig.json` is automatically created in the selected folder to store the list of PSD files and the output path for your Solar2D project.

### `kwik.json` — which folders the panel opens with

`kwikconfig.json` lives *inside* a psd folder and describes that folder. **`kwik.json`** is the other direction: it lives in the panel's own UXP data folder and tells the panel **which** project / psd folder / book to open at startup.

That is what makes the panel scriptable. Without it, the first thing a fresh panel needs is a folder picker click — which no script, agent, or CI job can perform. With it, Photoshop can be started afterwards and the panel lands in a working project on its own.

You never have to write it by hand:

```bash
kwik exporter config write      # this project → every panel data folder found
kwik exporter config            # show the file, and every folder searched
kwik exporter config clear      # forget it
```

```json
{ "version": 1, "updatedAt": "2025-…Z", "root": "/path/to/project",
  "psdFolder": "/path/to/project/photoshop", "book": "book",
  "bookFolder": "/path/to/project/Solar2D/App/book" }
```

Only `root` is required — the panel derives the rest. The panel watches the file every 2 seconds, so a `config write` while Photoshop is already open also takes effect immediately. See the [Photoshop exporter]({{% relref "/kwik_CLI/exporter" %}}) page for the details (`--data-dir`, `--storage`, the version/channel search).

### Solar2D Project > Select Book

A "book" folder is where the exporter plugin saves the images from your Photoshop layers. You can create a new Solar2D project or select an existing one.

{{<img src="./img/2025-07-18-16-08-52.png" width="400" class="popup-image">}}

- **Select Book**

  Choose an output folder where your PSD files will be published. This folder must be inside the `App` directory.

  {{<img src="./img/2022-07-23-20-16-18.png" width="300" class="popup-image">}}

### Publish

Selected PSD files will be published to the `App/book` folder.

{{<img src="./img/2025-07-18-16-12-11.png" width="400" class="popup-image">}}

- **"all" checkbox**

  Selects all PSD files in the list.

- **Input text box**

  You can specify which PSD files to publish by their index number. For example:

  ```
  0, 2-3
  ```

- **Publish button**

  An alert will appear.

  {{<img src="./img/2025-07-18-16-13-19.png" width="400" class="popup-image">}}

  The Export Settings dialog will open. Click "Export".

  {{<img src="./img/2025-07-18-16-14-01.png" width="400" class="popup-image">}}

  - **Browse button**

    Make sure the target book folder for the output matches your `App/{book}` directory.

    > The last used output folder may be stored in `kwikconfig.json`.

    ```json
    {
      "name": "book free",
      "output": "../../../Solar2D/App/bookFree",
      "pages": [
        {"psd": "page01.psd", "name": "page01"},
        {"psd": "page02.psd", "name": "page02"}
      ]
    }
    ```

- Kwik will publish images and source code to the output folder. You can find the images in the `assets` folder and the Lua files in the `components` and `commands` folders.

  > TODO: Change `dist` to `src` with the SimpleBook sample.

  {{<img src="./img/2024-04-10-19-09-14.png" width="300" class="popup-image">}}

### Active Document

You can publish images and code from the currently active Photoshop document only.

  {{<img src="./img/2025-07-18-16-16-53.png" width="400" class="popup-image">}}

  - **Validate Names & Opacity**

    Checks for layers that are completely transparent (which can cause export to fail) and ensures layer names only contain letters, numbers, and underscores.

  - **Export Code**
  - **Export Images**
  - **Skip scenes**

    If checked, the scene (page) index tables will not be updated. By default (unchecked), the scenes index is created from the list of PSD files in the Photoshop Files list. Check this if you don't want to update the scenes index.

### Layer Groups

  > TODO: Rename `Kwik4_1280x1920` to `page1`.

You can export images for each layer within a layer group.

  > By default, a layer group is published as a single merged image. To export layers individually, you must select the layer group and use the "Unmerge" feature.

Before using the "Unmerge" button, please select an output folder. It must be under the `App` folder.

  {{<img src="./img/2025-07-18-16-19-23.png" width="400" class="popup-image">}}

Select the layer groups you want to unmerge and click the **Unmerge** button.

  {{<img src="./img/2022-07-25-13-13-44.png" width="300" class="popup-image">}}

To cancel unmerging a layer group, check it in the list and click the **Cancel** button. It will disappear from the list.

  {{<img src="./img/2024-11-30-12-09-37.png" width="400" class="popup-image">}}

When published, the source files and images for each layer in the unmerged group will be exported.

  {{<img src="./img/2022-07-25-13-19-38.png" width="300" class="popup-image">}}

  > TODO: Fix the bug where an unmerged group is not indexed at the right position in `index.lua`.

  ```lua
  local scene = require('controller.scene').new(sceneName, {
      name = "kwik4_1280x1920",
      layers = {
            {  bg={} },
            {  copyright={} },
            {  star={} },
            {  hello={} },
            {  mycircle={} },
            {  myrect={},
            {  GroupA={
                  { SubA = {} },} },
      },
  ```

----
## Settings

The Project Root folder is configured in the Settings tab.

{{<img src="./img/2025-07-18-16-31-00.png" width="400" class="popup-image">}}

- **Select Folder**
- **Show Folder**
- **New Book**

### New Project

 - {project name}
 - {book name}
 - **Create**

    This scaffolds the files and folders for a new Solar2D template project.

    {{<img src="./img/2024-04-30-20-35-55.png" width="400" class="popup-image">}}
 - {project name}
 - {book name}
 - Create

    it scaffolds the files and folders of Solar2D template-project

    {{<img src="./img/2024-04-30-20-35-55.png" width="400" class="popup-image">}}

----

## Tips

>[!TIP]press shift key
>it only exports one single layer selected while **Export images** in Active Document

>[!TIP]hyphen
>layer names with starting "-" (hyphen) are ignored when exporting code & images

### History

The history panel shows the recent photoshop folder.

double click it to change it.  The list of photoshop files are updated in the main panel

{{<img src="./img/2025-07-18-16-56-08.png" width="600" class="popup-image">}}