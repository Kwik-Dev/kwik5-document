---
title: "グループ"
chapter: true
weight: 20
translation: machine
translated_model: gemma4:26b-mlx
source_hash: af02a8f6600e1d4f
translated_at: "2026-12-16"
---

ツールバー > グループ

{{<img src="./img/2024-12-05-14-53-42.png" width="400" class="popup-image">}}

アイコン

- 新しいグループ
- ゴミ箱


## 新規/変更

左側のレイヤーテーブルからグループのメンバーを選択します。

- レイヤーテーブル <-> グループメンバーテーブル

左右の矢印ボタンを使用して、レイヤーテーブルとグループメンバーテーブルの間で項目を追加・削除します。

  - アイコンの追加・削除

    <div style="display: flex;justify-content: space-evenly;width:100px">
    {{<img src="./img/2024-12-05-14-56-24.png" width="48" class="popup-image">}}
    {{<img src="./img/2024-12-05-14-56-54.png" width="48" class="popup-image">}}
    </div>

{{<img src="./img/2024-12-05-14-34-15.png" width="1080" class="popup-image">}}


- グループのプロパティ

   - name - alpha - isLuaTable: false

      if true, display.newGroup is not created, a normal lua table is internally created, and you can use it with your external code.

      you can access the group with UI.groups, it can be a displayGroup or a normal lua table which contains the layer names of text string.

      ```
        local myGroup = UI.groups["myGroup"]
      ```

   - 回転 - X軸スケール - Y軸スケール

{{<img src="./img/2024-12-05-14-46-50.png" width="300" class="popup-image">}}

App/book/components/page/groups/myGroup.lua

  ```lua
  local props = {
    name       = "myGroup",
    members   = {
      "GroupA.SubA.Triangle",
      "GroupA.Ellipse",
    },
    properties = {
      alpha = NIL,
      xScale = NIL,
      yScale = NIL,
      rotation = NIL,
      isLuaTable = false
    }
  }

  if props.properteis.isLuaTable then
    UI.groups[props.name] = props.members
  else
    UI.groups[props.name] = display.newGroup()
    ...
  end

  return require("components.kwik.page_group").set(props)
  ```

- グループテーブル

{{<img src="./img/2024-12-05-14-50-54.png" width="300" class="popup-image">}}

App/book/componets/page/index.lua

> グループはレイヤーの後にレンダリングされます。グループの順序を変更するためのGUIは用意されていません。グループのエントリの順序を変更する場合は、VS Codeから手動で行ってください。

  ```lua
  local sceneName = ...
  local model = {
    --name = "",
    components = {
      layers = {
        ...
        ...
      },
      audios = { },
      groups = {
        {myGroup={}}
      },
      timers = {  },
      variables = {  },
      joints    = {  },
      page = {  }
    },
    ...
  ...
  ```

 ## コンテキストメニュー (ToDo)

{{<img src="./img/2024-12-05-15-06-55.png" width="300" class="popup-image">}}

  - 新規作成 - 名前変更 - 編集 - VS Codeで開く - コピー - ペースト - 削除

## アニメーション / インタラクション
すべてのモーション（Linear、Blink、Bounce、Pulse、Rotation、Tremble、Switch、Filter、Path）は、グループに対して適用可能です。

インタラクション：ボタン、ドラッグ、ピンチ、スワイプがグループに対して機能します。

レイヤーの置換（スプライトシートなど）には対応していません
