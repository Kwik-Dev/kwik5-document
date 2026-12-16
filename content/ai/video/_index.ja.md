---
title: (TODO) ビデオ
weight: 50
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f0a0b93189e7ab01
translated_at: "2026-12-16"
---

ビデオファイルの取得方法


- [x] Kwik Exporter の main.lua にバグがあります
- [ ] バグ 'App.LULU.assets.model' が見つかりません：
- [ ] バグ：別のブックを選択する際にアセットが表示されません
- [x] インストーラーシェル内の kwik editor ポートレート
- アセットテーブルからビデオを選択した際、bug url が空になります
    - [ ] model.properties.filename = "sprites/"..asset.name
- [ ] バグ save.lua:69: 'pairs' の引数 #1 が不正です（table が必要ですが、nil が渡されました）
- [x] ボタンの onTap でアクションが選択できないバグがありますか？
- [x] バグでしょうか？作成ボタンのデフォルト設定はタッチになっていますか？

## 1. 生成プロセス

- 画像、およびLLMへのプロンプト用テキスト
- 出力：生成された .png/.mp4 ファイル

### オリジナル

{{IMG}}

### Sora - 頭部の向き

```
Change the girl's head orientation so she is looking straight at the camera. Her eyes should look directly forward with a soft, gentle expression, maintaining the orginal hat and face.
```

{{IMG}}



### Photoshopの自然なフィルター：スーパーズーム

{{IMG}}


### Photoshopの生成拡張とインペインティング

```
full body shot of a 19 centrtury europian red long dressed chidlren
```

「Long sleeves」を使用した生成的な拡張とインペインティング

{{IMG}}


白い地球のプリントが入った長袖

{{IMG}}


### フレームパックを複製

```
A white ball is shining brightly and a girl smile with surprise
```

{{IMG}}


### Kwik5 デモの最終選考

{{IMG}}


```
A girl pets her kitten
```

{{IMG}}


----

## 2. Photoshopを使用したレベルデザインのプロセス - Kwik Exporter

  - .psd ファイルから、Solar2D 用の .png および .lua ファイルを出力します


{{IMG}}


### レイアウト

  - safearea (1920x1280) iPhoneX 2776x1440 - cat レイヤー

{{IMG}}


### Kwik Exporter

{{IMG}}


## 3. Solar2D シミュレーターでのコード実行 - Kwik editor

  - .lua、.png、.mp3、.mp4など — 出力：iOS/Androidアプリ

{{IMG}}

----

付録

- [Creative Cloud 個人向けプラン](https://helpx.adobe.com/firefly/get-set-up/learn-the-basics/generative-credits-faq.html#monthly-generative-credits)



  - Creative Cloud Single App => スタンダード 500 クレジット/月

    https://www.adobe.com/products/firefly/plans.html

- Replicate > framepack デフォルト 3 秒、Replicate での実行コスト $0.42

https://replicate.com/zsxkib/framepack?prediction=v82r69jz35rj20cqrf2ac0y37g

両方のセクションを完了するのに、合計75秒（約1分15秒）かかります。

> 現時点では、Replicate.comの公開モデルは、リファレンス画像を塗りつぶしのソースとして使用するインペインティングには対応していません。

----

https://replicate.com/zsxkib/mimic-motion?prediction=6awct52449rj60cqx4cak9tarw