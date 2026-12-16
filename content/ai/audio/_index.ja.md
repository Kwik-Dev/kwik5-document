---
title: (TODO) オーディオ
weight: 40
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 9706bea65f3216c4
translated_at: "2026-12-16"
---

オーディオファイルの取得方法

- 長い
- 短縮版
- 音声、タイムコード、テキストの同期

## AI

- TODO Suno

https://suno.com/home

- TODO ElevenLabs

https://elevenlabs.io/music

- TODO Adobe

https://www.adobe.com/products/firefly/features/sound-effect-generator.


SFXおよび音楽のサービスは、一般的に**ライブラリ/検索**（既存のアセット用）と**ジェネレーティブ**（新しいアセットの作成用）の2つのカテゴリーに分類されます。

ご紹介いただいたサービスの検索/ライブラリ機能および生成機能における、APIの対応状況をまとめた一覧表です。

| サービス | 主要カテゴリ | **生成**用API | **検索/ライブラリ**用API | 備考 |
| :--- | :--- | :--- | :--- | :--- |
| **Freesound.org** | 効果音 / ライブラリ | いいえ | **[ ] はい** | キーワードやコンテンツ分析に基づいた、効果音の検索、ブラウジング、および取得を行うための包括的なAPIを提供します。 |
| Unity Asset Store | 効果音 & BGM / ライブラリ | いいえ | はい（エディタ内） | Unity Editor専用のサーチプロバイダーを使用することで、検索機能をプログラムから操作できます。 |
| **ElevenLabs** | ボイス/SFX / ジェネレーティブ | **[ ] はい** | いいえ（ライブラリ） | 主にテキスト読み上げ（TTS）およびテキストからの効果音（SFX）生成に特化したAPIです。既存のSFXパブリックライブラリを検索するためのAPIは提供していません。 |
| Audo.ai | オーディオ処理 | いいえ | いいえ | このAPIは**ノイズ除去**と音声のエンハンスメント（音質向上）を目的としたものであり、音楽や効果音のライブラリを生成したり検索したりするためのものではありません。 |
| AIVA | ミュージック / ジェネレーティブ | はい | 未確認 | パラメータに基づいた音楽生成に特化しています。APIアクセスは主に生成を目的としています。公開検索APIについては、明文化されたドキュメントはありません。 |
| **Soundraw** | ミュージック / ジェネレーティブ | **[ ] はい** | **[ ] はい（基準に適合）** | パラメータ（ジャンル、ムードなど）に基づいてオリジナル楽曲を生成するAPIです。条件を指定してオリジナルコンテンツを検索する機能として機能します。 |
| **Mubert** | ミュージック / ジェネレーティブ＆ライブラリ | **[ ] はい** | **[ ] はい** | 生成AI API（Text-to-Music、Image-to-Music）と、ジャンル、ムード、BPMで絞り込み可能な厳選されたライブラリの両方を提供します。 |
| Amazon Polly | 音声 / ジェネレーティブ | はい | いいえ | Text-to-Speech (TTS) API。音楽や効果音（SFX）ライブラリを検索するためのAPIはありません。 |
| Google Gemini/TTS | 音声 / ジェネレーティブ | はい | いいえ | Gemini API または Cloud TTS によるテキスト読み上げ（TTS）に対応しています。なお、音楽や効果音（SFX）ライブラリを検索するための API は用意されていません。 |

**主なポイント：**

* **既存のSFX/サウンド**を探すには、検索APIを備えた**Freesound.org**が主要なサービスとなります。
* 条件を指定して検索できる**ジェネレーティブミュージック**については、**Soundraw**と**Mubert**の両方がAPIを提供しています。
* **Mubert**は、音楽の**生成**と、厳選されたトラックの**検索・フィルタリング**の両方を提供しているという点で非常にユニークです。

## [Pythonでテキストを音声に変換する方法](https://thepythoncode.com/article/convert-text-to-speech-in-python)

- gTTS
- pyttsx3
- OpenAI
- Hugging Face Transformers

----

TTS
- https://elevenlabs.io/text-to-speech
- https://ttsmaker.com/#google_vignette

    ```
    私の 父さん は すてき
    ```
    =>  ttsmaker-file-2025-2-26-10-52-48.mp3
    mv TTS/ttsmaker-file-2025-2-26-10-52-48.mp3 Solar2D/kwik-editor-proj/Solar2D/App/lingualSample/assets/audios/sync/ja/my_father_is_nice.mp3

- https://ttsmp3.com/


オンライン

- [ElevenLabs](https://elevenlabs.io/text-to-speech)

オフライン

- [espeak ng](https://github.com/espeak-ng/espeak-ng)

  - https://www.rcnp.osaka-u.ac.jp/~kohda/linux/espeak.html

    ```
    sudo apt install espeak
    $ espeak -v +f3 -s 140 "Hello World!"
    ```

- Open JTalk

    - [Mozilla TTS (Tacotron2) を使って日本語音声合成](https://qiita.com/tset-tset-tset/items/7b388b0536fcc774b2ad)
    - [漢字をひらがな・カタカナ・ローマ字に変換！mecab-unidic-NEologdを活用したPythonパッケージの紹介](https://tech.morikatron.ai/entry/yakinori_kanji2kana_alphabet)
    - [Open-JTalkで萌え萌え💕イングリッシュトレーニング](https://alis.to/sphiarno-88/articles/2xA5JmOAAyv6)
    - [Open JTalkの読み上げ用に文章中の英単語をカタカナに変換する](https://mackro.blog.jp/archives/8479732.html)