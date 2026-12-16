---
title: デバイス向けにビルド
weight: 40
translation: machine
translated_model: gemma4:26b-mlx
source_hash: fe2d0495a6625eaa
translated_at: "2026-12-16"
---

シミュレーターでの実行（`kwik run .`）とデバイスでのビルドは、同じプロジェクトではありません。シミュレーターはディスク上の Lua を読み込みますが、ビルドではすべてのスクリプトが `resource.corona-archive` にまとめられ、ディレクトリ構造はファイル名にフラット化されます。さらに、Solar2D のパッケージャは、ファイルをコピーする前に**名前が `.lua` で終わるすべてのファイルをコンパイルします**。

その一文こそが、シミュレーターでは完璧に動作するプロジェクトが、プラグインの最初のファイルで停止してしまう理由です。このプラグインのツリーのうち2つはLuaではなく、Mustacheテンプレートと5.1バイトコードであり、どちらも`*.lua`という名前が付いています。`build.settings`のいかなる設定を用いても、コンパイラの走査からこれらを除外することはできません。

## デバイス上での変更点

|  | シミュレーター (`kwik run`) | デバイスビルド |
|---|---|---|
| Luaソース | ディスク上のファイルは、`package.path`を介して`require`として解決されます。 | 1つのアーカイブファイル。`require(name)`は、パスをフラット化した（`lua_modules/kwiksher/kwik.lua` → `lua_modules.kwiksher.kwik.lu`）状態の`name.lu`を検索します。 |
| エディタ | Kwikエディターとスキンをご利用いただけます | `env.mode = "production"`: エディタなし、エディタなしのChrome |
| `print` | シミュレーターのコンソールと `.kwik/logs/simulator.log` | デバイスログ、`NSLog`（以下を参照） |
| スクリーンキャプチャ | `display.captureScreen` / `kwik screenshot` | ネイティブビューはキャプチャ**されません**。OSレベルのスクリーンショットを使用してください。 |

## Buildを実行する前に、プラグインの2つの非Luaツリーを非表示にしてください。

Solar2Dのパケージャーは、まずプロジェクト全体をコンパイルします。その際、スキップされる**唯一の**名前は、ドットで始まるものだけです。`excludeFiles`では解決しません。それはコンパイルの*後*に実行されるコピー工程で`rsync --exclude`フラグとなるためです。コピー工程は、何がバンドルに含まれるかを決定するものであり、何をコンパイルするかを決定するものではありません。

ビルドの間、両方のツリーはドット形式の名前にリネームされます。リファレンス実装は [kwik-dev-journey](https://github.com/Kwik-Dev/kwik-dev-journey) 内の `Scripts/device_build.sh` です。

```bash
Scripts/device_build.sh status      # HIDDEN / VISIBLE ("a build will fail here") / ABSENT
Scripts/device_build.sh prepare     # hide, then press Build in the Simulator
Scripts/device_build.sh restore     # put them back (before authoring or committing)
```

スクリプトがない場合（`kwik new`のプロジェクトにはまだ含まれていません）は、同じ3つの手順になります：

```bash
cd Solar2D/lua_modules/kwiksher
mv resources/template resources/.template          # Mustache templates named *.lua (the fatal one)
mv kwik.bytecode.bak .kwik.bytecode.bak            # 5.1 bytecode named *.lua, if present — dead weight
#   … Build → iOS / Build → Android in the Simulator …
mv resources/.template resources/template
mv .kwik.bytecode.bak kwik.bytecode.bak            # note the dot: .kwik.bytecode.bak
```

ビルドを保存するノート：

* `kwik install`と`kwik update`はツリーを元に戻すため、プラグインをアップデートした後は必ず`prepare`を再度実行してください。`status`はチェック機能であり、`prepare`/`restore`は冪等（べきとう）です。つまり、一度実行したものを再度実行しても`already hidden` / `already in place`となります。
* `env.mode = "production"`でシミュレーターを実行すると、`resources/template`（`env.lua`の`setPlugin`）が自動的に非表示になります。そのため、開始した時点で既にツリーが非表示になっていることがよくあります。
* `build.settings` には非表示の名前もリストされる必要があるため、非表示のツリーがバンドルに到達できないようになっています。

  ```lua
  excludeFiles = {
      all = { …,
              "lua_modules/kwiksher/resources/template/**",
              "lua_modules/kwiksher/resources/.template",
              "lua_modules/kwiksher/.kwik.bytecode.bak"},
  }
  ```

`**`ではなく`*`：単一の`*`は`rsync`パターン内のセパレーターを越えません。これにより、すべてのテンプレートは少なくとも1つ下のディレクトリに配置されることになります。

## プロジェクト独自のスイッチ

| どこで | 何でしょうか？ |
|---|---|
| `Solar2D/main.lua` | `env.mode = "production"` — エディタなし; `env.target = "stage" \| "prod"` — アプリが通信するAPIおよびメディアホスト |
| `Solar2D/config.lua` | デバイスビルド用の `scale = "letterbox"` （アダプティブステージはデスクトップ・シミュレーター向けの機能です） |
| `Solar2D/build.settings` | `iphone.plist.CFBundleDisplayName` / `CFBundleName` はテンプレート内の `"MyApp"` です。バンドルIDはBuildダイアログで設定され、ストアのリスティングと一致している必要があります。`android.usesPermissions` には `INTERNET` が**コメントアウトされた状態**で含まれています。Androidでのカタログ取得やダウンロードがすべて失敗するのを防ぐため、コメントアウトを解除してください。 |
| アイコン | `kwik icon check`、次に`kwik icon install`（iOSではアルファチャンネルを含むアイコンは拒否されます） |

テンプレート内の方向は `portrait`、`landscapeLeft`、`landscapeRight` です。`portraitUpsideDown` は意図的に除外されています。

## ツリーを非表示の状態で作成する

`kwik` CLIは、`kwik page|layer|command|book …`のために`lua_modules/kwiksher/resources/template`を読み取ります。ツリーが非表示の状態では、テンプレートが見つからないためこれらのコマンドは失敗します。そのため、作成前に`restore`を行うか、コミット前に`restore`を行い、次回のビルドの前に再`prepare`を行ってください。

**both**の名前（`.template`および`template`）を読み取るCLIを使用することで、そのリスクを回避できます。該当するツールは[kwik5-CLI#34](https://github.com/Kwik-Dev/kwik5-CLI/issues/34)です。このCLIを含むリリースを公開するまでは、あらゆる制作セッションの最初のステップとして`restore`を扱うようにしてください。

## デバイスログの読み込み

デバイス上の `print` は `NSLog` であるため、アプリが出力するすべての内容は統合ログ（unified log）に記録されます。これは Console.app のデバイスビューで確認できるほか、以下のツールでも確認可能です。

```bash
uvx --from pymobiledevice3 pymobiledevice3 syslog live --udid <UDID> | grep -F '[journey]'
```

`xcrun devicectl device process launch --console`はLuaローダーが`io.stderr`に書き込んだ内容のみを表示し、`print`は一切表示しません。そのため、コンソールが「空」であっても、アプリが何も出力していないとは限りません。ログはサポートツールです。リクエストの失敗、ダウンロードの拒否、あるいはバンドルの拒否が発生した際、その理由がここに記録されます。

## チェックリスト

- [ ] `kwik install` は前回のプラグインリリース以降に実行されており、`Scripts/device_build.sh status` によると
      the trees are handled
- [ ] ツリーを非表示にします（`prepare` または `mv` のペア） — **その後**、Build を押してください
- [ ] `env.mode`, `env.target`, `config.lua scale`
- [ ] `build.settings`: 表示名、bundle id（Buildダイアログ内）、Androidの場合はAndroid `INTERNET`
- [ ] `kwik icon check && kwik icon install`
- [ ] インストール後：ビルドを誰かに渡す前に、一度デバイスログを確認してください
- [ ] `restore` を選択し、コミットします

## 不具合が発生したとき

| 症状 | 原因 / 修正 |
|---|---|
| ビルドが `lua_modules/kwiksher/resources/template/pageX.lua` で停止します | ツリーが表示されている状態：Mustacheファイルがコンパイルされています。`prepare`（または`mv`のペア）を選択し、Buildをクリックします。 |
| ビルドが `kwik.bytecode.bak/…lua` で停止します | バイトコードツリーが表示されています。これも非表示にしてください。読み取るプロセスはありません。 |
| アプリは起動しますが、`module 'kwiksher.kwik' not found`で終了してしまいます。 | デバイスバンドルはモジュール名をフラット化します。`require("kwiksher.kwik")`はアーカイブに対して`kwiksher.kwik.lu`を要求します。プロジェクトの`env.lua`は、`lua_modules.<name>`の再試行を行うローダーをインストールします。なお、名前がフラット化されたパスと一致しないモジュールには、引き続きアクセスできません。 |
| アプリは起動しますが、プラグインが動作しません。 | このバンドルは、ツリーを非表示にした状態でビルドされ、その非表示のコピーが*出荷*されました。上記の `excludeFiles` エントリを確認してください。 |
| `kwik page add` / `layer add` がテンプレートが見つからないと表示しています | ツリーは非表示になっています。まずは `restore` を実行するか、kwik5-CLI#34 を搭載した CLI を使用してください。 |
| Console.app にアプリからのログが表示されません | `print`は`NSLog`です。これは`stdout`ではなく、アプリのプロセスに対してフィルタリングされます。そのため、`devicectl … --console`には表示されません。 |
| アイコンがApp Store Connectによってリジェクトされました | `kwik icon check` — iOSのアイコンにはアルファチャンネルを含めないでください |

上記のすべてのトラップの測定された詳細な形式（コンパイル時の詳細なメッセージおよび Solar2D のソース参照を含む）は、[`kwik-dev-journey/docs/KNOWN-ISSUES.md` §30, §31 および §35](https://github.com/Kwik-Dev/kwik-dev-journey/blob/main/docs/KNOWN-ISSUES.md) です。

## Android：同じビルドで、さらに4つの壁を

上記の内容はすべて適用されますが、AndroidではiOSやシミュレーターでは表示されない独自のルールが追加されます。以下の各項目は、Galaxy A25 5G (Android 16 / API 36, Solar2D 3.0.0 build 2026) と Kwik 5 book を使用して測定されたものです。詳細については [kwik-dev-journey `KNOWN-ISSUES` §36](https://github.com/Kwik-Dev/kwik-dev-journey/blob/main/docs/KNOWN-ISSUES.md) をご覧ください。

### 1. リソース*ディレクトリ*が存在しません

AndroidではリソースがAPK内に格納されているため、iOSやシミュレーターではパスが返されるのに対し、`system.pathForFile("", system.ResourceDirectory)`は**nil**を返します。その状態で構築されたあらゆる`path .. "/something"`は、起動時にクラッシュします。

```lua
local resourcePath = system.pathForFile("", system.ResourceDirectory)   -- nil on Android
package.path = resourcePath .. "/lua_modules/?.lua;" .. package.path    -- attempt to concatenate a nil value
```

すべてのファイルを個別にチェックするか、ドキュメントに記載されている方法でディレクトリを確認してください。`system.pathForFile(nil, baseDir)` は、ファイルの存在を確認せずにディレクトリのパスを返します。

`env.lua`の`setPlugin()`についても、反対側から同様の対処が必要です。そのテストは`lfs.chdir("lua_modules/kwiksher/kwik/")`であり、APK内では成功できないため、「kwik is not installed」ブランチが選択され、`false`が返されました。さらに`main.lua`は`if env.setPlugin(env.mode) then … end`で終了しているため、アプリは何も表示されない状態で起動してしまいました。パックされたビルドは必ず`true`を返す必要があります。アーカイブローダーは、パックされた名前から`kwiksher.kwik`を解決します。

### 2. バンドルから `.mp4` または `.html` を読み取ることができません。

`native.newVideo`と`native.newWebView`はファイルI/Oを使用しますが、Androidにはドキュメント化された禁止リスト（ガイド: *readWriteFiles* → "Android File Restrictions"）が存在します：`.html`、`.htm`、`.3gp`、`.lua`、`.m4v`、`.mp4`、`.png`、`.jpg`、`.ttf`。そのため、ページの`video`/`web`スロットは以下のエラーで失敗します。

```
ERROR: video file not found : App/<book>/assets/videos/<clip>.mp4
```

両方のファイルがAPK内に含まれているにもかかわらず、空白のウェブビューが表示されます。

公式に案内されている回避策は、I/Oレイヤーが読み込み可能な名前で同じバイトデータを書き込み、初回実行時にそれらをコピーして取り出す方法です。

* オリジナルファイルの横に `clip.mp4.txt` / `page.html.txt` を同梱してください（ビルド成果物は gitignore に追加してください）。
* これらを一度 `system.ApplicationSupportDirectory` に `clip.mp4` / `page.html` としてコピーしてください。
* バンドルではなく、そのコピーに2つのレイヤーをバインドしてください。

`kwik-dev-journey`は、`Scripts/device_build.sh twins`と`Solar2D/custom/journey/bundled_media.lua`においてまさにこの動作を行います。64 KBごとのチャンク分割コピーを行い、バイト数を検証します。短縮コピーは保持せず削除され、作成された`url`はそのまま保持されます（レイヤーの`baseDir`/`dirPrefix`のみが移動します）。`build.settings`はAndroid向けには複製を、iOS向けにはオリジナルを同梱するため、どちらのバンドルにも両方が含まれることはありません。

### 3. WebViewでファイルアクセスを再度有効にする必要があります（Android 30以降）

コピーを配置すると、ムービーが再生され (`MediaPlayer-JNI: getVideoWidth: 1920`)、レポートには引き続き表示されます。

```
Webpage not available
file:///data/user/0/<pkg>/app_support/…/journey.html
net::ERR_ACCESS_DENIED
```

Android 30以降では `WebView.setAllowFileAccess = false` が導入されています。これはパスの問題ではなく、ダウンロードされたファイルに対してもコピーされたファイルと全く同じようにアクセスします。Solar2Dでは、この切り替えをネイティブプロパティとして公開しています。ドットではなく**コロン**を使用してください：

```lua
webView:setNativeProperty("setAllowFileAccess", true)   -- before the first request()
webView:request("journeys/<id>/journey.html", system.ApplicationSupportDirectory)
```

注意すべき2つの影響があります。まず、デスクトップ版のビルドにはそのようなキーが存在しないことです（シミュレーターで呼び出した場合は警告が出るのみです）。次に、`create` がすでにロードを開始しているウェブビューについては、再度ロードを要求する必要があります。そのため、修正はレイヤークラスとフルスクリーンビューアの両方で使用される1つのヘルパー（kwik-dev-journey の `web_access.lua`）で行う必要があります。独自の `native.newWebView` を構築するコードパスも同様の対応が必要です。ビューアの処理が初回で見落とされていたため、隣のムービーが再生されている間、そのレポートは壊れた状態のままでした。

### 4. 購入を擬似的に行う場合でも、ストア向けのビルドにはGoogle billing pluginが必要です。

Android ビルドはストア ビルドです。`iap_badger` は `targetAppStore` によってバックエンドを選択し、`plugin.google.iap.billing.v2` と `com.android.vending.BILLING` の権限が必要になります。これらがないと、プロバイダーの初期化に失敗します —

```
[journey] entitlement: apple init failed: module 'plugin.google.iap.billing.v2' not found
```

— そして、タップしても何も反応しないLOCKEDボタンが表示されます。プラグインを配信することで外観が初期化されますが、`storeDebug = true`が購入を偽装している状態（R-40）であるため、ベータ版デバイスにはPlayストアへの掲載も、テスターアカウントも、レビューも必要ありません。

### Androidのチェックリスト

- [ ] `android.usesPermissions` に `INTERNET` が含まれています（カタログの取得やダウンロードのたびに必要となります）
- [ ] ブックにストアがある場合の `"com.android.vending.BILLING"` と `plugin.google.iap.billing.v2`
- [ ] 安全でない `pathForFile("", system.ResourceDirectory)` はありません。デバイス上で `setPlugin()` は true を返します。
- [ ] バンドルされた `video`/`web` メディアは `.txt` 個のツインとして配信され、初回実行時にコピーされます
- [ ] Androidでは、すべての `native.newWebView` が `setAllowFileAccess` を取得します
- [ ] ランチャーアイコン用 `AndroidResources/res/` (アダプティブ `mipmap-anydpi-v26` + `values.xml`)
- [ ] ビルドを誰かに渡す**前に**、必ずインストールしてログを確認してください：

  ```bash
  adb install -r "Kwik-Dev journey.apk"
  adb shell am start -n <package>/com.ansca.corona.CoronaActivity
  adb logcat -s Corona:S          # print() reaches logcat under the Corona tag
  ```

| Androidでの症状 | 原因 / 修正 |
| --- | --- |
| アプリが `main.lua:1` で `attempt to concatenate … (a nil value)` により強制終了します | `pathForFile("", system.ResourceDirectory)` が nil です。ガードしてください (§1) |
| エラーは表示されず、スプラッシュ画面が表示されたまま停止します。 | パックされたビルドで `setPlugin()` が `false` を返しました。`true` を返してください (§1) |
| `ERROR: video file not found : App/<book>/assets/videos/…` | the `.mp4` ban: `.txt` twin を作成し、それをコピーして書き出します (§2) |
| ローカルページ用の `net::ERR_ACCESS_DENIED` | `setAllowFileAccess` は API 30 以降、無効になりました。最初のリクエストの前に設定してください（§3） |
| LOCKEDを実行しても、ダイアログもログも出力されず、何も起こりません。 | Google billing plugin が見つからないため、`iap_badger` が初期化されませんでした (§4) |
| `adb install` で空のメッセージによるエラーが発生します | 乗り換えの途中でバスからスマートフォンを落としてしまいました — 充電専用ケーブルかハブのポートを使用。再接続：`adb devices`が`device`と表示され、次に`adb push`から`/data/local/tmp`、そして`pm install`（このフォームで実際の`INSTALL_FAILED_*`コードが出力されます） |

## Solar2D: ビルドと配布

KwikはSolar2D用のLuaコードを記述し、`build.settings` / `config.lua`を生成します。これ以降の内容はすべてSolar2D独自のガイドであり、署名、プロビジョニング、およびストアへの提出に関する公式な規定となります。

|  |  |
|:--|--:|
| [プロジェクトのビルド設定](https://docs.coronalabs.com/guide/distribution/buildSettings/index.html) | Kwikは `build.settings` と `config.lua` を出力します。これらはカスタマイズ可能です。 |
| [ライブビルドの生成](https://docs.coronalabs.com/guide/distribution/liveBuild/index.html) | ストア経由のビルドを使用せずに、アプリをデバイスにロードします |
| [プロビジョニングとビルド — iOS](https://docs.coronalabs.com/guide/distribution/iOSBuild/index.html) |  |
| [署名とビルド — Android](https://docs.coronalabs.com/guide/distribution/androidBuild/index.html) |  |
| [署名とビルド — Kindle Fire](https://docs.coronalabs.com/guide/distribution/kindleBuild/index.html) |  |
| [macOS デスクトップアプリの作成](https://docs.coronalabs.com/guide/distribution/macOSBuild/index.html) | Kwikではこれらの設定は出力されません。ファイルを直接編集してください。 |
| [Win32 デスクトップアプリの作成](https://docs.coronalabs.com/guide/distribution/win32Build/index.html) | Kwikではこれらの設定は出力されません。ファイルを直接編集してください。 |
| [詳細なビルド設定](https://docs.coronalabs.com/guide/distribution/advancedSettings/index.html) | これらはKwikには含まれていません。ファイルに追加してください。 |
| [Apple TV / tvOS](https://docs.coronalabs.com/guide/distribution/tvos/index.html) | Kwikでは、これらの設定は出力されません。 |
| [起動画面の作成 — iOS](https://docs.coronalabs.com/guide/distribution/launchFile/index.html) | Kwikはこの設定を出力しません |
| [アプリのローカライズ — iOS](https://docs.coronalabs.com/guide/distribution/localization/index.html) | Kwikはこの設定を出力しません |

iOS 11およびSolar2Dのアップデートについて：
<https://kwiksher.com/doc/tutorials/kwik/publish/ios11_corona_updates.html>
