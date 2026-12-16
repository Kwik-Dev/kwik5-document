---
title: "Page View"
chapter: true
weight: 1
---

## Book table

Solar2D/main.lua is loaded with editing true, it will show book and page tables.

<img src="{{< ref-img "./img/2025-08-06-12-31-42.png" >}}" width="800" class="popup-image">

the books are listed from Solar2D > App folder

  <img src="{{< ref-img "./img/2024-12-04-20-36-36.png" >}}" width="400" class="popup-image">


If you like to filter some books out of the list, edit **App/bookstore.lua**

```lua
local M = {
  bookignored = {"book1", "mybook", "kwikTheCat"}
}
```

## main.lua and Icons

### main.lua

  Click the text label, main.lua is opened in Visual Studio Code(vscode)

 <img src="{{< ref-img "./img/2025-08-06-12-49-59.png" >}}" width="300" class="popup-image">
  <img src="{{< ref-img "./img/2025-08-06-12-48-47.png" >}}" width="600" class="popup-image">

### Icons

<div style="display: flex;justify-content: space-evenly;width:200px">
<img src="{{< ref-img "img/lockPageColor_over.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "img/newPageColor_over.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "img/trash_over.png" >}}" width="48" class="popup-image">
</div>

<img src="{{< ref-img "./img/2025-08-06-12-32-41.png" >}}" width="800" class="popup-image">

### Page lock

<img src="{{< ref-img "img/lockPageColor_over.png" >}}" width="48" class="popup-image">

you can click lock icon on the top of page table. When the simulator is reloaded, it will navigate to the locked page for editing.

- not locked

  <img src="{{< ref-img "./img/2024-12-04-20-03-56.png" >}}" width="1080" class="popup-image">

- locked

  <img src="{{< ref-img "./img/2024-12-04-20-04-14.png" >}}" width="1080" class="popup-image">

## Add Page
<img src="{{< ref-img "img/newPageColor_over.png" >}}" width="48" class="popup-image">

- Input page name

  <img src="{{< ref-img "./img/2024-12-04-20-13-28.png" >}}" width="600" class="popup-image">

  App/book/index.lua has the list of page table

  ```lua
  local scenes = {
    "page1",
    "page2",
    "page3",
    "page4",
    "myNewPage",
  }
  return scenes
  ```

## Trash

<img src="{{< ref-img "img/trash_over.png" >}}" width="48" class="popup-image">

current page will be removed.

## Context Menu

### book name

- Rename
- Delete
- In vscode

<img src="{{< ref-img "./img/2025-08-06-12-45-37.png" >}}" width="600" class="popup-image">

### page name

if you right-click a page in page table, it will show the context menu

<img src="{{< ref-img "./img/2025-08-06-12-47-04.png" >}}" width="300" class="popup-image">

- New

  adds a new page

- Rename

  renames the current page

- Edit

  (TODO) edit the page properties

- In vscode

  index.lua is show.

- Copy

  copies the current page

- Paste

  creates  page_copied. Please use **Rename** to change the name

- Delete

  deletes the page

### In vscode

index.lua is opened in visual studio code. You can use vs code alt + arrow up/down to change the order of layers by moving up/down layer's line.

- App/book/components/index.lua

  ```lua
  local sceneName = ...
  --
  local scene =
    require("controller.scene").new(
    sceneName,
    {
      --name = "landscape",
      components = {
        layers = {
          {
            background = {
              class = {}
            }
          },
          {
            bg = {
              class = {}
            }
          },
          {
            copyright = {
              class = {}
            }
          },
          {
            GroupA = {
              class = {}
            }
          },
          {
            star = {
              class = {}
            }
          },
          {
            hello = {
              class = {}
            }
          }
        },
        audios = {},
        groups = {},
        timers = {},
        variables = {},
        joints = {},
        page = {}
      },
      commands = {},
      onInit = function(scene)
        --print("onInit")
      end
    }
  )
  --
  return scene
  ```