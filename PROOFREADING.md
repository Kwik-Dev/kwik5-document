# Proofreading pass — spelling and grammar (English prose only)

Scope: the 309 Markdown pages under `content/`. Spelling, wrong word forms,
doubled words, broken agreement, missing articles, and garbled cross-references.
No rephrasing, no restructuring, no re-ordering. Code fences, inline code,
shortcodes, HTML tags, URLs, file paths, identifiers, product names and YAML
front-matter keys are byte-for-byte untouched; the only front-matter edits are
six `title:` values that contained a typo.

## Result

| Area | Files changed | Corrections | Note |
| --- | --- | --- | --- |
| `content/_index.md` | 1 | 8 | Landing page: `repleacement`, `properteis`, `publsihing`, `{projet name}` … |
| `introduction/` | 5 | 22 | `omposer`, `fro`, `photoshopa`-style slips, `"issues and request"` |
| `get_started/` | 6 | 49 | Most errors of any tutorial area: `exisitng`, `desing`, `an new`, doubled `be be` |
| `essentials/` | 6 | 60 | `snowman.md` alone had 30: `Breadclumbs`, `Treamble`, `Relacement`, `is belonged to` |
| `kwik_editor/` | 14 | 53 | `scafold`/`expoert`, `Spitesheet`, `spritehseet`, `pistoin`; front-matter `Architecure` etc. |
| `kwik_CLI/` | 10 | 23 | Almost only en-GB → en-US spelling (`colour`, `behaviour`, `centre`, `artefacts`) |
| `tutorial/` | 3 | 27 | `langauge`, `languiage`, `nameed`, `statament`, `tutotrial` |
| `reference/` | 7 | 50 | Rive notes: `creaatign`, `tagret`, `listner`, `Cacnel`; `Guaaardvark` → `Guaardvark` |
| `dev/` | 46 | 155 | Engineering memos: `componet`, `scafold`, `replacment`, `publsh` (spread over many pages) |
| `ai/` | 11 | 25 | `animaion`, `spritehseet`, `Photsohop`, `specificatios` |
| `advanced/` | 6 | 16 | `assicated`, `triggeded`, `fucntion`, doubled `in in` |
| `tools/` | 3 | 9 | `Deubgger`, `argurment`, `Windwos`, `(preferable)` |
| `workflow/` | 1 | 4 | `Deployyin`, `optimisation`, `Finalising` |

**Totals: 119 files, 436 changed lines, 501 individual corrections.**

Not touched at all: `content/ai/cms.html`,
`content/dev/design/project_model/components/*.jsx`, layouts, config, and every
file outside `content/`.

## 20 notable corrections (before → after)

- `content/kwik_editor/_index.md` — "is **scafold** from Kwik **expoert**" → "is **scaffolded** from Kwik **exporter**"
- `content/kwik_editor/_index.md` — link text `…#step-2--using-the-kwik-exporter-in-**photoshopa**` → `…in-**photoshop**` (the target anchor was already correct, so the visible text was the broken half of the cross-reference)
- `content/kwik_editor/_index.md` — "**Altenatively** it is available from github" → "**Alternatively**"
- `content/_index.md` — "video/spritesheet **repleacement**" → "**replacement**"
- `content/essentials/snowman.md` — "the hat **is belonged to** the hat and snowman group" → "the hat **belongs to**"
- `content/essentials/snowman.md` — "Kwik exporter **publish** it as a json file" → "**publishes**"
- `content/essentials/snowman.md` — "use **Lavel** function in Audacity" → "use **Label** function" (also in `tools/audacity.md`)
- `content/get_started/step2_editor.md` — "The **images are the code** for Solar2D are available" → "The **images and the code** for Solar2D are available"
- `content/get_started/naming_rule.md` — "Only **user** Western characters are allowed" → "Only **Western** characters are allowed"
- `content/get_started/copy_paste_component.md` — "those classes will **be be** copied" → "will **be** copied"
- `content/introduction/kwik_editor.md` — "## Photoshop Layers **fro mutiple** languages" → "**for multiple**"
- `content/introduction/kwik_editor.md` — "one .psd makes a **omposer**.scene of Solar2D" → "a **composer**.scene"
- `content/introduction/sponsor.md` — "Access to new features **before in advance of** their becoming open source" → "**in advance of**"
- `content/introduction/sponsor.md` — "how to get started **a** Kwik project" → "get started **with a** Kwik project"
- `content/dev/experiment/_index.md` — "Then values **are increases to until** the background layer" → "**are increased until**"
- `content/dev/design/architecture.md` — front-matter title "**Architecure**" → "**Architecture**" (same class of fix in `Template strurcture`, `Expeiment`, `Asset and Component Releation`)
- `content/kwik_editor/components/replacement/inputText.md` — "input text **filed**" → "input text **field**"
- `content/kwik_editor/components/replacement/spritesheet.md` — 15 fixes in one page: `Spitesheet` → `Spritesheet`, `seqeucnce` → `sequence`, `sprtehseet` → `spritesheet`, `selecta` → `select a`, `properites` → `properties`
- `content/reference/guaardvark/_index.md` — "**Guaaardvark** is a self-hosted…" → "**Guaardvark**" (three occurrences plus one in `cloud-plus.md`; the project spells it `Guaardvark` 15 times against 4 of the longer form)
- `content/tutorial/keyboard.md` — "Input **an new** action name" → "Input **a new** action name"
- `content/essentials/video.md` — "use **Go o URL** in button's interactions" → "**Go to URL**"

Also converted to American spelling per house style: `colour`, `colours`,
`coloured`, `behaviour`, `Behaviour`, `catalogue`, `centre`, `centred`,
`artefacts`, `optimisation`, `Finalising`, `conceptualisation`, `grey`,
`greyish` (mostly in `kwik_CLI/`). Identifier spellings such as `brushColro`
and colour names inside code were left alone.

## Deliberately left alone

- Pages that are scratch notes rather than prose — `reference/rive/*`,
  `dev/design/**`, `dev/implementation/**`, `dev/linux/_index.md`,
  `dev/deployment/*`, `ai/*/_index.md`. Spelling is fixed there; the
  fragmentary, telegraphic grammar is the author's working style and was not
  polished.
- Paths and identifiers that are misspelled in the source, not in the prose:
  `components/pageX/comonents/`, `booX/comonents/`, `components/compoents/`,
  `editor.template.componetns/`, `App/skelton/page`, `entorypoint.sh`,
  `copy.commnad(mac)`, `page_custscene.psd`, `**dilaog.psd**`,
  `Photshop\snowMan`, `Photoshop/Keyboar`, `libary/pages/**`,
  `com.kiwksher.kwik5.dev-ps`, `kwik-expoter`, `kwik-expporter`,
  `kwik5-projec-template`, `kwik5-plugin/esources/tempplate`,
  `## fetch_goog;e_fonts`, `startStar2D.bat`, `startSoar2D.bat`,
  `page1.pst`, `assets/wwww`, `gp_hat_snowmn`.
- Product/feature names whose spelling could be intentional: `Audo.ai`,
  `kwkwitch`, `kwip` ("this is a kwip page"), `acton` ("gh acton"), `et` in the
  language-code list, `elevenlab` (a sample book folder).
- `tutorial/lingualSample.md:87` — `**fathe**r` is a Markdown emphasis split, not
  a typo; it renders as "father".
- Sentences that are broken but whose repair needs a guess, so the meaning is
  left to the author: `tutorial/scroll_images_and_text.md:15` ("rect1, rect2 and
  rect3 into a new group."), `advanced/import_component.md:349` ("assigns a new
  different properties"), `essentials/video.md:107` ("one sequential png
  files"), `essentials/snowman.md:140` ("the imagePath is instead of
  tree{1, 2, 3, 4}.png"), `introduction/kwik_editor.md:9`.
- The recurring idiom "as same as" (`dev/design/workflow/lua.md`,
  `tutorial/lingualSample.md`) — consistent author usage, not a slip.

## Verification

- `hugo --minify --baseURL http://localhost:1313/ --destination /tmp/proof-build`
  succeeds; **314 HTML files before, 314 after** (387 Hugo pages before and
  after).
- Every changed line was checked against the original source: no edit lands in
  a fenced code block or in a front-matter key.
