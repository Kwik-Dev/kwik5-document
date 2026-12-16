---
title: "ワークフロー"
chapter: true
weight: 1
cascade:
  build:
    render: never
    list: never
    publishResources: false
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e1a0752ec446352c
translated_at: "2026-12-16"
---

マーケティング・制作・デプロイ

## TODO ストーリーテリング

https://kwiksher.com/doc/design/learning/visualstorytelling/


## TODO Kwiksher メッセージ
- https://kwiksher.com/doc/design/
- https://kwiksher.com/doc/design/overview/

## TODO Solar2D と Kwik を使用した開発

ワークフローの概要

- アプリの計画と設計、そして開発プロセスを構築しましょう

  - （検討事項）[Spec-Driven Development?](https://github.com/github/spec-kit) のような手法について
    - 仕様 / タスク / 実装

- フェーズ I: アプリのリソース作成

    Photoshop: kwik exporter

    Assets
    - オーディオ
    - 画像
    - パーティクル
    - スプライト
    - サムネイル
    - ビデオ
    - www

- フェーズ II: Solar2D Simulator

    implementation with kwik editor

    optimization
    - 共有アセット
    - PNGからJPEGへの変換

    orchestration - bookshelf

    analytics and monetization

- フェーズ III: Solar2D Simulator - リリース

デプロイ
    - [build.settings](https://docs.coronalabs.com/guide/distribution/buildSettings/index.html)
    - config.lua
    - main.lua
    - アプリのアイコン
    - スプラッシュ画面 / ローンチ画面
    - bookshelf サーバー

テスト

App Store
    - 説明
    - スクリーンショット
    - 動画

リリース
    - アルファ
    - ベータ版
    - プロダクション

- [マーケティング](https://kwiksher.com/doc/design/marketing/) - ウェブページ - [プロモーション](https://kwiksher.com/doc/design/submitting/promotion/) - [インスピレーション](https://kwiksher.com/doc/design/inspired_by_others/)


---

ref: https://www.theknowledgeacademy.com/blog/game-development-process/


1) プリプロダクション工程

   - ゲームのコンセプト立案： - 市場調査およびターゲット層の分析 - ゲームデザインドキュメント（GDD）の作成 - ゲームコンセプトアートの開発およびビジュアルスタイリング

2) 制作フェーズ

   - プロトタイピング - アセット作成 - プログラミング - レベルデザイン - 品質保証 (QA)


3)  ポストプロダクション工程

      - ゲームのブラッシュアップと最適化
      - プレイテストとイテレーション
      - ゲームアセットの最終仕上げ


ゲーム開発プロセスにおけるベストプラクティス

  - 円滑なコミュニケーション - アジャイル開発 - 定期的なプレイテスト - バージョン管理 - ドキュメント作成 - 品質保証 - 反復的な開発