---
title: Book Server
weight: 3
---

## Preparation

After published your Book's projects, you can use compress_assets/main.lua

* **BookServer/compress_assets/main.lua**

    the script makes json and zip files into `BookServer/bookshop/`

`BookServer/compress_assets/main.lua` in this sample:

```lua
local command = require("compress_assets")

command.setServerFolder("bookshop", "BookServer")

-- the name of the Kwik project and the folder it is served from
--
local books = {
    {project = "bookFree", serverFolder = "bookFree"},
    {project = "bookOne",  serverFolder = "bookOne"},
}

-- Use Online Images needs an image file; it is copied to
-- bookshop/<serverFolder>/bg.png, which is the path the store requests
--
local onLineImages = {
    {project = "bookFree", serverFolder = "bookFree", image = "assets/images/page1/bg@4x.png"},
    {project = "bookOne",  serverFolder = "bookOne",  image = "assets/images/page1/bg@4x.png"},
}
```

The result is one folder per book:

```
BookServer/bookshop/bookFree
  assets.json            { "<assetDir>": [ { "<page>": {date,size} }, … ] }
  bg.png                 the online thumbnail
  images/page1.zip  page2.zip  page4.zip
  audios/long.zip  short.zip  sync.zip
BookServer/bookshop/bookOne
  assets.json  bg.png  images/page1.zip  page2.zip  audios/…
```

`BookServer/pack_assets.py` writes exactly that tree without the Simulator, which is how this
sample's `bookshop/` was produced:

```bash
python3 BookServer/pack_assets.py bookFree bookOne
python3 -m http.server 8080 --directory BookServer
curl -s http://localhost:8080/bookshop/bookFree/assets.json
```


Notice: for a bookstore with multiple languages where Use Online Image is true, the thumbnail is
requested with the lang ID appended to the book folder, for instance

* http://localhost:8080/bookshop/bookFreeen/bg.png

    This sample has no language versions (`versions = {}`), so nothing is appended. With versions,
    BookServer needs one folder per language and the script lists each of them:

    ```lua
    local onLineImages = {
        {project = "bookFree", serverFolder = "bookFreeen", image = "assets/images/page1/bg@4x.png"},
        {project = "bookFree", serverFolder = "bookFreejp", image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne",  serverFolder = "bookOneen",  image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne",  serverFolder = "bookOnejp",  image = "assets/images/page1/bg@4x.png"},
    }
    ```

    See [Book Versions]({{< relref "versions.md" >}}) for the model side.

---
## http-server

Please prepare a http-server and put the contents of BookServer folder.

http-server

```
cd BookServer
http-server

  http://127.0.0.1:8080
  Hit CTRL-C to stop the server
```

* http://localhost:8080/bookshop/bookFree/assets.json

    The URL in App/bookstore.lua must match the folder `setServerFolder()` names:

   ```lua
    -- App/bookstore.lua
    model.URL = "http://localhost:8080/bookshop/"
    ```

    The store fetches `<URL><book>/assets.json` at startup, so with the server down the console
    shows one failed request per book (`error in fetchAssets`) and the embedded books still open.

----
## Update an asset

compress_assets/main.lua has command.updateAsset function

```lua
--
-- update page1, videos
--
local project      = "bookOne"
local serverFolder = "bookOne"
local page         = 1
local type         = "images"

--   command.updateAsset(project, serverFolder, page, type)

--[[
    "audios"
    "read2me"
    "PNGs"
    "sprites"
    "particles"
    "WWW"
    "thumbnails"
    "images"
    "shared"
]]
```

---
## Assets folder

* Spritesheet
* Word audio
* Video
    * use pngs
* Particles
* Web View


