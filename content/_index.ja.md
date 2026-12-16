---
title: "Kwikについて"
chapter: true
weight: 1
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a0e15a5e8f55a5f8
translated_at: "2026-12-16"
---

Kwikは、主に2つのツールで構成されています。Adobe Photoshop用のKwik Exporterと、Solar2Dシミュレーター用のKwik editorです。

> PhotoshopやSolar2Dを初めてお使いになる方は、こちらのリンクをご参照ください。 - [Adobe Creative Cloud > Photoshop](https://www.adobe.com/products/photoshop.html) - [Getting Started with UXP for Photoshop](https://developer.adobe.com/photoshop/uxp/2022/guides/)
>
> - [Solar2D](https://solar2d.com/) - 2Dゲームエンジン - [はじめに](https://docs.coronalabs.com/guide/programming/index.html)

## まだサイトをご覧になっていない方は、こちらからご覧ください

このマニュアルはリファレンスとして作成されています。ソフトウェアの動作順に沿って、すべてのページ、すべての設定について解説しています。製品サイトにある、より短い2つのページを最初に読むことをお勧めします。それらは、このマニュアルの多くのページよりも新しい情報に基づいています。

| ページ | 概要 |
| --- | --- |
| [kwiksher.com/cloud-sandbox/](https://kwiksher.com/cloud-sandbox/) | ランディングページ — Kwikの概要、3通りのページアート作成方法（自分で描く、自身のGPUで生成する、またはレンタルする）、無料範囲を示す比較表、およびクレジットの用途について |
| [kwiksher.com/cloud-sandbox/guides/](https://kwiksher.com/cloud-sandbox/guides/) | リファレンス形式ではなく、ステップ形式で構成された全11ページ：お使いのマシン → インストール → 最初のページ → クラウド → ローカルバックエンド → メディア仕様 → トラブルシューティング → ブックの封印 → 新規プロジェクトとページ → エージェント → アセット |

どちらも新しいサイトの**ステージング**環境です。本番環境の `/cloud/` で配信されるものと同じコンテンツが含まれています。また、両方ともプライベートベータ版のパスワード（HTTP Basic 認証、ユーザー名 `beta`）によって保護されています。まだパスワードをお持ちでない場合は、[ベータページ](https://kwiksher.com/cloud-sandbox/beta-signup/)にパスワードの申請方法が記載されています。パスワードなしでもページを開くことは可能です。

詳細な説明が必要な場合は、ガイドからこちらのマニュアルを参照してください。

## **Kwik Exporter** – Adobe Photoshop用UXPプラグイン

Kwik Exporterを使用すると、PSDファイルが含まれているフォルダを選択するだけで作業を開始できます。

このエクスポート機能は、各PSDを開いてレイヤー構造を読み取り、Solar2D用の画像とコードを生成します。

複数のサイズ（1x、2x、4x）のPNG画像と、レイヤーのプロパティ（x、y、幅、高さなど）を記述したLuaファイルを、Solar2DのApp/bookフォルダへ書き出します。

> [!IMPORTANT] PSDファイルやフォルダ名、およびPhotoshopのレイヤー名には、英数字とアンダースコア（_）のみを使用してください。「+」や「$」などの記号は、コード内で名前として使用されるため避けてください。Kwikテンプレートのデフォルトのフォルダ名は `book` ですが、Finder (mac) または File explorer (win) から手動で変更可能です。

  ```
  Photoshop
    book
      page1.psd
  Solar2D
    App
      book
        assets/images/page1/*.png
        components/page1/layers/*.lua
  ```

<img src="{{< ref-img "./img/2025-07-18-12-18-24.png" >}}" width="1600" class="popup-image">


## Solar2D用 **Kwik editor**

Solar2D シミュレーター内の Kwik editor は、アニメーションやボタン、ビデオ/スプライトシートの置換などを作成するための、ノーコード/ローコードツールです。

- ページの編集

ブックを選択して、編集したいページに移動できます。

  <img src="{{< ref-img "./img/2024-11-15-14-45-58.png" >}}" width="1080" class="popup-image">

- コンポーネントの編集

例えば、レイヤーにアニメーションやボタンなどを追加できます。これらのコンポーネントやイベント（アクション）のプロパティを保存するたびに、エディタがプロジェクトのコード（luaファイル）を自動的に更新します。

以下の画像は、Linearアニメーションを作成するためにCandiceのレイヤーが選択されている状態です。

  <img src="{{< ref-img "./img/2024-11-15-14-51-09.png" >}}" width="1080" class="popup-image">

> 丸で囲まれたAとBの画像は、Kwik editorのヘルパーオブジェクトです。これを使用すると、レイヤーのアニメーション位置をAからBへと指定できます。Aをターゲットレイヤーの開始位置に、Bを終了位置までドラッグして配置してください。

> コードが更新されると、Solar2D simulator は自動的にリロードされます。

> [!primary] Kwik4 と Kwik5 の違い：Kwik4 では Solar2D プロジェクトを更新するためにコードのパブリッシュが必要でしたが、Kwik5 ではアニメーションやボタンなどのコンポーネントを編集する際にパブリッシュのプロセスは不要になりました。

### 複数のブック

以下のプロジェクト構造を使用して、マルチブックプロジェクトを作成できます。

```
Potoshop
  bookOne
        page1.psd
        page2.psd
        ..
  bookTwo
        page1.psd
        page2.psd
        ..
Solar2D
  App
    bookOne
    bookTwo

```

Kwik Exporter > 設定

<img src="{{< ref-img "./img/2025-07-18-12-13-32.png" >}}" width="600" class="popup-image">

- 新しいブック

  <img src="{{< ref-img "./img/2025-07-18-12-15-03.png" >}}" width="200" class="popup-image">

- 新規プロジェクト - {project name} - {book name}

Kwik Exporterを使用すると、各ブックのフォルダを一つずつ処理して、各ブックのPSDファイルの画像を書き出すことができます。そのため、Kwik Exporterを使用する際は、いずれか一つのブックフォルダを選択してください。


  <img src="{{< ref-img "./img/2024-11-22-12-48-30.png" >}}" width="600" class="popup-image">

  <img src="{{< ref-img "./img/2022-10-22-22-16-08.png" >}}" width="300" class="popup-image">

> [!primary] Kwik4 と Kwik5 の違い：Kwik5 では、各ブックを App フォルダに直接公開できます。一方、Kwik4 で本棚アプリを作成するには、バッチファイルを使用して build4 フォルダから各ブックのプロジェクトを App フォルダに集約する必要がありました。