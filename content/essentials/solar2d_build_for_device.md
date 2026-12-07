---
title: Build for a Device
weight: 40
---

A Simulator run (`kwik run .`) and a device build are not the same project. The Simulator loads your
Lua from disk; a build packs every script into one `resource.corona-archive` with the directory
flattened into the file name, and Solar2D's packager **compiles every file whose name ends in
`.lua`** before it copies anything.

That last sentence is why a project that runs perfectly in the Simulator can stop at the first file
of the plugin. Two of the plugin's trees are not Lua — they are Mustache templates and 5.1 bytecode,
both named `*.lua` — and nothing in `build.settings` can keep them out of the compiler's walk.

## What changes on a device

| | Simulator (`kwik run`) | device build |
|---|---|---|
| Lua source | files on disk, `require` resolves through `package.path` | one packed archive, `require(name)` looks for `name.lu` with the path flattened (`lua_modules/kwiksher/kwik.lua` → `lua_modules.kwiksher.kwik.lu`) |
| editor | Kwik editor and skins available | `env.mode = "production"`: no editor, no editor chrome |
| `print` | the Simulator console and `.kwik/logs/simulator.log` | the device log, as `NSLog` (see below) |
| screen capture | `display.captureScreen` / `kwik screenshot` | native views are **not** captured; use an OS-level screenshot |

## Before you press Build: hide the plugin's two non-Lua trees

Solar2D's packager compiles the whole project first, and the **only** name it skips is one that starts
with a dot. `excludeFiles` does not help: it becomes `rsync --exclude` flags in the copy step, which
runs *after* the compile — it decides what lands in the bundle, not what gets compiled.

So both trees are renamed to dot-names for the duration of a build. The reference implementation is
`Scripts/device_build.sh` in [kwik-dev-journey](https://github.com/Kwik-Dev/kwik-dev-journey):

```bash
Scripts/device_build.sh status      # HIDDEN / VISIBLE ("a build will fail here") / ABSENT
Scripts/device_build.sh prepare     # hide, then press Build in the Simulator
Scripts/device_build.sh restore     # put them back (before authoring or committing)
```

Without the script — a project from `kwik new` does not carry it yet — the same three moves are:

```bash
cd Solar2D/lua_modules/kwiksher
mv resources/template resources/.template          # Mustache templates named *.lua (the fatal one)
mv kwik.bytecode.bak .kwik.bytecode.bak            # 5.1 bytecode named *.lua, if present — dead weight
#   … Build → iOS / Build → Android in the Simulator …
mv resources/.template resources/template
mv .kwik.bytecode.bak kwik.bytecode.bak            # note the dot: .kwik.bytecode.bak
```

Notes that save a build:

* `kwik install` and `kwik update` put the trees back, so run `prepare` again after any plugin update.
  `status` is the check, and `prepare`/`restore` are idempotent — running one twice says
  `already hidden` / `already in place`.
* A Simulator run with `env.mode = "production"` hides `resources/template` by itself (`env.lua`'s
  `setPlugin`) — that is why the tree is often already hidden when you start.
* `build.settings` should still list the hidden names, so a hidden tree cannot reach the bundle either:

  ```lua
  excludeFiles = {
      all = { …,
              "lua_modules/kwiksher/resources/template/**",
              "lua_modules/kwiksher/resources/.template",
              "lua_modules/kwiksher/.kwik.bytecode.bak"},
  }
  ```

  `**` and not `*`: a single `*` does not cross a separator in the `rsync` pattern this becomes, and
  every template is at least one directory down.

## The project's own switches

| where | what |
|---|---|
| `Solar2D/main.lua` | `env.mode = "production"` — no editor; `env.target = "stage" \| "prod"` — which API and media host the app talks to |
| `Solar2D/config.lua` | `scale = "letterbox"` for a device build (an adaptive stage is a desktop-Simulator convenience) |
| `Solar2D/build.settings` | `iphone.plist.CFBundleDisplayName` / `CFBundleName` are `"MyApp"` in the template; the bundle id is set in the Build dialog and must match your store listing; `android.usesPermissions` ships with `INTERNET` **commented out** — uncomment it, or every catalog fetch and download fails on Android |
| icons | `kwik icon check` then `kwik icon install` (iOS rejects an icon with an alpha channel) |

Orientations in the template are `portrait`, `landscapeLeft`, `landscapeRight`;
`portraitUpsideDown` is deliberately absent.

## Authoring while the tree is hidden

The `kwik` CLI reads `lua_modules/kwiksher/resources/template` for `kwik page|layer|command|book …`.
While the tree is hidden those commands fail with a missing template — so `restore` before authoring,
or `restore` before committing and re-`prepare` before the next build.

A CLI that reads **both** names (`.template` as well as `template`) removes that hazard; it is
[kwik5-CLI#34](https://github.com/Kwik-Dev/kwik5-CLI/issues/34). Until you run a release carrying it,
treat `restore` as the first step of any authoring session.

## Reading the device log

`print` on a device is `NSLog`, so everything the app prints is in the unified log — Console.app's
device view shows it, and so does:

```bash
uvx --from pymobiledevice3 pymobiledevice3 syslog live --udid <UDID> | grep -F '[journey]'
```

`xcrun devicectl device process launch --console` shows only what the Lua loader writes to
`io.stderr` — never a `print` — so an "empty" console there does not mean the app is silent. The log
is the support tool: it is where a failed request, a rejected download or a refused bundle states its
reason.

## Checklist

- [ ] `kwik install` has run since the last plugin release, and `Scripts/device_build.sh status` says
      the trees are handled
- [ ] trees hidden (`prepare` or the `mv` pair) — **then** press Build
- [ ] `env.mode`, `env.target`, `config.lua scale`
- [ ] `build.settings`: display name, bundle id (in the Build dialog), Android `INTERNET` if Android
- [ ] `kwik icon check && kwik icon install`
- [ ] after installing: read the device log once before handing the build to anyone
- [ ] `restore` the trees, and commit

## When it breaks

| symptom | cause / fix |
|---|---|
| the build stops on `lua_modules/kwiksher/resources/template/pageX.lua` | the tree is visible: a Mustache file is being compiled. `prepare` (or the `mv` pair), then Build |
| the build stops on `kwik.bytecode.bak/…lua` | the bytecode tree is visible. Hide it too — nothing reads it |
| the app launches but dies with `module 'kwiksher.kwik' not found` | a device bundle flattens module names; `require("kwiksher.kwik")` asks the archive for `kwiksher.kwik.lu`. The project's `env.lua` installs the loader that retries `lua_modules.<name>`; a module whose name does not match its flattened path is still unreachable |
| the app runs but the plugin does nothing | the bundle was built with the trees hidden and then the hidden copies were *shipped*: check the `excludeFiles` entries above |
| `kwik page add` / `layer add` says a template is missing | the tree is hidden. `restore` first — or use a CLI carrying kwik5-CLI#34 |
| Console.app shows nothing from the app | `print` is `NSLog`: filter on the app process, not on `stdout`. `devicectl … --console` will not show it |
| icons are rejected by App Store Connect | `kwik icon check` — an iOS icon must have no alpha channel |

The measured long form of every trap above — with the exact messages and the Solar2D source
reference for the compile walk — is
[`kwik-dev-journey/docs/KNOWN-ISSUES.md` §30, §31 and §35](https://github.com/Kwik-Dev/kwik-dev-journey/blob/main/docs/KNOWN-ISSUES.md).

## Android: the same build, four more walls

Everything above applies, and Android adds rules that iOS and the Simulator never show you. Each one
below was measured on a Galaxy A25 5G (Android 16 / API 36, Solar2D 3.0.0 build 2026) with a Kwik 5
book; the long form is
[kwik-dev-journey `KNOWN-ISSUES` §36](https://github.com/Kwik-Dev/kwik-dev-journey/blob/main/docs/KNOWN-ISSUES.md).

### 1. There is no resource *directory*

On Android the resources live inside the APK, so `system.pathForFile("", system.ResourceDirectory)`
returns **nil** where iOS and the Simulator return a path. Any `path .. "/something"` built on it dies
at boot:

```lua
local resourcePath = system.pathForFile("", system.ResourceDirectory)   -- nil on Android
package.path = resourcePath .. "/lua_modules/?.lua;" .. package.path    -- attempt to concatenate a nil value
```

Guard every one of them, or ask for the directory the documented way —
`system.pathForFile(nil, baseDir)` returns the directory path without checking for a file.

`env.lua`'s `setPlugin()` needs the same treatment from the other side: its test is
`lfs.chdir("lua_modules/kwiksher/kwik/")`, which cannot succeed inside an APK, so it took the
"kwik is not installed" branch and returned `false` — and `main.lua` ends at
`if env.setPlugin(env.mode) then … end`, so the app booted into nothing. A packed build must return
`true`: the archive loaders resolve `kwiksher.kwik` from the packed name.

### 2. A bundled `.mp4` or `.html` cannot be read from the bundle

`native.newVideo` and `native.newWebView` are file-I/O consumers, and Android has a documented ban list
(guide: *readWriteFiles* → "Android File Restrictions"): `.html`, `.htm`, `.3gp`, `.lua`, `.m4v`,
`.mp4`, `.png`, `.jpg`, `.ttf`. The `video`/`web` slots of a page therefore fail with

```
ERROR: video file not found : App/<book>/assets/videos/<clip>.mp4
```

and a blank web view, even though both files are in the APK.

The documented workaround is to ship the same bytes under a name the I/O layer *will* open and copy
them out on first run:

* ship `clip.mp4.txt` / `page.html.txt` beside the originals (build artefacts — gitignore them),
* copy them once into `system.ApplicationSupportDirectory` as `clip.mp4` / `page.html`,
* bind the two layers to that copy instead of the bundle.

`kwik-dev-journey` does exactly this in `Scripts/device_build.sh twins` +
`Solar2D/custom/journey/bundled_media.lua`: a 64 KB chunked copy, byte count verified, a short copy
deleted rather than kept, and the authored `url` untouched (only the layer's `baseDir`/`dirPrefix`
move). `build.settings` ships the twins for Android and the originals for iOS, so neither bundle
carries both.

### 3. A WebView needs file access switched back on (Android 30+)

With the copy in place the movie plays (`MediaPlayer-JNI: getVideoWidth: 1920`) and the report still
shows

```
Webpage not available
file:///data/user/0/<pkg>/app_support/…/journey.html
net::ERR_ACCESS_DENIED
```

Android 30+ ships `WebView.setAllowFileAccess = false`; it is not about the path, and it hits a
downloaded file exactly as it hits a copied one. Solar2D exposes the toggle as a native property —
**colon, not dot**:

```lua
webView:setNativeProperty("setAllowFileAccess", true)   -- before the first request()
webView:request("journeys/<id>/journey.html", system.ApplicationSupportDirectory)
```

Two consequences worth knowing: desktop builds have no such key (calling it in the Simulator only
warns), and a web view whose `create` already issued its load has to be asked again — which is why the
fix belongs in one helper (`web_access.lua` in kwik-dev-journey) used by both the layer class and the
full-screen viewer. Any code path that builds its own `native.newWebView` needs it too; the viewer's
was missed the first time and its report stayed broken while the movie beside it played.

### 4. Store builds need the Google billing plugin, even when purchases are faked

An Android build is a store build: `iap_badger` picks its backend by `targetAppStore` and requires
`plugin.google.iap.billing.v2` plus the `com.android.vending.BILLING` permission. Without them the
provider fails at init —

```
[journey] entitlement: apple init failed: module 'plugin.google.iap.billing.v2' not found
```

— and a LOCKED button then answers every tap with nothing at all. Shipping the plugin is what makes
the façade initialise; `storeDebug = true` is still what makes the purchase fake (R-40), so a beta
device needs no Play listing, no tester account, no review.

### Android checklist

- [ ] `android.usesPermissions` has `INTERNET` (every catalogue fetch and download needs it)
- [ ] `"com.android.vending.BILLING"` and `plugin.google.iap.billing.v2` when the book has a store
- [ ] no unguarded `pathForFile("", system.ResourceDirectory)`; `setPlugin()` returns true on device
- [ ] bundled `video`/`web` media ships as `.txt` twins and is copied out on first run
- [ ] every `native.newWebView` gets `setAllowFileAccess` on Android
- [ ] `AndroidResources/res/` for the launcher icon (adaptive `mipmap-anydpi-v26` + `values.xml`)
- [ ] install and read the log **before** handing the build to anyone:

  ```bash
  adb install -r "Kwik-Dev journey.apk"
  adb shell am start -n <package>/com.ansca.corona.CoronaActivity
  adb logcat -s Corona:S          # print() reaches logcat under the Corona tag
  ```

| symptom on Android | cause / fix |
| --- | --- |
| the app dies at `main.lua:1` with `attempt to concatenate … (a nil value)` | `pathForFile("", system.ResourceDirectory)` is nil: guard it (§1) |
| the splash shows and nothing else, with no error | `setPlugin()` returned `false` on a packed build: return `true` (§1) |
| `ERROR: video file not found : App/<book>/assets/videos/…` | the `.mp4` ban: ship a `.txt` twin and copy it out (§2) |
| `net::ERR_ACCESS_DENIED` for a local page | `setAllowFileAccess` off since API 30: set it before the first request (§3) |
| LOCKED does nothing, no dialog, no log line | the Google billing plugin is missing, so `iap_badger` never initialised (§4) |
| `adb install` fails with an empty message | the phone dropped off the bus mid-transfer — a charge-only cable or a hub port. Replug: `adb devices` must say `device`, then `adb push` to `/data/local/tmp` and `pm install` (that form prints the real `INSTALL_FAILED_*` code) |

## Solar2D: building and distribution

Kwik writes Lua for Solar2D and generates `build.settings` / `config.lua`; everything below is
Solar2D's own guide, and it is the authority for signing, provisioning and store submission.

|||
|:--|--:|
|[Project Build Settings](https://docs.coronalabs.com/guide/distribution/buildSettings/index.html)|Kwik outputs `build.settings` & `config.lua`, you may customize them|
|[Generating Live Builds](https://docs.coronalabs.com/guide/distribution/liveBuild/index.html)|load your app onto a device without a store build|
|[Provisioning and Building — iOS](https://docs.coronalabs.com/guide/distribution/iOSBuild/index.html)||
|[Signing and Building — Android](https://docs.coronalabs.com/guide/distribution/androidBuild/index.html)||
|[Signing and Building — Kindle Fire](https://docs.coronalabs.com/guide/distribution/kindleBuild/index.html)||
|[Creating macOS Desktop Apps](https://docs.coronalabs.com/guide/distribution/macOSBuild/index.html)|Kwik does not output these settings; edit the file|
|[Creating Win32 Desktop Apps](https://docs.coronalabs.com/guide/distribution/win32Build/index.html)|Kwik does not output these settings; edit the file|
|[Advanced Build Settings](https://docs.coronalabs.com/guide/distribution/advancedSettings/index.html)|Kwik does not include these; add them to the file|
|[Apple TV / tvOS](https://docs.coronalabs.com/guide/distribution/tvos/index.html)|Kwik does not output these settings|
|[Building Launch Screens — iOS](https://docs.coronalabs.com/guide/distribution/launchFile/index.html)|Kwik does not output this setting|
|[App Localization — iOS](https://docs.coronalabs.com/guide/distribution/localization/index.html)|Kwik does not output this setting|

About iOS 11 and Solar2D updates:
<https://kwiksher.com/doc/tutorials/kwik/publish/ios11_corona_updates.html>
