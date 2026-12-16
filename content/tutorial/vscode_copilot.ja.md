---
title: GitHub Copilot
weight: 40
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 3e8f741a732392a8
translated_at: "2026-12-16"
---

https://www.youtube.com/watch?v=IP_zm1EWiP8

ターミナルから Solar2D シミュレーターを開くには、`main.lua` ファイルが含まれている Solar2D プロジェクトフォルダに移動し、以下のコマンドを実行してください：

{{<img src="./img/2025-02-28-14-25-55.png" width="600" class="popup-image">}}

```
open -a "Corona Simulator" main.lua
```

または、VSCodeの[Run Terminal Command]({{% relref "/tools/vscode" %}}#run-terminal-command)機能を使用することもできます。

Copilotの参照用としてCoronaのサンプルコードを使用するには、`/Applications/Corona/SampleCode`からプロジェクトのワークスペースへシンボリックリンクを作成してください。ターミナルを開き、以下のコマンドを実行します：

```
ln -s /Applications/Corona/SampleCode ../
```

1.  KwikプロジェクトをSolar2Dシミュレーターで実行します。

    In this example, the `balloon` layer in `App/{Book}/components/{PAGE}/ballon_mask.lua` has been replaced with a mask layer in the Kwik editor.

    {{<img src="./img/2025-02-23-12-09-05.png" width="1200" class="popup-image">}}

2.  Kwik editorでレイヤーまたはクラスを右クリックし、コンテキストメニューから「In vscode」を選択します。

    {{<img src="./img/2025-02-28-14-31-13.png" width="400" class="popup-image">}}

3.  ファイルはVSCodeで開かれます。Copilot Editsに追加してください。この場合、`App/replacement/components/mask/layers/balloon_mask.lua`が追加されます。

    {{<img src="./img/2025-02-23-11-52-18.png" width="600" class="popup-image">}}

4.  サンプルファイルをガイドとして使用するには、`CoronaSampleCode`フォルダから`Graphics/Flashlight/main.lua`を開き、それもCopilot Editsに追加してください。

5.  Copilotへのプロンプトを作成してください。以下に簡単な例を示します：

    ```
    modify M:didShow function in ballon_mask.lua to make a obj.group animate randomly
    to new position smoothly, referencing how to move it in main.lua
    ```

    {{<img src="./img/2025-02-23-11-45-47.png" width="1600" class="popup-image">}}

6.  変更を適用して編集を完了します。