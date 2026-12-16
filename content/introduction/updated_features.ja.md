---
title: "Kwik4からKwik5へのメモ"
chapter: true
weight: 10
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 393044d990d888f4
translated_at: "2026-12-16"
---

## プロジェクトファイルの保存場所

Kwik5では、PSDから生成された画像やLuaファイルは**App**フォルダ内に公開されます。フォルダ構造の比較は以下の通りです。

| Kwik4 | Kwik5 |
|:------|:------|
| ~/Documents/Kwik/{{Project Name}} | {{project root}} |
| ~/Documents/Kwik/{{Project Name}}/*.psd | {{project root}}/Photoshop/{{Book Name}}/*.psd |
| ~/Documents/Kwik/{{Project Name}}/build4 | {{project root}}/Solar2D |
| ~/Documents/Kwik/{{Project Name}}/build4/assets/images | {{project root}}/Solar2D/App/{{Book Name}}/assets/images |
| ~/Documents/Kwik/{{Project Name}}/build4/components/{{Page}} | {{project root}}/Solar2D/App/{{Book Name}}/components/{{Page}} |

{{<img src="./img/2024-11-15-16-15-36.png" width="300" class="popup-image">}}

---

## Photoshop Exporter

- **Photoshop ファイル > 開くボタン**

| Kwik4 | Kwik5 |
|:------|:------|
| PSDファイルは ~/Documents/Kwik/{{Project Name}} から自動的にリストアップされます | **Open** ボタンをクリックして、PSD ファイルが含まれているフォルダを選択してください |

{{<img src="./img/2024-11-15-15-32-09.png" width="600" class="popup-image">}}

- **Solar2D プロジェクト > ブックを選択**

| Kwik4 | Kwik5 |
|:------|:------|
| build4フォルダのみが使用されました。選択は行われていません。 | **Select Book** ボタンを使用してフォルダを選択し、PSD 内の画像を Solar2D プロジェクトへ公開します。 |

{{<img src="./img/2024-11-15-15-37-23.png" width="600" class="popup-image">}}

- **Publish:** PSDファイルを解析し、App/bookフォルダ内に画像およびLuaファイルを生成します。

- **Load Simulator (Macのみ):** > UXPの制限により、WindowsではSolar2D Simulatorを自動的に起動することができません。 > Windowsでは、**Show Folder**ボタンを使用してエクスプローラーでSolar2Dのプロジェクトフォルダを開き、"startSoar2D.bat"をダブルクリックしてシミュレーターを起動してください。

- **Active Document > Export Code または Export Images:** 現在開いているドキュメントの画像やLuaファイルのみを書き出します。

- **名前の検証:** レイヤー名が日本語のカナの場合、以下のように変換されます： - シンボルは '_' に変換されます - 'レイヤー 1' は 'reiya_1' に変換されます

- **レイヤーグループ:** ネストされたレイヤーグループ内の画像を公開します。

----

## プロジェクト構造の詳細

- ブック > ページ (PSD) > レイヤー

PSDのファイル名は、関連するLuaファイルの作成に使用されます。

> Kwik4では、ページ名はpage01、page02といった形式で固定されていました。

| Kwik4 | Kwik5 |
|:------|:------|
| pageOne.psd は "page01" として参照されています。 <br>- assets/images/p1<br>- components/page01<br>- commands/page01<br>- views/page01Scene.lua | pageOne.psd は "pageOne"<br>- assets/images/pageOne<br>- components/pageOne<br>- commands/pageOne<br>- components/pageOne/index.lua です |

- **dist フォルダ**

| Kwik4 | Kwik5 |
|:------|:------|
| build4<br>- assets/images/p1<br>- components/page01<br>- commands/page01<br>- views/page01Scene.lua | App/{bookName}<br>- assets/images/pageOne<br>- components/pageOne<br>- commands/pageOne<br>- components/pageOne/index.lua<br><br>commands/common<br>components/common<br>components/bookstore |

> Kwik5では「bookshelf」は「bookstore」へと名称が変更され、従来の kwikshelf.plugin と比較して機能が強化されています。

---

## Solar2D Editor

### コンポーネントのプロパティ

アニメーション、ボタン、およびレイヤーの置換（スプライトシート、ビデオ、パーティクル）のプロパティは、Kwik Editorで編集および保存できます。これらのプロパティはコンポーネントクラスとしてレイヤーにアタッチされるため、デザイナーはコードを書くことなく視覚的に編集を行うことができます。

> Kwik5はローコードツールとして設計されており、Luaコードを直接、より簡単かつ迅速に扱うことができます。詳細については、次のLuaセクションをご覧ください。

| Kwik4 | Kwik5 |
|:------|:------|
| 1. PhotoshopでKwikのコンポーネントパネルを使用して編集し、プロパティを .kwk (XML)<br>2. .kwkから.luaを書き出し<br><br>Solar2D Simulatorでプレビュー | Photoshopでは、Kwik Exporterがレイヤープロパティを含む.luaファイルを出力します<br><br>1. Solar2D Simulatorでは、Kwik Editorがこれらのプロパティを直接読み取ります<br>2. エディターを使用することで、アニメーションやボタンなどの作成・修正が可能です<br><br>また、開発者はテキストエディターで.luaファイルを直接編集することもできます。 |

{{<img src="./img/2024-11-15-16-21-45.png" width="400" class="popup-image">}}

- App/{Book Name}/components/{Page}/layers/{Layer}.lua

| Kwik4 | Kwik5 |
|:------|:------|
| UI.layer = {} | UI.sceneGroup = display.newGroup() |
| local bg = UI.layer.bg | local bg = UI.sceneGroup.bg |

> 注意：Kwik4のUI.layerは非推奨です。

