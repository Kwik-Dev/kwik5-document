---
title: Github Copilot
weight: 40
---

https://www.youtube.com/watch?v=IP_zm1EWiP8

To open the Solar2D simulator from your terminal, navigate to a Solar2D project folder that contains a `main.lua` file and run:

{{<img src="./img/2025-02-28-14-25-55.png" width="600" class="popup-image">}}

```
open -a "Corona Simulator" main.lua
```

Alternatively, use the [Run Terminal Command]({{% relref "/tools/vscode" %}}#run-terminal-command) feature in VSCode.

To use Corona's sample code as a reference for Copilot, create a symbolic link from `/Applications/Corona/SampleCode` to your project's workspace. Open your terminal and run:

```
ln -s /Applications/Corona/SampleCode ../
```

1.  Run your Kwik project in the Solar2D simulator.

    In this example, the `balloon` layer in `App/{Book}/components/{PAGE}/ballon_mask.lua` has been replaced with a mask layer in the Kwik editor.

    {{<img src="./img/2025-02-23-12-09-05.png" width="1200" class="popup-image">}}

2.  In the Kwik editor, right-click a layer/class and select "In vscode" from the context menu.

    {{<img src="./img/2025-02-28-14-31-13.png" width="400" class="popup-image">}}

3.  The file will open in VSCode. Add it to Copilot Edits. In this case, `App/replacement/components/mask/layers/balloon_mask.lua` is added.

    {{<img src="./img/2025-02-23-11-52-18.png" width="600" class="popup-image">}}

4.  To use a sample file as a guide, open `Graphics/Flashlight/main.lua` from the `CoronaSampleCode` folder and add it to Copilot Edits as well.

5.  Write a prompt for Copilot. Here is a simple example:

    ```
    modify M:didShow function in ballon_mask.lua to make a obj.group animate randomly
    to new position smoothly, referencing how to move it in main.lua
    ```

    {{<img src="./img/2025-02-23-11-45-47.png" width="1600" class="popup-image">}}

6.  Accept the changes to finish editing.