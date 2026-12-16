---
title: Open JTalk
weight: 50
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 6b16f678d88220cc
translated_at: "2026-12-16"
---

配列内のテキストを日本語に変換し、**Open JTalk** を使用して各エントリーの MP3 ファイルを作成するには、以下の手順に従ってください。

インストール

- Ubuntu/Debian (WSL2)

    ```
    sudo apt update
    sudo apt install open-jtalk open-jtalk-mecab-naist-jdic hts-voice-nitech-jp-atr503-m001
    ```

- macOS

    ```
    brew install open-jtalk
    ```

---

### Please provide the text you would like me to translate.
Please provide the English text you would like me to translate.
```python
text_with_timestamps = [
    (0, 1.6, "待って。誰だった？"),
    (2.6, 4.2, "その男は誰？"),
    (5.2, 9.6, "彼女は身を乗り出し、唇がほとんど彼の耳に触れるほど近づいて囁く。"),
    (10.6, 11, "囁く。"),
    (41.8, 42.2, "しまったしまったしまった。")
]
```

---

### 2. **Open JTalkをインストールする**
まだ Open JTalk をインストールしていない場合は、以下の手順に従ってください。

#### Ubuntu/Debianの場合：
```bash
sudo apt update
sudo apt install open-jtalk open-jtalk-mecab-naist-jdic hts-voice-nitech-jp-atr503-m001
```

#### macOS（Homebrewを使用する場合）:
```bash
brew install open-jtalk
```

---

### 3. **スクリプトの準備**
Open JTalkを使用してMP3ファイルを生成するための、以下のPythonスクリプトを保存してください：

```python
import os

# Translated text with timestamps
text_with_timestamps = [
    (0, 1.6, "待って。誰だった？"),
    (2.6, 4.2, "その男は誰？"),
    (5.2, 9.6, "彼女は身を乗り出し、唇がほとんど彼の耳に触れるほど近づいて囁く。"),
    (10.6, 11, "囁く。"),
    (41.8, 42.2, "しまったしまったしまった。")
]

# Path to Open JTalk voice file (adjust as needed)
voice_path = "/usr/share/hts-voice/nitech-jp-atr503-m001/nitech_jp_atr503_m001.htsvoice"

# Output directory for MP3 files
output_dir = "output_audio"
os.makedirs(output_dir, exist_ok=True)

# Generate MP3 files
for i, (start, end, text) in enumerate(text_with_timestamps):
    # Save text to a temporary file
    text_file = f"temp_{i}.txt"
    with open(text_file, "w", encoding="utf-8") as f:
        f.write(text)

    # Output WAV file
    wav_file = os.path.join(output_dir, f"output_{i}.wav")

    # Run Open JTalk command
    os.system(f"open_jtalk -x /var/lib/mecab/dic/open-jtalk/naist-jdic -m {voice_path} -ow {wav_file} {text_file}")

    # Convert WAV to MP3 using ffmpeg
    mp3_file = os.path.join(output_dir, f"output_{i}.mp3")
    os.system(f"ffmpeg -i {wav_file} -vn -ar 44100 -ac 2 -b:a 192k {mp3_file}")

    # Clean up temporary files
    os.remove(text_file)
    os.remove(wav_file)

    print(f"Generated: {mp3_file}")
```

---

### 4. **スクリプトを実行する**
1. スクリプトをファイル（例：`generate_audio.py`）に保存してください。
2. スクリプトを実行： ```bash python3 generate_audio.py ```

---

### 5. **出力**
このスクリプトは、`output_audio`ディレクトリ内にある各テキストエントリに対してMP3ファイルを生成します。各ファイルには、`output_0.mp3`、`output_1.mp3`といった名前が付けられます。

---

### 備考：
- WAVからMP3への変換を行うために、**ffmpeg**がインストールされていることを確認してください。 ```bash sudo apt install ffmpeg # On Ubuntu/Debian brew install ffmpeg # On macOS ```
- 別の音声ファイルを使用している場合は、`voice_path` 変数を調整してください。
- Open JTalkの出力は、機械的な音声に聞こえる場合があります。より自然な日本語のTTSをご希望の場合は、**Google Text-to-Speech**や**VoiceText**の使用をご検討ください。