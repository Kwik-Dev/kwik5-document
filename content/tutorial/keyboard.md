---
title: Keyboard
weight: 30
---

## Keyboard



The demo file in this tutorial was created by Leonardo Amora, owner of http://www.amoraleite.com You can download the source files here. Updated for Kwik5

> - [ ] TODO zip
* https://www.kwiksher.com/tutorials/Kwik5/Keyboard.zip

User clicks the button 1, 2 or 3 to match the number at Tip: 33133211 and You Won!! is displayed

> you can extend it, as adding 4, 5, 6,,,0 or alphabets characters to make it a full software keyboard!

{{<img src="./img/snapshot 0386.jpg" width="400"  class="popup-image">}}

The psd size is updated for 1920x1080. See page1.pst in Photoshop/Keyboar folder.

## Dynamic Text & Variables

let's enable a text layer to display the value of a variable.

* **Texto** layer is associated with variable **LCD**. this is the number appearing at the LCD layer when user clicks the button.
* **txtodica** layer is associated with variable **numDica**. this is the number at Tip: layer

### Create variables

click the Var icon

{{<img src="./img/icons/variables.png" width="64" class="popup-image">}}

{{<img src="./img/2024-10-31-12-45-09.png" width="600" class="popup-image">}}

* LCD

    1. input name as LCD then press Conitnue
    2. select "string"

    {{<img src="./img/2024-10-31-19-12-13.png" width="400" class="popup-image">}}

    {{<img src="./img/2024-10-31-19-14-04.png" width="400" class="popup-image">}}

    * Name:LCD
    * isAfter: false
    * isLocal: true
    * isSave: true
    * Value: ""

      > Formula/Boolean was used in Kwik4. Kwik5 just uses string.

* numDica

    * Name:numDica
    * isAfter: false
    * isLocal: true
    * isSave: true
    * Value: ""

    {{<img src="./img/2024-10-31-19-19-08.png" width="600" class="popup-image">}}

### Dynamic Text Replacement
Let's assign the variables to **Textto** and **textodica** layer

1. Select **"textodica"** layer
2. Click Replacements > Dynamic Text

   {{<img src="./img/icons/toolLayer_over.png" width="64" class="popup-image">}}
   {{<img src="./img/icons/repDynColor_over.png" width="64" class="popup-image">}}

   {{<img src="./img/2024-10-31-19-21-46.png" width="400" class="popup-image">}}

* Textto is associated with LCD

  {{<img src="./img/2024-11-01-13-02-55.png" width="1080" class="popup-image">}}

* **textodica** layer is associated with numDica

  {{<img src="./img/2024-11-01-13-01-37.png" width="1080" class="popup-image">}}

## External Code - createDica.lua

{{<img src="./img/icons/addCode_over.png" width="64" class="popup-image">}}

We are going to intiate value to numDica. The value is random 8 digits.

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

> - [ ] GUI extCode/extLib in kwik editor

1. click AddCode icon

   {{<img src="img/2024-11-04-12-15-42.png" width="400"  class="popup-image">}}

   it opens App/uiHandler.lua in vscode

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



2. edit uiHandler.lua

   - as of an external library, "keyboard.mycode module" as mycode
   - as of external code, "UI.mycode:createDica(UI)" is added to create() function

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


## Buttons

OK button checks  LCD variable equals to the numDica variable. Clear button clears the input. User clicks each 1, 2, 3 button to make it match value of LCD with value of numDica.

{{<img src="./img/icons/intButtonColor_over.png" width="64" class="popup-image">}}

|name|eventType|over|object|
|:------|:------|:------|:------|
|ok|touch|OkDown|widget button|
|N0x|tap|(none) |display image|

---
### OK Button

"ok" layer as Button, and the button action checking LCD value equals to numDica.

Here let's create "__if" statement, "Show Win" action, "end" statament in kwik editor.

```lua
if LCD == numDica then
    Show Win
end
```

1. select "ok" layer then click Interactions > Button icon

   {{<img src="./img/2024-11-05-12-00-25.png" width="1080" class="popup-image">}}

2. click "over" property, then select "OkDown" layer in layerTable. The value of over field will be set as "OkDown".

   {{<img src="./img/2024-11-05-12-02-37.png" width="600" class="popup-image">}}

    In Photsoshop, make sure the over layer for pressing down should be under ok button.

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

3. click "onTap" property to create an action

   {{<img src="./img/2024-11-05-12-06-43.png" width="600" class="popup-image">}}

4. input **"onOK"** for the action name, then click Continue

   {{<img src="./img/2024-11-05-12-11-36.png" width="600" class="popup-image">}}

5. select Controls > Condition > __if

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

      > if you need a string value, use tostring("value") or 'your string"

    * AB_Condition: nil
    * B1_: ""
    * B2_Operand: ""
    * B3_: ""

          nil or make it empty if you don't need the second B1, B2_Oprand, B3_

    {{<img src="./img/2024-11-05-12-53-01.png" width="600" class="popup-image">}}

    > Kwik4 internally had a local variable in UI table. Kwik5 UI.variables table has all the variable references. Use **UI:getVariable('name')** to get the value

6. click **Save** button on the left bottom

7. Click **"Save"** button on the right bottom for __if statement

   {{<img src="./img/2024-11-04-13-44-56.png" width="400" class="popup-image">}}


    condition.__if is added

   {{<img src="./img/2024-11-05-12-55-46.png" width="600" class="popup-image">}}

1. From ActionCommandView, select **Layer > showHide**

     {{<img src="./img/2024-11-05-13-07-36.png" width="1080" class="popup-image">}}

   * _target: **Win**
   * hide: **false**
   * toggle: **false**

     click "_target" property to select "Win" layer from layerTable

     {{<img src="./img/2024-11-05-13-11-13.png" width="1080" class="popup-image">}}

     save it

     {{<img src="./img/2024-11-05-13-40-10.png" width="400" class="popup-image">}}

1. From ActionCommandView, select **Condition > _end**

    > this is the end statament of if

     save it

     {{<img src="./img/2024-11-05-13-51-33.png" width="600" class="popup-image">}}

1. Save the button on the center bottom for saving **onOK** action

   {{<img src="./img/2024-11-04-13-46-32.png" width="600" class="popup-image">}}


1. Now you have created **onTap as "onOK"** it is new button for "ok" layer.  Save it.

   {{<img src="./img/2024-11-05-14-03-11.png" width="1080" class="popup-image">}}


   ok button is created

   {{<img src="./img/2024-11-05-15-17-26.png" width="400" class="popup-image">}}

----
### Clear Button

it clears LCD variable to empty string.

* Clear button
* onTap: onClear
* Edit Variable
    * LCD
    * Value: ""
    * type: string

  {{<img src="./img/2024-11-05-15-22-23.png" width="1080" class="popup-image">}}

----
### Number 1,2,3 Button


{{<img src="./img/2024-11-04-12-44-12.png" width="1080" class="popup-image">}}

We use kwik edtior to create actions for N01, N02, N03 buttons. The action will be rendered like this, LCD variable is updated with checkLCD function. checkLCD is a function loaded in keyboard.mycode library.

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

1. Select ON1 layer
1. Click Interactions > button
1. Click onTap property

   it shows the context menu to create or select an action

   {{<img src="./img/2024-11-04-13-07-46.png" width="400" class="popup-image">}}

1. click **"New"**
1. Input an new action name, and click Continue

    - name: onN01

   {{<img src="./img/2024-11-04-13-09-29.png" width="600" class="popup-image">}}

   {{<img src="./img/2024-11-04-13-10-30.png" width="400" class="popup-image">}}

1. From ActionCommandView, select **Controls > Variable**

     {{<img src="./img/2024-11-04-13-36-58.png" width="1080" class="popup-image">}}

   the following values should be set to editVar properties.

   * Edit Variable
     * target: LCD
     * Value: UI.mycode.checkLCD(value..'1')
     * type: function

1. Click "_target" property, it opens Variable Table, Select **"LCD"**

   {{<img src="./img/2024-11-04-13-35-55.png" width="800" class="popup-image">}}

1. "LCD" has been set to _target, then click the text field of value

   manually copy the value above in this tutotrial, and paste it to the text field.

   {{<img src="./img/2024-11-04-13-39-40.png" width="800" class="popup-image">}}


2. Click **"Save"** button on the rihgt bottom for action editVar

   {{<img src="./img/2024-11-04-13-44-56.png" width="400" class="popup-image">}}


1. Save the button on the center bottom for saving onN01 action

   {{<img src="./img/2024-11-04-13-46-32.png" width="600" class="popup-image">}}


Repeat creating button with onTap action for N02, N03 layer. Or you can copy & paste N01 action, and rename onN01_copied to onN02, onN03.

 - For the button number 2,

   value: UI.mycode.checkLCD(value..**'2'**)

- For the button number 3,

  value: UI.mycode.checkLCD(value..**'3'**)

  {{<img src="./img/2024-11-06-12-06-31.png" width="200" class="popup-image">}}

  {{<img src="./img/2024-11-06-12-05-39.png"  width="800" class="popup-image">}}


Or you can edit the internal code of onN01 action in vscode to make it handle N02 and N03 too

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


Done!