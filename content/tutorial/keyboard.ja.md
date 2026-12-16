---
title: キーボード
weight: 30
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e8d1289cf173183c
translated_at: "2026-12-16"
---

## キーボード



このチュートリアルのデモファイルは、http://www.amoraleite.comのオーナーであるLeonardo Amora氏によって作成されました。ソースファイルはこちらからダウンロードできます。Kwik5に対応して更新されました。

> - [ ] TODO zip
* https://www.kwiksher.com/tutorials/Kwik5/Keyboard.zip

ユーザーがボタン1、2、または3をクリックして、Tip: 33133211 の数字と一致させると、「You Won!!」と表示されます。

> 数字やアルファベットを追加して、完全なソフトウェアキーボードとして拡張することも可能です。

{{<img src="./img/snapshot 0386.jpg" width="400"  class="popup-image">}}

PSDのサイズが1920x1080に更新されました。Photoshop/Keyboarフォルダ内のpage1.pstをご確認ください。

## ダイナミックテキストと変数

テキストレイヤーを有効にして、変数の値を表示させましょう。

* **Texto** レイヤーは変数 **LCD** に関連付けられています。これは、ユーザーがボタンをクリックした際に LCD レイヤーに表示される数値です。
* **txtodica** レイヤーは変数 **numDica** に関連付けられています。これは Tip: layer の数値です。

### 変数を作成

Varアイコンをクリックしてください

{{<img src="./img/icons/variables.png" width="64" class="popup-image">}}

{{<img src="./img/2024-10-31-12-45-09.png" width="600" class="popup-image">}}

* LCD

    1. 名前としてLCDを入力し、Continueを押してください
    2. "string" を選択

    {{<img src="./img/2024-10-31-19-12-13.png" width="400" class="popup-image">}}

    {{<img src="./img/2024-10-31-19-14-04.png" width="400" class="popup-image">}}

    * 名前: LCD
    * isAfter: false
    * isLocal: true
    * isSave: true
    * Value: ""

> Kwik4ではFormulaやBooleanが使用されていましたが、Kwik5ではstringのみを使用します。

* numDica

    * 名前:numDica
    * isAfter: false
    * isLocal: true
    * isSave: true
    * Value: ""

    {{<img src="./img/2024-10-31-19-19-08.png" width="600" class="popup-image">}}

### テキストの動的置換
変数を **Textto** と **textodica** レイヤーに割り当てます

1. **"textodica"** レイヤーを選択してください
2. Replacements > Dynamic Text をクリック

{{<img src="./img/icons/toolLayer_over.png" width="64" class="popup-image">}} {{<img src="./img/icons/repDynColor_over.png" width="64" class="popup-image">}}

{{<img src="./img/2024-10-31-19-21-46.png" width="400" class="popup-image">}}

* TexttoはLCDに関連付けられています

{{<img src="./img/2024-11-01-13-02-55.png" width="1080" class="popup-image">}}

* **textodica** レイヤーは numDica に関連付けられています

{{<img src="./img/2024-11-01-13-01-37.png" width="1080" class="popup-image">}}

## 外部コード - createDica.lua

{{<img src="./img/icons/addCode_over.png" width="64" class="popup-image">}}

numDicaに値を代入します。値はランダムな8桁の数字です。

```lua
UI.numDica = math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)
```

```lua
function M:createDica(UI)
  local value = math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)..math.random(1,3)
  textodica_dynamictext:update(value)
  --
  -- hide Win
  --
  local obj    = UI.sceneGroup[_Win]
  obj.isVisible = false
end
```

> - [ ] kwik editor 内の extCode/extLib GUI

1. AddCodeアイコンをクリックしてください

{{<img src="img/2024-11-04-12-15-42.png" width="400"  class="popup-image">}}

VS Code で App/uiHandler.lua を開きます

{{<img src="./img/2024-11-04-12-39-42.png" width="600" class="popup-image">}}

   ```lua
   local parent,root, M = newModule(...)

   function M:init(UI)
   end

   function M:create(UI)
   end
   ...
   ...
   return M
   ```



2. uiHandler.lua を編集

   - 外部ライブラリとして「keyboard.mycode module」をmycodeとして読み込み、外部コードとして「UI.mycode:createDica(UI)」をcreate()関数に追加します。

   ```lua
   local parent,root, M = newModule(...)

   M.libs = {
     {name="mycode", value = "keyboard.mycode"}
   }

   function M:init(UI)
      print("book name is", UI.props.name)
      for i, v in next, self.libs do
        UI[v.name] = require(parent..v.value)
      end
   end

   function M:create(UI)
      UI.mycode:createDica(UI)
   end
   ```

{{<img src="./img/2024-11-04-12-33-19.png" width="600" class="popup-image">}}


## ボタン

OKボタンを押すと、LCDの変数がnumDicaの変数と一致しているか確認します。Clearボタンは入力を消去します。ユーザーは1、2、3の各ボタンをクリックして、LCDの値をnumDicaの値と一致させます。

{{<img src="./img/icons/intButtonColor_over.png" width="64" class="popup-image">}}

| 名前 | イベントタイプ | 終了 | オブジェクト |
|:------|:------|:------|:------|
| 承知いたしました。翻訳の準備ができています。テキストをお送りください。 | タッチ | OK | ウィジェットボタン |
| N0x | タップ | Please provide the text you would like me to translate. | 画像をディスプレイ |

---
### OKボタン

「ok」レイヤーをボタンとして設定し、ボタンのアクションでLCDの値がnumDicaと一致するかどうかを判定します。

それでは、Kwikエディタで "__if" 文、「Show Win」アクション、「end」文を作成してみましょう。

```lua
if LCD == numDica then
    Show Win
end
```

1. "ok" レイヤーを選択し、Interactions > Button アイコンの順にクリックします

{{<img src="./img/2024-11-05-12-00-25.png" width="1080" class="popup-image">}}

2. "over" プロパティをクリックし、layerTable から "OkDown" レイヤーを選択します。これにより、over フィールドの値が "OkDown" に設定されます。

{{<img src="./img/2024-11-05-12-02-37.png" width="600" class="popup-image">}}

    In Photoshop, make sure the over layer for pressing down should be under ok button.

{{<img src="./img/2024-11-05-15-59-17.png" width="400" class="popup-image">}}

App/keyboard/components/page1/index.lua

   ```lua
     {
        OkDown = {
        }
      },
      {
        ok = {
          class={ "button", }  }
      },
   ```

3. "onTap" プロパティをクリックしてアクションを作成します

{{<img src="./img/2024-11-05-12-06-43.png" width="600" class="popup-image">}}

4. アクション名に **"onOK"** と入力し、Continue をクリックしてください

{{<img src="./img/2024-11-05-12-11-36.png" width="600" class="popup-image">}}

5. Controls > Condition > __if を選択します

    the difference between "__if" and "__if_"

    ```lua
    {{#__if}}
    if {{exp1}}  {{exp1Op}} {{exp1Comp}} {{exp2Cond}}  {{exp2}}  {{exp2Op}} {{exp2Comp}} then
    {{/__if}}

    {{#__if_}}
    if {{condition}} then
    {{/__if_}}
   ```

      {{<img src="./img/2024-11-05-12-41-33.png" width="1080" class="popup-image">}}

   * __if
    * A1_: UI:getVariable("LCD")
    * A2_Operand: ==
    * A3_: UI:getVariable('numDica')

> 文字列の値が必要な場合は、tostring("value") または 'your string" を使用してください。

    * AB_Condition: nil
    * B1_: ""
    * B2_Operand: ""
    * B3_: ""

          nil or make it empty if you don't need the second B1, B2_Oprand, B3_

    {{<img src="./img/2024-11-05-12-53-01.png" width="600" class="popup-image">}}

> Kwik4ではUI table内にローカル変数が保持されていましたが、Kwik5ではすべての変数参照がUI.variablesテーブルに集約されています。値を取得するには **UI:getVariable('name')** を使用してください。

6. 左下の**Save**ボタンをクリックしてください

7. __if 文については、右下の **"Save"** ボタンをクリックしてください

{{<img src="./img/2024-11-04-13-44-56.png" width="400" class="popup-image">}}


    condition.__if is added

{{<img src="./img/2024-11-05-12-55-46.png" width="600" class="popup-image">}}

1. ActionCommandViewから、**Layer > showHide**を選択します。

     {{<img src="./img/2024-11-05-13-07-36.png" width="1080" class="popup-image">}}

   * _target: **Win** * hide: **false** * toggle: **false**

     click "_target" property to select "Win" layer from layerTable

     {{<img src="./img/2024-11-05-13-11-13.png" width="1080" class="popup-image">}}

     save it

     {{<img src="./img/2024-11-05-13-40-10.png" width="400" class="popup-image">}}

1. ActionCommandViewから、**Condition > _end** を選択します。

> これはif文の終了ステートメントです。

     save it

     {{<img src="./img/2024-11-05-13-51-33.png" width="600" class="popup-image">}}

1. **onOK** アクションを実行するための保存ボタンは、画面下部の中央に配置されています。

{{<img src="./img/2024-11-04-13-46-32.png" width="600" class="popup-image">}}


1. **onTapを「onOK」として作成しました。** これは「ok」レイヤー用の新しいボタンです。保存してください。

{{<img src="./img/2024-11-05-14-03-11.png" width="1080" class="popup-image">}}


OKボタンが作成されました

{{<img src="./img/2024-11-05-15-17-26.png" width="400" class="popup-image">}}

----
### クリアボタン

LCD変数を空の文字列にクリアします。

* クリアボタン
* onTap: onClear
* 変数の編集
    * LCD
    * Value: ""
    * 型: string

{{<img src="./img/2024-11-05-15-22-23.png" width="1080" class="popup-image">}}

----
### 1、2、3ボタン


{{<img src="./img/2024-11-04-12-44-12.png" width="1080" class="popup-image">}}

N01、N02、N03ボタンのアクションを作成するために kwik editor を使用します。アクションは次のようにレンダリングされ、checkLCD 関数によって LCD 変数が更新されます。なお、checkLCD は keyboard.mycode ライブラリにロードされている関数です。

```lua
function M.checkLCD(value)
  if string.len(value) > 7 then  --check if string lenght is larger than 8 (maximum number to be displayed in the LCD
    return string.sub(value, -7) -- shows the last 8 digits of the string only
  end
  return value
end

function M:onButton1(UI)
  local value = UI:getVariable(_LCD)
  value = self.checkLCD(value.."1")
  Texto_dynamictext:update(value)
end
```

1. ON1 レイヤーを選択
1. クリック操作 > ボタン
1. onTapプロパティをクリック

アクションの作成または選択を行うためのコンテキストメニューを表示します。

{{<img src="./img/2024-11-04-13-07-46.png" width="400" class="popup-image">}}

1. **"New"** をクリックします
1. 新しいアクション名を入力し、Continueをクリックしてください

    - name: onN01

{{<img src="./img/2024-11-04-13-09-29.png" width="600" class="popup-image">}}

{{<img src="./img/2024-11-04-13-10-30.png" width="400" class="popup-image">}}

1. ActionCommandViewから、**Controls > Variable**を選択します。

     {{<img src="./img/2024-11-04-13-36-58.png" width="1080" class="popup-image">}}

以下の値を editVar プロパティに設定してください。

   * 変数の編集
     * ターゲット: LCD
     * Value: UI.mycode.checkLCD(value..'1')
     * タイプ: 関数

1. "_target" プロパティをクリックして Variable Table を開き、**"LCD"** を選択してください。

{{<img src="./img/2024-11-04-13-35-55.png" width="800" class="popup-image">}}

1. _target に "LCD" を設定した後、値のテキストフィールドをクリックしてください

このチュートリアルに従って、上記の値を手動でコピーし、テキストフィールドに貼り付けてください。

{{<img src="./img/2024-11-04-13-39-40.png" width="800" class="popup-image">}}


2. editVarを実行するには、右下の**"Save"**ボタンをクリックしてください。

{{<img src="./img/2024-11-04-13-44-56.png" width="400" class="popup-image">}}


1. onN01アクションを保存するには、画面下部中央の保存ボタンをクリックしてください。

{{<img src="./img/2024-11-04-13-46-32.png" width="600" class="popup-image">}}


N02およびN03レイヤーに対して、onTapアクションを持つボタンを再度作成してください。または、N01のアクションをコピー＆ペーストし、onN01_copiedの名前をonN02、onN03に変更しても構いません。

 - 2番目のボタンについては、

value: UI.mycode.checkLCD(value..**'2'**)

- 3番目のボタンについては、

value: UI.mycode.checkLCD(value..**'3'**)

{{<img src="./img/2024-11-06-12-06-31.png" width="200" class="popup-image">}}

{{<img src="./img/2024-11-06-12-05-39.png"  width="800" class="popup-image">}}


または、VS CodeでonN01アクションの内部コードを編集して、N02とN03にも対応させることも可能です。

  ```lua
  function command:execute(params)
    local UI         = params.UI
    local sceneGroup = UI.sceneGroup
    local layers      = UI.layers
    local event      = params.event

    print("onN01.target")
    printKeys(event.target) -- N01, N02, N03

    local handlers = {}
    handlers["N01"] = function(value) return UI.mycode.checkLCD(value.."1") end
    handlers["N02"] = function(value) return UI.mycode.checkLCD(value.."2") end
    handlers["N03"] = function(value) return UI.mycode.checkLCD(value.."3") end
    --
    AC.Var:editVar(UI, "LED",  handlers[event.target.name])
  end
  ```


完了しました！