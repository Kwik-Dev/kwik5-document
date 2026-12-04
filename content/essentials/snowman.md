---
title: Snowman sample
weight: 1
---

- [x] page2
  - [x] shared asset for tree layers
  - [ ] background as jpeg
  - [x] group animation
    - [x] path anim

In Snowman sample, you will learn the following common techniques of Kwik

<!-- toc -->

You can download the tutorial file from

- [ ] TODO Kwik5/SnowMan.zip

  from  [kwik-sample-books](https://github.com/Kwik-Dev/kwik5-sample-books) in github repo


this .psd is 768 x 1024 of Kwik4, so it should be enlarged 1920x1280, you may use Kwik ATN. See [Photoshop/screen_size_orientation]({{% relref "/Photoshop/screen_size_orientation" %}})

{{<img src="./img/2025-02-27-09-58-57.png" width="1600" class="popup-image">}}

---

## Kwik Exporter

- Settings

  {{<img src="./img/2025-08-05-10-33-06.png" width="400" class="popup-image">}}

- Menu

  {{<img src="./img/2025-08-05-10-30-18.png" width="400" class="popup-image">}}

  - Photoshop Files: Photshop\snowMan
  - Solar2D Project: Solar2D\App\snowMan

    if App/snowMan folder is not present, just create it manually in Finder(mac) or Explore (win) or use New Book in settings

    {{<img src="./img/2025-08-05-10-40-33.png" width="400" class="popup-image">}}

### Check Export PNG

You need to test export png work or not before publishing images with Kwik exporter.

1. Select hat layer and then right click to show the context menu
1. Choose Quick Export as PNG

{{<img src="./img/2025-08-05-10-42-28.png" width="400" class="popup-image">}}

### Select the psd files

select the psd files with check marks

{{<img src="./img/2025-08-05-10-45-23.png" width="400" class="popup-image">}}

or set the checkbox of **all** checked

{{<img src="./img/2025-08-05-10-46-19.png" width="400" class="popup-image">}}

### Publish

click the Publish button

{{<img src="./img/2025-08-05-10-48-24.png" width="600" class="popup-image">}}

the dialog appears, select **Continue**

{{<img src="./img/2025-08-05-10-49-21.png" width="400" class="popup-image">}}

the setting dialog appears, select **Export**

{{<img src="./img/2025-08-05-10-50-14.png" width="400" class="popup-image">}}


### Load Simulator

{{<img src="./img/2025-08-05-10-54-06.png" width="400" class="popup-image">}}

Request For Permission appears, select Allow

{{<img src="./img/2025-08-05-10-53-19.png" width="400" class="popup-image">}}

#### Mac

- [ ] TODO screenshot

#### Windows

Run **`kwik run`** in the project folder

{{<img src="./img/2025-08-05-10-56-42.png" width="300" class="popup-image">}}


{{<img src="./img/2025-08-05-15-11-08.png" width="600" class="popup-image">}}


---
## page1

these are main layers

* snowman
* house
* tree
* text
* start

{{<img src="./img/snowman 0001.jpg" width="300"  class="popup-image">}}

#### House
The house layer is under construction so we like to ignore while publishing images with Kwik.

* add a dash symbol **-** before the layer name, the layer with **-** won't be published

    {{<img src="./img/snowman 0015.jpg" width="350" class="popup-image">}}



---
## Kwik Editor

### Tree - Render As

the tree image is reused for other tree layers.

* select tree1, tree2, tree3, tree4 layers together.

  {{<img src="./img/2025-08-06-18-33-39.png" width="1000" class="popup-image">}}

  then right-click to select Edit, it will open the properties edit table. Set the following shared asset properties to share 'tree' layer to be used for tree1, tree2, tree3 and tree4

  - isSharedAsset: true
  - name: tree

    > tree{1, 2, 3, 4}_properties.lua are created, and the imagePath is `tree.png` instead of tree{1, 2, 3, 4}.png

  {{<img src="./img/2025-08-06-18-44-15.png" width="600" class="popup-image">}}

### Snowman animation

Try the following settings with Tremble(Shake), select `snowman` layer in the layer table view


{{<img src="./img/2025-08-07-10-49-48.png" width="600" class="popup-image">}}

Animation > Tremble

{{<img src="./img/icons/animShakeColor_over.png" width="48" class="popup-image">}}

{{<img src="./img/2025-08-07-11-15-24.png" width="200" class="popup-image">}}

{{<img src="./img/2025-08-07-11-16-50.png" width="340" class="popup-image">}}

* Tremble widget
    * autpPlay : false
    * delay : 0
    * duration: 100 (ms)
    * Loop 3 times


  {{<img src="./img/2025-08-07-10-52-27.png" width="300" class="popup-image">}}

  - rotation : 15

  {{<img src="./img/2025-08-07-11-10-01.png" width="300" class="popup-image">}}

### create an action to play the tremble animation

this action will be kicked to start from the audio sync with text at the timing of 'snowman' word.

* Name:**action_sman**
* play animation

the action name "action_sman" is used later.

1. select `Action` icon
1. select `New`

{{<img src="./img/2025-08-07-11-25-04.png" width="400" class="popup-image">}}

input action name as `action_sman` , and press `Continue`

{{<img src="./img/2025-08-07-11-26-50.png" width="1000" class="popup-image">}}

Animation > play

- target: snowman_tremble

{{<img src="./img/2025-08-07-11-28-30.png" width="1000" class="popup-image">}}

Save

{{<img src="./img/2025-08-07-11-30-25.png" width="1000" class="popup-image">}}


Then the simulator is reloaded after pressing `Save`, and you will see `action_sman' in Action Table view

{{<img src="./img/2025-08-07-11-31-51.png" width="400" class="popup-image">}}

---
### Snowflake - multiplier

Select `snowFlake` layer

{{<img src="./img/2025-08-07-11-36-34.png" width="1000" class="popup-image">}}

Layer Replacement > Multiplier

{{<img src="./img/2025-08-07-11-38-14.png" width="400" class="popup-image">}}

{{<img src="./img/icons/repMultiplierColor_over.png" width="48" class="popup-image">}}

* auto play: true
* enable physics : true
* interval 0.5 sec
* number of copies : 40
* rotation max : 45
* rotation min : 0
* play forever
* xEnd : 1920
* xStart: 0
* yEnd : 0
* ySatrt :-480

{{<img src="./img/2025-08-07-11-46-06.png" width="300" class="popup-image">}}

You may directly edit the properties to make the multiplier animation better in vs code

{{<img src="./img/2025-08-07-11-48-05.png" width="300" class="popup-image">}}

```lua
properties = {
  target         = "snowFlake",
    alphaMax       = 1,
    alphaMin       = 0.1,
    autoPlay       = true,
    enabledWind    = true,
    enablePhysics  = true,
    enableSeonsor  = true,
    fixedDistance  = false,
    fixedScaleMax   = false,
    fixedScaleMin   = false,
    gravityY        = 0.2,
    interval       = 0.5,
    numOfCopies    = 40,
    playForever    = true,
    rotationMax    = 45,
    rotationMin    = 0,
    physicsShape   = "",
    weightMax      = 4,
    weightMin      = 1,
    windSpeed      = 10,
    xEnd           = 1920,
    xSaleMax       = 1,
    xScaleMin      = 0.7,
    xStart         = 0,
    yEnd           = 0,
    ySaleMax       = 1,
    yScaleMin      = 0.7,
    yStart         = -480,
  },
```

---
### Read Me Audio

{{<img src="./img/icons/repSyncColor_over.png" width="48" class="popup-image">}}

Sync text2audio is created to myText layer. You find **ohono.mp3** and **ohno.txt** files in the sample. ohono txt contains the timecodes that are created with Audacity. see Audacity section below.

1. add audio ohono.mp3 as read to me audio
1. sync audio&text to myText layer

   notice ohno.txt has a line break "/n" at "frozen"

   ```
   0.185760	0.417959	Oh
   0.417959	0.893968	no
   1.114558	1.381587	said
   1.381587	1.520907	the
   1.520907	1.822766	frozen/n
   1.822766	2.530975	snowman
   2.530975	2.649977	when
   2.649977	2.763175	the
   2.763175	3.041814	snow
   3.041814	3.610703	started
   ```

#### Preparation

copy `ohono.mp3` and `ohono.txt` to App/snowMan/assets/aduios/sync directory

```sh
cd YOUR_PROJECT_ROOT
cp ./Photoshop/snowMan/ohono.mp3 ./Solar2D/App/showMan/assets/audios/sync
cp ./Photoshop/snowMan/ohono.txt ./Solar2D/App/showMan/assets/audios/sync
```

{{<img src="./img/2025-08-07-13-12-59.png" width="1000" class="popup-image">}}

In the assetTable view, you see ohno.txt and ohno.mp3 in SyncAudio

{{<img src="./img/2025-08-07-13-56-22.png" width="400" class="popup-image">}}

#### Kwik editor

Let's add ohno.mp3 ohno.txt for sync audio & text

for audio
- filename : ohono.mp3
- channel : 2
- volume : 10

for text
- filename : ohno.txt
- fontSize : 24

Select `mytext` in layer table view, and click Replacement > Sync icon

{{<img src="./img/2025-08-07-14-03-26.png" width="800" class="popup-image">}}

Now you can set audio and text properties, click the label of `_filanme`, it will show the asset sync&text table for you to choose either .mp3 or .txt

when ohno.txt is selected, it is automatically parsed to fill the word-timecode table.

{{<img src="./img/2025-08-07-14-32-10.png" width="800" class="popup-image">}}

- word-timecode table

  you can scroll the word-timecode table, or add new row by pressing Add button. If you need to edit, click a row

  {{<img src="./img/2025-08-07-14-36-45.png" width="600" class="popup-image">}}


  {{<img src="./img/2025-08-07-14-38-42.png" width="800" class="popup-image">}}


Let's set at`snowman`word to kick the action `action_sman`

{{<img src="./img/2025-08-07-15-00-54.png" width="800" class="popup-image">}}


#### Audacity

To create the timecode file, use Label function in Audacity. You can download Audacity from here https://sourceforge.net/projects/audacity/

* Open an audio file
* Drag the time with mouse to select the wave area.
* Tracks > Add label at selection (Command + B on Mac, Ctr+B on Win)
* File > Export
* File > Export Label

    {{<img src="./img/snowman 0014.jpg" width="450" class="popup-image">}}

---
TODO debug
- [ ] font

    mytext layer is a text layer in Photoshop, font name and other text props are available in mytext.lua but most of the fonts in Photoshop are not available in iPhone or Android app.

    See [Font](font) section for more information

    ```lua
    -- text properties
    contents =  "Oh, no! said the frozen/nsnowman when the snow started",
    font =  "Geneva",
    fontSize =  40,
    alignment =  "left",
    color    =  { 0, 0, 0, 1 },
    orientation = "horizontal",
    ```

    https://docs.coronalabs.com/api/library/display/newText.html

    You may obtain an array of available font names via native.getFontNames() available on devices

    https://docs.coronalabs.com/guide/system/customFont/index.html


- [ ] WordTouch
- [ ] color picker for
  - [ ] backgroundRectColor
  - [ ] speakerIconColor
  - [ ] fontColor
  - [ ] fontColorHi
- [ ] readDir: rightToLeft

---

### Path Animation with breadcrumbs

Path1 is created from the left to the right. The hat will fly along the path

{{<img src="./img/2025-08-08-13-18-01.png" width="1000" class="popup-image">}}

Path Animation

* Layer: hat
* Path: Path1_open
* Auto turn
* Duration 3 sec
* Loop times 1
* Starts: When page starts
* Breadcrumbs
    * Enable
    * From: Center
    * Shape: Circle
    * Width/Radius: 3 px, Height 10px
* Color **rand** (it means random color)
* Interval: 50
* Dispose after 1 sec

{{<img src="./img/2025-08-08-13-31-11.png" width="300" class="popup-image">}}

#### Breadcrumbs

{{<img src="./img/2025-08-08-15-53-26.png" width="600" class="popup-image">}}

- Breadcrumbs properties

  it is hidden, so tap the text label to show it , and tap it again to hide it.

  {{<img src="./img/2025-08-08-15-56-09.png" width="300" class="popup-image">}}

- **_filenme** label in path properties

  if you click the `_filename` label, it will open the dialog to select a path json file. When you create a path in Photoshop, Kwik exporter publishes it as a json file.

  Select Path1_open.json for the path animation

  {{<img src="./img/2025-08-08-15-59-09.png" width="500" class="popup-image">}}

{{<img src="./img/2025-08-08-16-02-45.png" width="600" class="popup-image">}}

---
## Page2

### Animation for Group

you can put hat and snowman into a group. Click `Group` at the top bar

{{<img src="./img/2025-08-08-19-44-57.png" width="800" class="popup-image">}}

Then click the group add icon

{{<img src="./img/2025-08-08-19-46-40.png" width="400" class="popup-image">}}

Group edit panels appear

{{<img src="./img/2025-08-08-19-48-51.png" width="1000" class="popup-image">}}

Select hat and snowman layer together, and click the add arrow

{{<img src="./img/2025-08-08-19-55-17.png" width="1600" class="popup-image">}}


Setting Linear animation to the group, the hat and the snowman move together.

* _name: gp_hat_snowmn

Save it with `Save` button at the bottom of Kwik editor, the simulator reloads automatically.

Navigate to the component view, and click `Group' shows the `gp_hat_snowman' in the group table view

{{<img src="./img/2025-08-08-19-53-52.png" width="400" class="popup-image">}}

---
#### Linear Animation to the group

* X:605, Y:273
* Duration 3 sec
* Loop times 1
* Starts: When page starts

{{<img src="./img/snowman 0029.jpg" width="250" class="popup-image">}}

#### Linear Animation to the member of the group

you may add scale, transparency or rotation to the `hat`  additionally

* ReferencePoint: BottomCenter
* To B > rotation: -30

the hat is slanted a little

{{<img src="./img/2025-08-09-10-01-52.png" width="1000" class="popup-image">}}

>[!CAUTION]
> the hat belongs to the hat and snowman group, and the group has been configured with the linear animation. It is not good to move the x, y of the hat by the hat animation, so the x and y values of from A, B are empty(nil)

----

### background Sharing - Layer Properties

the background layers of page1 and page2 are same, and also does not need to be PNG transparency. So let's render as jpg and share the background: Layer_1 between page1 and page2.

- Save as shared asset in Page2

    - isSharedAsset: true
    - name: page1/Layer_1

  {{<img src="./img/2025-10-09-12-45-45.png" width="1000" class="popup-image">}}

### background as jpeg

you can use the following script to convert background png to jpeg

- [convert_background_to_jpeg.lua](https://github.com/Kwik-Dev/kwik5-sample-books/blob/develop/convert_background_to_jpeg.lua)

  you may specify {Book}:* or {BOOK}:{Page} to skip the conversion

  ```lua
  local BASE_DIR = "Solar2D/App"

  local SKIP_CONVERSION = {
      "animation:*",
      "book:infinity",

  ```

  the script creates jpeg images and then update .lua files with type = "jpg"

  for instance, App/{BOOK}/components/{Page}/layers/bacground.lua

  ```lua
  local layerProps = {
    blendMode = "normal",
    height    =  1360 - -80,
    width     = 2348 - -428 ,
    kind      = pixel,
    name      = "background",
    type      = "jpg",
    x         = 2348 + (-428 -2348)/2,
    y         = -80 + (1360 - -80)/2,
    alpha     = 100/100,
  }
  ```


- Some cases why PNG to JPEG is increasing file size:

  PNG was already highly compressed - PNG is using efficient compression for this particular image

  Image characteristics - The image likely has:
Simple graphics or flat colors (PNG excels at this)
Sharp edges or text (PNG lossless is better)
Limited color palette

  JPEG quality setting - ImageMagick's default JPEG quality is probably too high (usually 92%)
No transparency but PNG's compression still wins for this content

---

### Cleanup

You can use the following script to clean up PNG files for shared assets:

- [cleanup_shared_assets.lua](https://github.com/Kwik-Dev/kwik5-sample-books/blob/develop/cleanup_shared_assets.lua)

The script iterates through all pages and:
1. Parses `index.lua` to find layers with "properties" class
2. Checks the corresponding `{Layer}_properties.lua` file for `isSharedAsset = true`
3. Removes PNG files (including @2x, @4x variants) for shared assets from `App/{Book}/assets/images/{Page}` folder

This is useful after setting up shared assets like the background layer, as the PNG files are no longer needed in pages that reference the shared asset.

To run the cleanup:

```sh
cd YOUR_PROJECT_ROOT
lua cleanup_shared_assets.lua
```

The script will output which PNG files are removed and provide a summary at the end.

---
