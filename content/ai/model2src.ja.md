---
title: モデルからソースコードへ
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5f79f77363d27643
translated_at: "2026-12-16"
---

例えば、frest_scene.model.md には、Game/Variables、Player Choices、Scene Flow/Event sequence といったセクションが含まれています。timer、variable、button、animation、audio といった [Kwik components](../kwik_editor/components) は、audio.play、audio.pause、edit variable、if condition などの [kwik actions](../kwik_editor/actions) によって制御されます。



- kwik5-sample-books/Solar2D/App/TheLastSpark/spec/forest_scene.model.md

    ```
    # Forest Scene - Technical Model
    ...
    ...

    ## Game Flags/Variables
    ### hasLuminSeed
    - **Type**: Boolean
    - **Initial**: `false` (set when player takes or sees the seed)
    - **Usage**: Tracks whether Elara has the Lumin Seed
    ...
    ...
    ## Player Choices (Confrontation)
    ### Choice 1: "Fight it!"
    - **Action**: Engage the wolf in combat (resolve in fight encounter)
    - **Next Scene**: `fight_wolf_scene.lua`

    ### Choice 2: "Try to calm it."
    - **Action**: Attempt non-violent interaction (use Lumin Seed / calm mechanic)
    - **Next Scene**: `calm_wolf_scene.lua`
    ...
    ...
    ## Scene Flow / Event Sequence
    1. **Cabin Interior** → Start with dusty cabin interior narration and ambience
    2. **Show Lumin Seed** → Reveal the Lumin Seed on screen (visual pulse)
    3. **Show Elara** → Bring Elara onto screen
    4. **Ambient SFX** → Play rustling and start gentle wind loop
    5. **VO (Elara)** → Play `vo_elara_01` with narration text
    6. **Transition** → Change scene background to forest (`bg_forest`)
    7. **Footsteps** → Start footsteps SFX (loop) to imply movement
    8. **Caw** → Play distant crow to punctuate silence
    9. **Narration** → Display: "The forest is unnervingly quiet. No birdsong, no rustle of creatures."
    10. **Growl** → Play growl SFX
    11. **Show Wolf** → Wolf appears (set `wolfAggro = true`)
    12. **Music Tension** → Play tension music (`tension`) and mark as playing
    13. **Elara Emotion** → Set Elara state to `scared`
    14. **VO (Elara)** → Play `vo_elara_02` ("Oh no.")
    15. **Choice** → Present player with three options
    ```

- [ ] 変数
    -  ゲームのグローバルデータ
- [ ] アクション - [ ] ページへ移動 - [ ] 表示/非表示 - [ ] 変数を編集
- [ ] ボタン - [ ] アクションにイベントをディスパッチ

## ビヘイビアツリー

AIを活用したワークフローでは、シーンのフローは [forestScene,lua](workflow_example/#scenesforestscenelua) で実装されています。ここではフローを順次処理していますが、Behavior Treeを使用することで、より高度な実装を行うことが可能です。

```
can you create a behavipr tree from cabin scene model md? Use the syntax of https://github.com/0xabad/behavior_tree/
save it as cabin_scene.tree
```

[Spec6 behavior tree](../../dev/ai/#spec6-behavior-tree)


