---
title: ナビゲーションの表示/非表示
weight: 130
summary: "Show/Hide Navigationは、UI要素を表示させずにページを表示したい場合に、ブックのナビゲーションストリップを表示、非表示、または切り替えます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e460f1f2ab297fac
translated_at: "2026-12-16"
---

ナビゲーションの表示/非表示

UI要素を表示せずに実行したいページに対して、ブックのナビゲーションストリップ（`custom/components/thumbnailNavigation.lua`が生成するページサムネイルの列）を表示、非表示、または切り替えます。

パラメーターは以下の通りです：

| キー | value | 意味 |
|---|---|---|
| `mode` | `""` (default) | **トグル**: 表示 → 非表示、非表示 → 表示 |
| `mode` | `"show"` | 常に表示 |
| `mode` | `"hide"` | 常に非表示 |

単一のボタンで使用する場合は `""` を使用します。一方、前のページの状態に関わらず、ストリップを既知の状態にして終了する必要があるページには `"show"` または `"hide"` を使用してください。

動作の仕組み：`pageAction.lua` `M:showHideNavigation(mode)` が `custom/components/page_navigation.lua` を解決し、**モジュールレベル**の `show()` / `hide()` を呼び出します。そのモジュールは作成した最後のインスタンスを保持し、その `isVisible` をミラーリングします。これにより、アクション（どのページのインスタンスが存在するかを特定できない）と画面上のパネルが常に一致するようになります。そのコンポーネントが含まれていないプロジェクトでも、ページがクラッシュすることはありません。その場合、アクションは `[kwik] page.showHideNavigation: custom/components/page_navigation.lua is missing` を出力して false を返します。

前提条件（見落としやすいものが多いため、ご注意ください）：

1. **パネルが存在している必要があります。** `custom/components/thumbnailNavigation.lua` は `Solar2D/main.lua` のブックの `common.components` リストに含まれている必要があり（テンプレートでは含まれています）、さらにブック名がその `navigationProps` 内で解決される必要があります。現在、テンプレートにはすべてのブックに対してデフォルト値が設定されており、`navigationProps[book] = false` を使用することでこれを無効にできます。
2. **2つではなく、1つのモジュールです。** `thumbnailNavigation` と `pageAction` は同じ `custom.components.page_navigation` を必要とします。`Solar2D/lua_modules` の下にある古い `kNavi` のコピーは別のオブジェクトであるため、表示/非表示の切り替えによってパネルに到達することはできません。
3. **トリガーです。** カタログにはアクションの内容のみが定義されています。レイヤー側で、例えば `kwik layer add navToggle --class button --action onTap=showHideNavigation` のようにディスパッチする必要があります。
4. ストリップのサムネイルは `Solar2D/App/<book>/assets/thumbnails/<scene>.png` で、`App/<book>/index.lua` 内の各シーンにつき1つ用意されています（[Navigation thumbnails]({{% relref "/essentials/navigation_thumbnails" %}}) を参照してください）。

{{<img src="img/show_hide_navigation-props.png" width="600">}}
