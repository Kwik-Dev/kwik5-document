---
title: "Dev memo"
chapter: true
weight: 200
cascade:
  build:
    render: never
    list: never
    publishResources: false
translation: pending
translation_note: English body; Japanese pending
---

## Xcode

> develop it as an iOS plugin that supports Simulator.

  - [Cloud Signing](https://tech.codmon.com/entry/2024/12/06/000000)
  - [Flutterアプリ(iOS)へ、Cloud-managed certificatesで署名して、GitHub Actions経由で配信する ](https://zenn.dev/welchi/articles/flutter-ios-ci-cd-xcode-cloud)
  - [Xcode14時代の証明書管理のベストプラクティス](https://qiita.com/ykyouhei/items/af728232ce1950b2c2de)
    - xcodeのAutomatically manage signing
      - 個人のAppleIDを組織のApple Developer Programに招待
    - Distribution Profile
      - ローカル
        AppStoreConnectの「User and Access」 > Access to Cloud Managed Distribution Certificate」にチェック
      - CI/CDサービスでの利用
        Admin権限のAPIキーを発行

  - [Apple Developer Programに開発メンバーを追加する方法](https://www.zaico.co.jp/engineer/apple-developer-program-howto-add-member/)
  - [Xcode Cloudの導入〜App Store Connectへアップロードする手順](https://qiita.com/sakes9/items/18474a06ce5f67c31f24)


  Solar2D Plugin submission
  - https://docs.coronalabs.com/native/plugin/index.html
    - https://docs.coronalabs.com/native/plugin/submission.html

  platform/resources
    pluginLocatorCustomURL

    https://docs.coronalabs.com/native/hostedPlugin.html



## layout

https://webkit.org/blog/2518/state-of-web-inspector/

- Toolbar
- Navigation bar
- Activity viewer
- Dock controls
- Navigation slider
- Quick console
- Content browser
- Details sidebar

https://wonderunit.com/storyboarder/
- Brush tools
- Sketch Pane
- Board Drawer
- Edit in photoshop
- Meta data anel

<img src="{{< ref-img "./img/2024-05-13-10-21-57.png" >}}" width="1080" class="popup-image">

