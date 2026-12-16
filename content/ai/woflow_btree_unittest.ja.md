---
title: ビヘイビアツリー - ユニットテスト
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: aadac17cf6b3f9c5
translated_at: "2026-12-16"
---

- [ ] kwik-project-template をクローン

    ```bash
    git clone https://github.com/Kwik-Dev/kwik5-project-template kwik-project
    ```

- [ ] ユニットテスト用の新しいブックを作成 - unitest - [New Project Manually](introduction/kwik_editor/#new-project-manually)

    ```bash
    kwik book new Solar2D MyTest "animation button"
    ```
  - [ ] ユニットテスト用のブック名を使用して、env.book と env.gotoPage を設定します

    ```
    env.book = "MyTest"
    env.page = "animation"
    ```

- [ ] アニメーションおよびボタンページの behaviorTree モジュールと unitest .tree ファイルを設定

    - [ ] .tree ファイルからアクション、条件、ビューのファイルを生成する

    TODO

    - [ ] cabin_scene.tree や forst_scene.lua といった TheLastSpark のファイルを削除する

    - [ ] GitHub リポジトリを作成する

      kwik5-sample-books/Solar2D/App/TheLastSpark/behaviorTree

       - [ ] サンプルとなる .tree ファイルを使用して、アクション、条件、およびビューのテンプレートを作成します

- [ ] animation.tree

- [ ] button.tree

- [ ] Font Awesomeの画像

アニメーション
- [ ] - からのディスパッチ [ ] ビヘイビアツリー [ ] アニメーションのonCompleteをBtreeの条件（boolean）へ

ボタンのアクション
  - [ ] Btree条件（真偽値）

TODO kwik editor skin 2x ⭐️
  - [ ] レイアウト変更 ×2
    - [ ] バグ：env.scale = 0.5 のときにシェイプがスケールされません - [ ] フォント
    - [ ] アニメーションおよびテキスト置換機能付きボタン
