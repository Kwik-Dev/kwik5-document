---
title: "TBI kwik framework repo structure"
chapter: true
weight: 11
translation: pending
translation_note: English body; Japanese pending
---

development for the kwik exporter(UXP), the kwik plugin with kwik editor, web editor

- kwik5-webEditor: react is linked to kwik5-pluing/kwik/server/webEditor

  when kwik5-webEditor is built locally, the built files are committed in kwik5-plugin repo

- kwik5-plugin_build: lua is linked to kwik5-plugin

  the compiled and the tgz file is uploaded to kwik5-base-project

- kwik5-exporter: plugin/kwik needs kwik5-base-project, and kwik5-plugin/esources/tempplate

  the exporter scaffolds a kwik5 project; the **`kwik` CLI** then installs the rest of the modules natively (`kwik install`), fetching from the kwik5-base-project (kwik5-project-template) repository. The old `update_kwik.sh` / `.bat` scripts are retired.

projects

- kwiik5-base-project is the main public repository

  user can get the release from this repository.UXP/kwik-exproter is packed as

  - com.kwiksher.kwik5.exporter_PS.ccx

     > UXP/kwik-exporter folder contains the build files, it can be loaded with Adobe UXP Developer Tools

  Solar2D folder and Photoshop folder contains the book folder

  - Photoshop/book/
     - landscape.psd
     - portrait.psd

  - Solar2D
    - App/book
    - lua_modules

      the modules are installed by the **`kwik` CLI** (`kwik install`) — kwik-plugin as `kwiksher`, plus external lua_modules such as gtween/btween, nanostores etc. The old `update_kwik.sh` / `.bat` scripts are retired.

    - Test/book
    - main.lua etc

- kwik-sample-projects

{{<img src="./img/2026-03-31-19-19-24.png" width="600" class="popup-image">}}

{{<img src="./img/2026-03-31-19-22-20.png" width="600" class="popup-image">}}


