---
title: "コンポーネントのコピー＆ペースト"
chapter: true
weight: 1
aliases:
  - "/get_started/copy_paste_component/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 18e1a9e5e3163ae9
translated_at: "2026-12-16"
---

## ページビューでコピー

カバーページを選択してダブルタップ（右クリック）でコンテキストメニューを表示し、コピーします。

{{<img src="/img/2026-12-10-11-59-16.png" width="800"class="popup-image">}}

## コンポーネントビューでコピー

  ### レイヤーをコピー
  
タイトルレイヤーを選択してダブルタップ（右クリック）でコンテキストメニューを表示し、コピーします。

{{<img src="img/2026-12-10-12-00-37.png" width="800">}}

  ### クラスのコピー

{{<img src="img/2026-12-10-12-02-16.png" width="800">}}

  ### アクションのコピー

{{<img src="img/2026-12-10-12-03-13.png" width="800">}}

  ### アクションコマンドのコピー

{{<img src="img/2026-12-10-12-03-47.png" width="800">}}

## コピー＆ペーストの使用方法

1. ページ編集において、ベースとなるページをマスターテンプレート、あるいはアニメーションやボタンのデザインパターンとして参照します。

    Copy a component such as animation(linear spin etc), button, sprite, audio, and action etc from a master or template page to another page.

    reuse a consistent set of layered components across different destinations.

2. リファレンスページからコンポーネントまたはアクションをコピーして、移動先に貼り付けます。

例えば、すべてのコンポーネントタイプの参照用ライブラリとして kwik-sample-books を使用できます。特定のコンポーネントをコピーして別のページに貼り付け、必要に応じてプロパティを調整することが可能です。

3. 1対多

コピーしたコンポーネントは、選択したレイヤー（例：physics bodyやレイヤープロパティのinfinity scrollなど）に適用されます。

4. 多対多 - レイヤー内で分類

    You can select multiple components (classes) in a layer. For example, if a layer contains "linear", "button", and "sprite", you can paste those components into the selected layers of the destination page.

5. アクション、オーディオ、変数、タイマー、グループ、ジョイントを複数選択

グループやジョイントの場合、デスティネーションにはその構成コンポーネントと同じレイヤーが含まれている必要があります。

6. 別のブックからコンポーネントをコピーします

7. ページ全体をコピー

    this includes all the components and actions in the page

8. ユーティリティ copy_layer_class.command/bat

    layer's components are copied

     ```
     copy_layer_class.command srcbook:srcpage:srclayer dstbook:dstpage:dstlayer
     ```


### 仕様

- 出力先に同じコンポーネントが既に存在する場合、上書きされます。

- 複数のレイヤーから複数のコンポーネントをコピーする場合、名前が一致するレイヤーのみが対象となります。レイヤー名と一致しないコンポーネントは無視されます。貼り付ける際は、layerTableからレイヤーを選択する必要はなく、ページを選択するだけで構いません。

- レイヤーそのものはコピーされません。コピーできるのは、レイヤーのプロパティまたはクラス（コンポーネント）のみです。

例えば、あるレイヤーに linear、button、sprite の各クラスが含まれている場合、それらのクラスは別のレイヤーへとコピー＆ペーストされます。

- オーディオ、変数、タイマー、およびアクションの複数コピーに対応しています。

オーディオまたはタイマーコンポーネントに onComplete アクションが設定されている場合は、そのアクションをコピーするか、既存の onComplete アクションを必ず割り当ててください。

- ページをコピーすると、そのすべてのコンポーネントが複製され、末尾に `_copied` が付いた新しいページ名が作成されます。例えば、`page1` は `page1_copied` となり、その後で名前を変更することも可能です。

- アクションをコピーすると、そのアクションに含まれるすべてのコマンドも一緒にコピーされます。

- アクション内のアクションコマンドのコピーが可能です。

    Edit an action to show the action command table, and right-click an action command to show the button context menu of copy/paste

> 実装に関する注意事項
  >
> - アクションコマンドのコンテキストメニューは、選択された行に対してのみ表示されます (`isSelected == true`)。コマンド行をシングルクリックした際に、右クリックの前に選択状態と `UI.editor.selections` を設定する必要があります。 - アクションコマンドのペースト処理のブランチでは、`actoinCommand` ではなく `actionCommand` のクラス名を使用する必要があります。 - コピー/ペーストが意図した挿入位置を対象にできるように、コンテキストメニューのディスパッチには選択されたコマンドのインデックスを含める必要があります。


### 例

簡単なデモンストレーションです。page1にある3つのコンポーネントの各プロパティを、page2のコンポーネントにコピーします。

> page1のレイヤーを再利用したい場合は、「Import component layer」が便利です。このコピー＆ペースト機能は、コンポーネントのプロパティの値を別のレイヤーにコピーするためのものです。


> アクションを別のページにコピーできますが、コピー先の各ページにおいて、アクション内の各コマンドが有効なレイヤーに紐付いていることを確認してください。例えば、「play animation」を含むアクションを別のページにコピーした場合、コピー先のページにもそのアニメーションを再生するための同名の関数が必要です。コピー先のページで異なるレイヤーのアニメーションを割り当てるには、playAnimation() の引数を変更して調整することも可能です。

1ページ目
  - レイヤーアニメーション 1A - アクション 1B - レイヤーボタン 1C

1. レイヤー 1A のアニメーションを作成します
    1. レイヤーを選択してください
    1. Animationアイコンをクリック > linear
    1. アニメーション用プロップス

        -  アクションの完了を待機しています

1. アクションを作成 -- 1B
    1. アクションアイコンをクリック
    1. アニメーションコマンドを選択
        - アニメーション 1A を再生

1. ボタンを作成 -- 1C
    1. レイヤーを選択してください
    1. クリック操作 > ボタン
        - タップしてBをディスパッチ



2ページ目

- レイヤー 2A
- (action 2B)
- レイヤー 2C

1. 1ページのレイヤーアニメーション 1A をコピーして、レイヤー 2A に貼り付けます

1. 1ページの操作1Bをコピーして、2ページに貼り付けます

1. page1にあるレイヤーボタン 1C をコピーして、layer 2C に貼り付けてください。


```mermaid

graph TB

subgraph page1

animation ---|with wait|layer1A
subgraph action1B
  playAnimation
end

playAnimation -.-> animation

button --- layer1C

button -. dispatch tap .-> action1B

end



```

```mermaid

graph LR

subgraph page1
action1B
animation
button
end

subgraph page2
layer2A
action2B
layer2C
end

style action2B fill:#bbf,stroke:#fff,stroke-width:2px,color:#fff,stroke-dasharray: 5 5

animation -.copy & paste to layer2A .-> layer2A
button -. copy & paste to layer2C .-> layer2C
action1B -. copy & paste to page2, rename it to action2B .-> page2
```

再生アニメーションの引数を手動で変更します

-  page2のaction2B
    -  アニメーションを再生
        -  layer1A-animation <=== layer2A-animation に変更する必要があります


----

ページ間でコンポーネントをコピー＆ペーストできます

- オーディオ
- グループ
- タイマー
- 変数
- アクション

- プロパティ - レイヤー - レイヤーのクラス
    - animations
    - interactions
    - replacements
    - physics

  - ページ

----

### アイデア：storybook（UIカタログ）

Please provide the text you would like me to translate.

- Storybookのページは、プロジェクトのコンポーネントカタログとして機能します。
- カタログの各ページには、ボタンのスタイル、アニメーションのプリセット、オーディオ設定、アクションのワークフローなどのデザインパターンが保存されます。
- 新しいページを作成する際、ユーザーはStorybookからパターンをコピーして目的のページに貼り付け、コピーしたプロパティを調整します。
- これにより、Storybookはアプリ全体でコンポーネントを一貫して再利用するためのリファレンスライブラリとして活用できます。


> [!TIP] 開発者の方へ：[advanced/import_component/]({{% relref "/advanced/import_component" %}}) をご覧ください
