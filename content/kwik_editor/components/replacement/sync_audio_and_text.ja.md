---
title: オーディオとテキストの同期
weight: 40
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 59dd77f7380233cf
translated_at: "2026-12-16"
---

TODO
- [x] ブック：置換 - [x] ページ：同期
    - alphabet.mp3
    - alphabet/a.mp3, b.mp3, c.mp3 - [x] ページ: snowman
    - assets/audios/sync/snowman 内の ohno
- [x] lingualSample - [x] page2: my_father_nice
      - sync/en, ja, pt, sp .mp3/.txt - [ ] 3ページ目：2つのsync2audioテキスト（i am a cat, my name is kwik） - [ ] 4ページ目：多言語による2つのsync2audioテキスト
- [ ] タイムコードの作成方法 - [audacity](../../../get_started/tools/audacity.md) - fountain script > lib/timecodes.lua
- [ ] TTSを使用してMP3を作成する方法 - https://ttsmaker.com/#google_vignette - https://ttsmp3.com/ - [ ] espeak ng - [ ] Open JTalk
- [ ] ブック: elevenlab


    ref

    - [dev/design/project_model/assets/audio.md](../../../dev/design/project_model/assets/audio.md)
    - [dev/design/project_model/components/sync_audio_text.md](../../../dev/design/project_model/components/sync_audio_text.md)
    - [dev/design/project_model/components/audio.md](../../../dev/design/project_model/components/audio.md)
    - [reference/ai/cms.md](../../../reference/ai/cms.md)
    - [reference/ai/audio/_index.md](../../../reference/ai/audio/_index.md)
       -  [reference/ai/audio/elevenlabs.md](../../../reference/ai/audio/elevenlabs.md)

オーディオとテキストの同期

{{<img src="./img/icons/repSyncColor_over.png" width="48" class="popup-image">}}

Sync Audio and Text Replacement ウィンドウでは、オーディオファイルの再生に合わせて単語をハイライトするテキストレイヤー（以下、Synced layer と呼びます）を設定できます。

同期されたレイヤーは指定されたフォントのネイティブテキストとしてレンダリングされます。プラットフォームによってテキストの表示が異なる場合があるため、ご注意ください。最終的なプロジェクトを対象のデバイスでテストしておくことを常に推奨します。PhotoshopからのテキストレンダリングがSolar2Dでどのように動作するかについての詳細は、[this posting](http://www.kwiksher.com/tutorials/understanding-the-sync-feature/ )をご確認ください。

Sync機能を追加したいレイヤーを選択し、Sync audio and text replacementをクリックしてください。エディタにはデフォルト値としてsentence.mp3とsentence.txtが表示されますので、ご自身の.mp3と.txtファイルに置き換えてください。

{{<img src="./img/2025-02-26-15-30-10.png" width="1600" class="popup-image">}}


- Properties

  ```lua
  target = NIL,
  autoPlay     = true,
  delay        = NIL,
  fadeDuration = 1000,
  speakerIcon  = true,
  wordTouch    = true
  ```

{{<img src="./img/2025-02-26-15-31-50.png" width="600" class="popup-image">}}

  ### speackIcon: true

    when enabled, will show an audio icon at the side of the text. Clicking the button will start the narration/sync. This is a good option to test the project when the correct buttons to start the sync are not created yet.

> 独自のボタンを使用してSyncを開始する場合は、そのレイヤーがSynced（テキストが表示されているレイヤー）よりも下のレイヤーにあることを確認してください。


- オーディオプロパティ

  ```lua
  filename = "sync/sentence.mp3",
  channel = 2,
  volume  = 10,
  ```

{{<img src="./img/2025-02-26-15-32-08.png" width="400" class="popup-image">}}

- テキストプロパティ

    ```lua
    filename        = "sync/sentence.txt",
    font         = NIL,
    fontColor   = { 0,0,1 },
    fontColorHi = { 1, 1, 0 },
    fontSize    = 36,
    language    = NIL,
    padding     = 10,
    readDir     = "leftToRight",
    sentenceDir = "sync/sentence", -- wordTouch
    ```

{{<img src="./img/2025-02-26-15-32-24.png" width="400" class="popup-image">}}


  * デフォルトのフォントは**ネイティブシステムフォント**です

  * padding: 単語間のピクセル単位の余白

  * readDir: 西欧言語は左から右へ読みます

    If RightToLeft, it will prepare the Sync feature to work with non-standard Western languages.

  * frontColorHi: テキストのハイライトカラー

    it captures the color to be used when the words highlight. Enter the RGB value or use the button to capture a color from your computer color picker.


1. Audio Properties内の**_filename**ラベルをクリックして、オーディオファイルを選択します

アセットのオーディオ同期テーブル内のテキストと同期させるオーディオを、選択することができます。

**.mp3** ファイルを選択してください

     {{<img src="./img/Screenshot 2025-02-26 at 15.40.54.png" width="1600" class="popup-image">}}

2. テキストプロパティ内の **_filename** ラベルをクリックします

     sync/alphabet.txt is selected, and the time codes in it are listed in the table

      {{<img src="./img/Screenshot 2025-02-26 at 15.46.17.png" width="1600"  class="popup-image">}}


     {{<img src="./img/2025-02-26-16-40-49.png" width="1600" class="popup-image">}}

   * name: 1つのフレーズの名前。例えば "I am" の場合は、スペースを "_" に変換して "i_am" とします。"," や "-" などの記号は使用しないでください。 * start: 開始時間（秒単位） * out: 終了時間（秒単位） * dur: 遅延時間 * file: 各単語ごとの個別のオーディオファイル。詳細は下記の **word clicking** を参照してください。 * action: 単語がハイライトされるたびに、異なるアクションを実行します。

各単語がオーディオファイル内で「発音」されるタイミングを秒単位のタイムコードで入力してください。開始位置と終了位置の両方を入力する必要があります。

> 入力にはA-Zおよび0-9の文字のみを使用してください。一部の東アジア言語によるテストによって、プロジェクトファイルが破損しました。

> タイムコード用にAudacityファイルをインポートした後、テーブルにすべてのラベルの単語とその位置が正しく表示されていることを確認してください。表示されていない場合、最終的なコードにエラーが発生する可能性があります。詳細については、以下のWorking with Audacityをご参照ください。


 #### Word Touch

  * wordTouch: true

     if word clicking is not enabled, the field File will become empty. This is to avoid automatic entry of Eastern languages that may corrupt the project file (XML is not compatible with them).

     In order to facilitate this process, you can use Audacity (free software) to set labels and time codes to be imported into Kwik. If you do it, simply click the Import from Audacity button and import your label file.

     it allows users to click words and hear individual audio files for each word (an auto animation happens also when you click the word). If you enable this, besides having the audio file containing the full text content, you must have individual files for each word.

例えば、テキストが「I love you」の場合、同じプロジェクトフォルダ内に「i.mp3」、「love.mp3」、「you.mp3」の3つのファイルを用意する必要があります（Kwikが自動的にインポートします）。

多言語プロジェクトを作成しており、「I love you」というテキストが英語設定（英語の言語IDを「en」としている場合）の時にのみ表示されるように設定しているなら、オーディオファイルの名前は「en_i.mp3」、「en_love.mp3」、「en_you.mp3」とする必要があります。

* この機能で利用できるファイル形式は、mp3のみです。
* ファイル名はすべて小文字です

「my father is nice」の場合、「my」、「father」、「nice」の各単語がハイライトされ、クリックするとそれぞれの音声ファイルが再生されます。「is」については、音声ファイルが空に設定されているため（クリックしても再生する独立した音声がないことを意味します）、単語クリックの対象にはなりません。

"A B C" を使用するには、a.mp3、b.mp3、c.mp3 を用意する必要があります。

{{<img src="./img/2025-02-26-16-52-38.png" width="300" class="popup-image">}}

