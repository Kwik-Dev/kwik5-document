---
title: "About Kwik"
chapter: true
weight: 1
---

Kwik consists of two main tools: the Kwik exporter for Adobe Photoshop and the Kwik editor for the Solar2D simulator.

> If you're new to Photoshop or Solar2D, check out these links:
> - [Adobe Creative Cloud > Photoshop](https://www.adobe.com/products/photoshop.html)
>   - [Getting Started with UXP for Photoshop](https://developer.adobe.com/photoshop/uxp/2022/guides/)
>
> - [Solar2D](https://solar2d.com/) - 2D Game Engine
>   - [Getting Started](https://docs.coronalabs.com/guide/programming/index.html)

## Where to start, if you have not seen the site yet

This manual is the reference: every page, every setting, in the order the software works. Two shorter
places on the product site are the better first read, and they are newer than most of these pages:

| page | what it is |
| --- | --- |
| [kwiksher.com/cloud-sandbox/](https://kwiksher.com/cloud-sandbox/) | the landing page — what Kwik is, the three ways to get page art (draw it, generate it on your own GPU, or rent one), the table that says which half is free, and what credits buy |
| [kwiksher.com/cloud-sandbox/guides/](https://kwiksher.com/cloud-sandbox/guides/) | eleven pages written as steps rather than as reference: your machine → install → a first page → the cloud → the local backend → media specs → troubleshooting → the book's seal → new project and pages → agents → assets |

Both are the **stage** build of the new site — the same content that will be served at `/cloud/` in
production — and both sit behind the private beta's password (HTTP Basic auth, username `beta`). If you
do not have a password yet, [the beta page](https://kwiksher.com/cloud-sandbox/beta-signup/) explains
the one step to ask for one, and it opens without a password.

Then come back here: this manual is what the guides point into when a step needs the whole story.

## **Kwik exporter** – UXP plugin for Adobe Photoshop

With Kwik exporter, you select a folder containing your PSD files.

The exporter opens each PSD, reads the layer structure, and generates images and code for Solar2D.

It exports PNG images in multiple sizes (1x, 2x, 4x) and Lua files describing layer properties (like x, y, width, height) into your Solar2D App/book folder.

>[!IMPORTANT]
> Use only a-z, A-Z letters, numbers, and underscores in your PSD and folder names, also layer names in Photoshop. Avoid symbols like '+', '$', etc., since these names are used in code. The default folder name for a Kwik template is `book`. You may change it manually in Finder(mac) or File explorer(win)

  ```
  Photoshop
    book
      page1.psd
  Solar2D
    App
      book
        assets/images/page1/*.png
        components/page1/layers/*.lua
  ```

<img src="{{< ref-img "./img/2025-07-18-12-18-24.png" >}}" width="1600" class="popup-image">


## **Kwik editor** for Solar2D

Kwik editor in Solar2D simulator is a no-code/low-code tool to create animations, buttons, video/spritesheet replacement etc.

- page editing

  You can select a book, and navigate to a page for editing

  <img src="{{< ref-img "./img/2024-11-15-14-45-58.png" >}}" width="1080" class="popup-image">

- component editing

  for instance, you can add an animation, button etc to a layer. The editor updates the project codes(lua files) when you save each properties of such components/events(actions).

  the image below is Candice layer is selected for creating Linear animation.

  <img src="{{< ref-img "./img/2024-11-15-14-51-09.png" >}}" width="1080" class="popup-image">

  > circled A, B images are helper objects of Kwik editor to specify a Layer Animation position from pos A to pos B. You can drag A to starting position, B to ending position of a target layer.

  > Solar2D simulator automatically reloads itself when code is updated.

  >[!primary] Kwik4 vs Kwik5
  >Kwik4 needed publishing code to update a solar2d project but Kwik5 does not need publish process when editing components like animations, buttons etc.

### Multiple books

You can create a  mutiple-books project  with the following project structure.

```
Potoshop
  bookOne
        page1.psd
        page2.psd
        ..
  bookTwo
        page1.psd
        page2.psd
        ..
Solar2D
  App
    bookOne
    bookTwo

```

Kwik exporter > Settings

<img src="{{< ref-img "./img/2025-07-18-12-13-32.png" >}}" width="600" class="popup-image">

- New Book

  <img src="{{< ref-img "./img/2025-07-18-12-15-03.png" >}}" width="200" class="popup-image">

- New Project
  - {project name}
  - {book name}

  You can work each book folder one by one with Kwik exporter to publish images of psd files of each book. So please select one of book folder when you use Kwik exporter


  <img src="{{< ref-img "./img/2024-11-22-12-48-30.png" >}}" width="600" class="popup-image">

  <img src="{{< ref-img "./img/2022-10-22-22-16-08.png" >}}" width="300" class="popup-image">

  >[!primary] Kwik4 vs Kwik5
  > Kwik5 you can publish each book under App folder directly. Kwik4 needed to collect each book project to App folder from build4 folder by a batch file for making a bookshelf app.