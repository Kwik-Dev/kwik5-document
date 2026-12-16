---
title: "Kwik Exporter Plugin for Photoshop"
chapter: true
weight: 10
translation: pending
translation_note: English body; Japanese pending
---

## Kwik Exporter Plugin for Photoshop

Kwik4 created a project folder where psd files are placed.
Kwik5 you can create a folder for your psd files on your own. When Kwik Exporter opens, it asks for the folder location.

Steps to publish images of layers of . psd files

1. Manually create a project folder with Finder(mac) or Explorer (win), and put your psd files there.
1. In Photoshop, extension > Kwik
    1. Open button for selecting your folder of .psd files
    1. Click to open one psd file
        - In Layers panel, you can set a color-code to a layer folder to tell Kwik for publishing each image of children.

    1. New or Select Book button

       please select a Solar2D project folder

    1. Publish button

        specify which .psd files to be processed

        - checkbox all the psd files, or input index numbers of each .psd in the list. ex "3-5", or  "1, 3, 5"

    For Active Document, you can choose

      - Export Code
      - Export Images

{{<img src="./img/2022-10-22-10-57-12.png" width="600" class="popup-image">}}


#### UI: Exporter plugins for PS, XD, Figma

- develop/UXP/kwik-exporter

    > the folder name/path is saved in a json

  - Photoshop Files
  - Open psd files from a folder
    - Drag & Drop  to change the order of psd files

      > one psd file corresponds one **scene** in Solar2D code.

      > a psd can be marked for being ignored. .ignore file?


  - Solar2D Project

    App/book folder should be selected to where the plugin publish images of Photoshop layers

  - Publish

    selected psd files

  - Active Document
    - Export images
    - Export code

  - (Option) Layer Groups

    Color code On/Off for export option of a layer folder

    - the merged one image of a layer folder
    - the unmerged images of children of a layer group

---

  **Publish** all images of selected documents

  1. mark checkboxes of document's names you want to publish

      https://developer.adobe.com/xd/uxp/uxp/reference-spectrum/User%20Interface/

      > spectrum tableview is not yet supported in UXP
      > https://react-spectrum.adobe.com/react-spectrum/TableView.html

      - Ctl(Win) or Option(Mac) + Space key toggles selection for the focused row
      - toggle all on/off

  1. click

      opendFileDialog asks a **book folder** under App folder.

      {{<img src="./img/2022-06-13-10-57-57.png" width="400" class="popup-image">}}


 ---

  **Active Document** exports Images for an active document

  1. open .psd by clicking the psd name in the list

      Kwik4_1280x1920.psd with background image 1440x2776

      > kwik5 does not request the canvas size of .psd as 1280x1920 when publishing

      {{<img src="img/2022-05-24-18-46-26.png" width="600" class="popup-image">}}

  1. click Export Images

      openFileDialog asks a **book folder** under App folder.

        {{<img src="img/2022-05-24-18-32-56.png" width="600" class="popup-image">}}

----

**Layer Groups** - Logic in Kwik

It controls exporting option of a layerSet(layer group) by creating a sub folder in a Solar2D project. This is done by checking the color code of a layer in Layers panel. If a color code for unmerge is set, it will export the children of a layer set.

  1. create a folder with same name as layerSet in book/assets/images/FILE_NAME_OF_PSD

      for instance, "bg" is a layer group of kwik4_1280x1920.psd

      {{<img src="img/2022-05-24-19-44-47.png" width="400" class="popup-image">}}

      you can manually create the bg folder under App/book/assets/images/kwik4_1280x1920 so the export images function knows where to put images of sub layers of a group. So you can have each image of the member of a layer group.

      > If such no folder with the same name as a layer group, the image of a layer group is exported.

      {{<img src="img/2022-05-24-19-47-35.png" width="400" class="popup-image">}}

      {{<img src="img/2022-05-24-19-57-39.png" width="400" class="popup-image">}}


    > A concept of Kwik5 is to use App folder as a project base. It is a kind of file-based database where .json, .lua and assets files are placed. No more .kwk xml file of Kwik4 is there.

    > Directly Editing  a file under App folder while running Solar2D Simulator means a live editing.  There is no build4 folder of Kwik4 either

----

  **TODO** Active Document > Layer Selection Only

----
#### Editor Frontend for PS, XD, Figma

