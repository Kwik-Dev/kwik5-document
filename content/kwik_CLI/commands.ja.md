---
title: "コマンド"
chapter: true
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a9a36b97b9f5cf80
translated_at: "2026-12-16"
---

```text
kwik new <project-name> [flags]     Create a project from the template
kwik update [path] [flags]          Update modules / skins / exporter (native install)
kwik run [path] [flags]             Launch Solar2D/main.lua in the Simulator
kwik book [flags]                   List the project's books
kwik book new <book> [flags]        Create a book, optionally with its pages
kwik page [<book>] [flags]          List a book's pages
kwik page add [<book>] [<page>…]    Add pages, optionally with layers and classes
kwik layer [<book>] [flags]         List a page's layers
kwik layer add <layer> [flags]      Add a layer (a shape by default) to pages
kwik layer set <layer> [flags]      Update layer or class properties
kwik layer remove <layer> [flags]   Remove a layer, or one of its classes
kwik layer get <layer> [flags]      Show a layer's files (path, size, digest)
kwik layer diff <layer> [flags]     Diff a layer's files against another project
kwik command [list] [<book>]        List a page's action commands
kwik command add <name> [flags]     Add a command to pages
kwik command set <name> [flags]     Edit a command's action list
kwik command remove <name> [flags]  Remove a command again
kwik command diff <name> [flags]    Diff a command's module and model
kwik interact [list] [<book>]       List the layer objects an event can target
kwik interact send <layer> [flags]  Dispatch a synthetic event to the endpoint
kwik interact sequence [flags]      Dispatch an ordered list of events
kwik request <method> <url> [flags] Send one HTTP request and print the response
kwik screenshot [path] [flags]      Save a PNG of the running Simulator's screen
kwik asset [list] [<book>] [flags]  List the files under <book>/assets
kwik asset show [<book>] [flags]    Print model.lua: entries, paths, links
kwik asset check [<book>] [flags]   Report broken links and inconsistencies
kwik asset link <asset> [flags]     Set an asset on a layer (or a page, for audio)
kwik asset unlink <asset> [flags]   Drop a link, and optionally the class reference
kwik asset sync [<book>] [flags]    Reconcile model.lua with the code and the files
kwik asset html [<book>] [flags]    Write <book>/DESIGN-BOOK-ASSET.html: the whole tree
kwik record [path] [flags]          Record the running Simulator to a video file
kwik install [path] [flags]         Install/refresh plugin modules and Simulator skins
kwik font [list|fetch] [flags]      List or fetch the pinned Google fonts
kwik psd [new|check] <config>       Create a layered PSD from a YAML scene spec
kwik icon [list|new|render|check|install]  Icon PSDs + every icon image (SPEC.md §29)
kwik exporter <sub> [flags]         Drive the Photoshop exporter panel (SPEC.md §28)
kwik exporter config [write|clear]  Read/write kwik.json — the panel's startup folders
kwik help [topic]                   Usage, or the action/class syntax reference
kwik doctor [path] [flags]          Diagnose environment and project health
kwik help [command]
```

エイリアス: `init` → `new`, `sim`/`open` → `run`, `book create` → `book new`, `page list` → `page`, `delete` → `remove`, `dispatch`/`mouse` → `interact`, `shot` → `screenshot`, `rec` → `record`, `asset ls`/`use`/`doctor`, `asset page`/`report` → `asset html`.

`kwik asset`、構文ヘルプのトピック、およびユーティリティ（`kwik install` / `font` / `psd`）はすべて**実装済み**です。詳細は[Utilities]({{% relref "/kwik_CLI/utilities" %}})をご参照ください。これらが置き換える`update_kwik.sh` / `.bat`スクリプトは**廃止**されました。`--installer`を渡すと使用エラーとなります。

`[path]`はデフォルトでカレントディレクトリを使用します。また、`kwik`プロジェクトである必要があります。ほとんどのコマンドは`kwik new`（`.kwik/project.json`を含むディレクトリ）によって作成されたプロジェクトを必要とし、それ以外の場合はエラーコード9で終了します。ただし、**`new`、`doctor`、`help`、`request`、`test`、`version`**は例外です。

## フラグ

```text
new     --dir <path>   --branch <ref>   --template <url>   --git <reinit|keep|none>
        --no-modules   --no-exporter    --force            --dry-run   --json
update  --exporter     --dry-run
run     --solar2d <path>   --console   --follow   --log-file <path>
        --editor   --scale <1x|2x>   --skin <name>   --singleton
        --refresh <on|off>   --open-log   --no-activate
doctor  --solar2d <path>   --offline
book    --project <path>   --json
book new  --pages <a,b>   --layer <f>   --src <f>   --class <a,b>   --no-layer
          --replace <from>=<to>   --no-replace   --force   --force-index
          --select   --dry-run   --json   --project <path>
page    --project <path>
page add  --pages <a,b>   --layer <f>   --src <f>   --class <a,b>   --no-layer
          --replace <from>=<to>   --no-replace   --force   --force-index
          --select   --dry-run   --json   --project <path>
layer   --project <path>
layer add  --book <book>   --pages <a,b>
           --shape new_rectangle|new_ellipse|new_text   --image   --type png|jpg
           --dummy-size ss|s|m|l|ll|<WxH>   --dummy-color <name|#rrggbb>   --no-dummy
           --class c1,c2   --layer <file>[@<class>,…]   --replace <from>=<to>   --no-replace
           --force   --dry-run   --json   --project <path>
layer set  <layer> key=value…   --pages <a,b>   --class <name>   --unset <key>
           --props-file <path>   --dry-run   --json   --project <path>
layer remove  <layer>   --pages <a,b>   --class <name>   --images
              --dry-run   --json   --project <path>
layer get  <layer>   --book <book>   --pages <a,b>   --class <name>   --content
           --json   --project <path>
layer diff  <layer>   --book <book>   --pages <a,b>   --against <project>
            --json   --project <path>
command [list]   --book <book>   --pages <a,b>   --dry-run   --json   --project <path>
command add/set  --book <book>   --pages <a,b>
                 --from <file.lua>   --actions <json>   --actions-file <path>   --empty
                 --force   --dry-run   --json   --project <path>
command remove   --book <book>   --pages <a,b>   --dry-run   --json   --project <path>
command diff <name>   --against <project>   --pages <a,b>   --json   --project <path>
interact list   --book <book>   --page <page>   --json   --project <path>
interact send   <layer>   --channel <c>   --book <book>   --page <page>   --class <name>
                --table <t>   --num-taps N   --phase <p>   --x N --y N
                --delta-x N --delta-y N   --direction <d>   --id N   --no-target
                --settle-ms N   --url <base>   --path <route>   --timeout <s>
                --expect-events   --expect-no-events   --dry-run   --json   --project <path>
interact sequence  --file <events.json> | --events '<json>'   --url <base>   --dry-run   --json
request <method> <url>   --json-body <json>   --body <text>   --file <path>
                         --header <name:value>   --timeout <s>   --fail   --json
screenshot [path]   --book <book>   --page <page>   --out <file>   --url <base>
                    --timeout <s>   --json
bookserver pack [<book>…]   --server <dir>   --json   --project <path>
script list   --json
script which <name>   --script <path>   --json
script run [--project <dir>]   --script <path>   --dry-run   --json   <name> [args…]
script diff <name>   --script <path>   --json
asset     [<book>] [<folder>]   --page <p>   --linked   --orphans   --json   --project <path>
asset show [<book>] [<folder>]   --json   --project <path>
asset check [<book>]   --json   --project <path>
asset link <asset> [<layer>]   --class <c>   --book <b>   --pages <a,b>   --page <p>
           --type <short|long|sync>   --copy   --no-attach   --force   --dry-run   --json
asset unlink <asset> [<layer>]   --class <c>   --book <b>   --pages <a,b>   --page <p>
           --force   --dry-run   --json   --project <path>
asset sync [<book>]   --prune   --dry-run   --json   --project <path>
asset html [<book>]   --out <file>   --no-durations   --json   --project <path>
record    [path]   --out <file>   --url <base>   --book <b>   --page <p>
          --fps <n>   --seconds <s> | --frames <n>   --keep-frames   --timeout <s>
          --force   --stop   --json   --project <path>
install   [path]   --tag <tag>   --plugin <file.tgz>   --no-modules   --no-skins
          --yes   --force   --dry-run   --json   --project <path>
font      [list]   --json
font fetch   --font <name>   --target <dir>   --force   --dry-run   --json
psd       <config.yaml>   --out <scene.psd>   --layers-dir <dir>   --size WxH
          --script <path>   --dry-run   --json
psd check <config.yaml>   --json
icon      [list]   --json
icon new  <source>   --out <dir>   --target <t>[,…]   --fit contain|cover|stretch|none
          --padding <pct>   --background <#rrggbb|none|<image>>   --mask none|rounded|squircle|circle
          --radius <pct>   --foreground <image>   --splash <image>   --splash-scale <pct>
          --adaptive-background color|image   --ios-opaque|--no-ios-opaque
          --no-psd|--psd-only   --force   --dry-run   --json
icon render <dir|psd>   --out <dir>   --force   --dry-run   --json
icon check  <dir>   --json
icon install <dir>   --project <path>   --force   --dry-run   --json
exporter  status   --path <Photoshop.app>   --json
          verbs|ping|result    --wait <s>   --json
          run <verb>   --arg k=v | --arg k:=<json>   --wait <s>   --dry-run   --json
          export <page>…   --images   --code   --thumbnails   --all   --wait <s>
          publish   --images   --code   --thumbnails   --wait <s>
          code   --skip-scenes   --wait <s>
          images   --selection-only   --wait <s>
          open <folder>   history
          project open|show|new   book select|new   (the panel's own menus)
          launch   --path <Photoshop.app>
          serve   --port <n>   --json
          config   config write --book <b> --psd <path> --root <path>   config clear
                   --data-dir <PluginData> | --storage <UXP/PluginsStorage>   --json
help      `commands`, `command <class.verb>`, `classes`, `class <name>` (bare = usage)
version --json
```

## シミュレーターの場所を確認する

順序に従って：

1. `--solar2d <path>`
2. `KWIK_SOLAR2D_PATH`
3. マニフェストに記録されたパス
4. プラットフォームのデフォルト設定（macOSでは `/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator`、Windowsでは CLI が WSL 上で動作するため `Corona Simulator.exe` を指定する必要があります — [Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}) を参照）

検索対象が見つからなかった場合、`doctor` は検索したすべての候補を出力します。

マニフェストに記録されるのは、**デフォルトの探索**によって見つかったパスのみです。`--solar2d` および環境変数は実行ごとの選択事項であり、プロジェクトのデフォルトとして設定すべきではありません。

## まだ実装されていません

| コマンド | 状態 |
|---|---|
| `kwik page remove <page>…` — ページを削除 | 仕様には含まれていますが、未実装です |
| `kwik book remove <book>` — ブック全体を削除 | 仕様には含まれていますが、未実装です |
| `kwik book\|page\|layer rename` — リネームおよびリファラーの更新 | 仕様には含まれていますが、未実装です |

`kwik layer` (`list`, `add`, `set`, `remove`) が**実装されました** — 詳細は [Adding a layer]({{% relref "/kwik_CLI/layer_add" %}})、[Layer properties]({{% relref "/kwik_CLI/props" %}})、[Removing things]({{% relref "/kwik_CLI/remove" %}}) をご覧ください。

また、以下の項目も不足しています：`doctor` / `update` 用の `--json`、`--yes`（プロンプトはまだ存在しません）、`update` 用の `--force` / `--no-skins`、および Windows での実行時に回避策が不要となる WSL パス変換（[Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}})）です。

## 次へ

- [プロジェクトの作成]({{% relref "/kwik_CLI/new" %}})
- [ブックとページ]({{% relref "/kwik_CLI/book_page" %}})
- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}}) — レイヤーの種類、テンプレート、配置、`get`/`diff`
- [レイヤーのプロパティ]({{% relref "/kwik_CLI/props" %}})
- [削除]({{% relref "/kwik_CLI/remove" %}})
- [コマンドアクション]({{% relref "/kwik_CLI/command_actions" %}})
- [インタラクションのディスパッチ]({{% relref "/kwik_CLI/interact" %}})
- [HTTPリクエスト]({{% relref "/kwik_CLI/request" %}})
- [スクリーンショット]({{% relref "/kwik_CLI/screenshot" %}})
- [kwikをインストール中]({{% relref "/kwik_CLI/install" %}})
- [アセットライブラリ]({{% relref "/kwik_CLI/asset" %}}) — アセットのバインド、`model.lua`、`check`/`sync`
- [構文ヘルプ]({{% relref "/kwik_CLI/help" %}}) — `kwik help commands` / `classes`
- [入れ子になったレイヤー]({{% relref "/kwik_CLI/nested_layers" %}}) — `parent/child` アドレス指定
- [Recording]({{% relref "/kwik_CLI/record" %}}) — シミュレーターの画面をビデオとしてキャプチャします
- [ユーティリティ]({{% relref "/kwik_CLI/utilities" %}}) — `kwik install` / `font` / `psd`
- [Photoshop exporter]({{% relref "/kwik_CLI/exporter" %}}) — `kwik exporter`、パネルへのメールボックス
- [Agent skill]({{% relref "/kwik_CLI/skill" %}}) — コーディングエージェント向けのバンドルスキル
- [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}})
