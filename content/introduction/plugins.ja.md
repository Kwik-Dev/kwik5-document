---
title: "プラグインとbuild.settings"
weight: 7
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 421b3dc8a440a6c7
translated_at: "2026-12-16"
---

`Solar2D/build.settings`は、プロジェクトのSolar2D設定ファイルです。`kwik new`は`kwik5-project-template`からこのファイルをコピーします。これは通常の追跡対象ファイルですので、テンプレート内ではなく、自身のプロジェクト内で編集してください。

日々の作業において重要な2つのブロックがあります。それは `settings.plugins`（ロードするネイティブプラグイン）と `settings.excludeFiles`（パッケージに含めてはいけないもの）です。このページでは、テンプレートに同梱されているプラグインとその用途、および手動でインストールする必要がある1つのプラグインについて説明します。

## プラグインの宣言

```lua
settings = {
    plugins = {
        ["plugin.zip"] = {
            publisherId = "com.coronalabs",
        },
    },
}
```

キーは `require` したモジュール名であり、`publisherId` はその公開者です。**Simulator** の場合、Solar2D は宣言されたプラグインを独自のカタログ (`~/Library/Application Support/Corona/Simulator/Plugins/`) を通じて解決し、存在しない場合は一度だけダウンロードします。**device build** (Android, iOS, macOS) では、ビルダーがマーケットプレイスにアクセスできないため、サードパーティ製プラグインにはプラットフォームごとに URL を指定する必要があります。

```lua
["plugin.movie"] = {
    publisherId = "com.ansh3ll",
    supportedPlatforms = {
        android = { url = "https://…/plugin.movie.tgz" },
        iphone  = { url = "https://…/plugin.movie.tgz" },
    },
},
```

宣言されていないプラグインを require することはできません。Lua チャックが `require("plugin.x")` を実行しようとした際、`build.settings` に `plugin.x` が含まれていないと require は失敗します。ほとんどの Kwik コンポーネントは `pcall` によって保護されているため、この失敗は通常、エラーを表示せずに進行します。以下の `plugin.movie` はその実例です。再生コントロールが失われてしまったビデオブックの事例です。

## テンプレートで宣言されているプラグイン

| プラグイン | パブリッシャー | 機能について | 主な利用者 |
| --- | --- | --- | --- |
| **`plugin.zip`** | `com.coronalabs` | ZIP/unzip アーカイブ | Kwik Plugin：`bookstore/controller/downloadManager.lua` および `installer/download.lua` — ブックとストアのダウンロードはアーカイブ形式です |
| **`plugin.tinyfiledialogs`** | `com.xibalbastudios` | OS標準のファイル開閉ダイアログ | Kwikエディタ：`editor/controller/selector/selectApp.lua`, `editor/parts/basePropsControl.lua` — PSD、フォルダ、またはアセットの選択 |
| **`plugin.nanosvg`** | `com.coronalabs` | SVGをレンダリングします | `lua_modules/materialui/mui-svg.lua` — Material UI アイコンセット |

テンプレート内には**コメントアウト**された状態で存在していますが、リクエストがない限りこれらがロードされることはありません。

| ブロック | なぜコメントになっているのでしょうか？ |
| --- | --- |
| `plugin.kwik` (`com.kwiksher`) | Kwikランタイムは`Solar2D/lua_modules/kwiksher/`におけるLuaであり、`kwik install`によってインストールされます。ネイティブプラグインではありません。このブロックは、残されたプレースホルダーです。 |
| `plugin.google.iap.billing.v2`, `plugin.amazon.iap` | アプリ内課金。アプリ内で販売されるブックに対応。`settings.android.usesPermissions`でも決済権限が必要です。 |
| `plugin.mouseHover` (`sg.btn`) | デスクトップまたはウェブビルド向けのホバーイベント |

プロジェクト内のすべてのブックで使用されていないプラグインであっても、そのまま宣言してください。その際、`require` を削除してください。宣言によって実行時のコストが増加することはありません。

## `plugin.movie`: Ogg Theora ビデオプラグイン

これはマーケットプレイスのものではありません。**Kwikは、アップストリームの `ANSH3LL/plugin_movie` ではなく、Kwik-Dev フォークである [`Kwik-Dev/plugin_movie`](https://github.com/Kwik-Dev/plugin_movie) (ブランチ `feature/macos-ios`) を使用しています。**

|  |  |
| --- | --- |
| 機能について | `.ogv` (Ogg Theora) ファイルを**テクスチャ**としてデコードします。これにより、クリップはシーンの上に浮いているビデオプレイヤーではなく、画像と同じように合成、クロマキー処理、移動、スケーリングが可能なディスプレイオブジェクトとして扱うことができます。 |
| 主な利用者 | ブック（`Solar2D/custom/components/ogv.lua`）内の `ogv` カスタムクラスは `require("plugin.movie")` を通じて使用します。それ以外の Kwik の機能では不要です。 |
| なぜフォーク（分岐）が必要なのか | マーケットプレイス版のビルド（2022年）では `stop()` でデコーダーが解放されるため、`stop()` + `play()`（トランスポートバーの停止および再開ボタンの動作）を行うとアプリがクラッシュします。このフォーク版における `1b506d1 fix(macos): stop() rewinds in place instead of freeing the decoder` がその違いです。 |

### 手動でインストールする (Simulator)

あえて `build.settings` では宣言して**いません**。これによって、シミュレーターが独自の 2022 マーケットプレイス版を既存の環境に上書きインストールしてしまい、クラッシュが再発するのを防いでいます。

```bash
cp ~/GitHub/plugin_movie/dist/mac/plugin_movie.dylib \
   "$HOME/Library/Application Support/Corona/Simulator/Plugins/"
stat -f '%z %Sm' "$HOME/Library/Application Support/Corona/Simulator/Plugins/plugin_movie.dylib"
```

サイズは全体を確認してください：

| サイズ | 日付 | 概要 |
| --- | --- | --- |
| **822432** | 2026年11月25日 | **修正済みのフォーク版 — こちらをご利用ください** |
| 901136 | 2022-05-08 | マーケットプレイスのビルド： `stop()` がデコーダーを解放します |
| 770584 | 2026年11月25日 | このシミュレーターでは全く読み込むことができない、古いローカルビルド |

`dist/` が最新でない場合は、自身でビルドしてください：

```bash
cd ~/GitHub/plugin_movie && git switch feature/macos-ios && ./mac/build.sh "$PWD/build-out"
cp build-out/plugin_movie.dylib "$HOME/Library/Application Support/Corona/Simulator/Plugins/"
```

**デバイス**向けのビルドでは、上記の例のようにプラットフォームごとにURLを指定してプラグインを宣言する必要があります。Simulatorの `Plugins/` ディレクトリは、実機のスマートフォンには存在しないためです。

### プラグインが不足している場合の表示例

このセクションの理由は、音声が消えていることにあります。レイヤーは**ポスター画像**を表示する仕様になっており、そのポスターはクリップの最初のフレームであるため、ページ自体は正しく表示されます。トランスポートバーはテクスチャが開いた後に生成されるため、これも表示されません。そのため、ボタンが表示されないビデオページという状態が、唯一確認できる症状となります。

`ogv.lua` は現在、実行ごとに1行のみ出力されます。

```
[ogv] ERROR: plugin.movie is NOT loaded (require() failed) — every video layer shows its
poster with NO transport bar. …
```

同様の状況でSolar2Dが出力する警告は、原因を特定するものではないことに注意してください。

```
WARNING: plugin.movie is not configured in build.settings
```

宣言をコメントアウトした正常なセットアップであっても、プラグインがロードされているかどうかが表示されます。これを目で追うのではなく、代わりにdylibのファイルサイズを確認してください。

## インストールされている内容の確認

```bash
ls -l ~/Library/Application\ Support/Corona/Simulator/Plugins/
```

`plugin_<name>.dylib`はシミュレーターのバイナリであり、`plugin.<name>/`（存在する場合）にはそのプラグインのサポートファイルが格納されています。その隣にある`catalog.json`には、Simulatorが何をいつインストールしたかという独自の記録が保持されています。この記録があるために、Simulatorはプラグインを再ダウンロードします。また、手動でコピーしたバイナリが次のアップデートまで維持されるのもこの仕組みによるものです。

## 関連情報

- [Video]({{% relref "/essentials/video" %}}) — Kwik bookでビデオを再生する3つの方法と、クリップを`.ogv`にエンコードする方法
- [Solar2D Build For Device]({{% relref "/essentials/solar2d_build_for_device" %}}) — `build.settings` のその他の設定（画面の向き、スプラッシュ、権限、アイコン）
- Solar2D公式リファレンス: [Project Build Settings](https://docs.coronalabs.com/guide/distribution/buildSettings/index.html), [Working with Plugins](https://docs.coronalabs.com/guide/programming/plugins/index.html)
