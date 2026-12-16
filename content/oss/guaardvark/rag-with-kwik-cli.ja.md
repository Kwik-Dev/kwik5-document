---
title: RAG with kwik CLI
weight: 38
translation: pending
translation_note: English body; Japanese pending
---

`kwik rag` is the one place where the CLI reads Guaardvark's **knowledge** instead of asking it to
generate something. It queries the local retrieval index behind the Studio's Library page — your
documents, this manual, a client's specs — and prints the passages (or an answer) with the file each
one came from.

It is deliberately small: three subcommands, no account, no network beyond `localhost`. Guaardvark
stays optional — nothing else in `kwik` needs it, `kwik setup` does not install it, and every command
below fails as a one-line diagnosis when the backend is not running.

## What the RAG actually is

Four stages, all on your machine:

| stage | what runs | default |
|---|---|---|
| embed | Ollama, one embedding model per install | `nomic-embed-text`, 768 dimensions |
| store | Postgres with `pgvector`, one table per (index, dimension) | `data_guaardvark_global_768` |
| search | hybrid — a vector leg and a BM25 keyword leg, fused | `alpha` 0.3 is the **vector** weight, so BM25 carries 0.7; adapted per query |
| rerank | a cross-encoder over the fused candidates | `BAAI/bge-reranker-v2-m3` |

No cloud API is involved unless you have turned cloud chat on, and that switch does not affect
retrieval: embeddings and reranking are local either way.

> **The dimension is baked into the table name and the column type.** Switching to an embedding model
> with a different vector size does not migrate the old table — it creates a new one. Everything you
> had indexed is then invisible until you reindex, and nothing in the UI says so. That is the single
> sharpest edge in this stack; [`kwik rag status`](#is-it-actually-working) exists because of it.

## Setup

### 1. Start the backend

Guaardvark is a Flask backend plus GPU plugin sidecars. From its checkout:

```bash
./start.sh
```

It answers on **5055 on macOS** and **5000 elsewhere** — AirPlay owns 5000 on macOS, so the port is not
a preference. Every `curl` below uses 5055; substitute 5000 off macOS. Check it:

```bash
curl -s http://localhost:5055/api/health
# {"status":"ok","version":"3.10.0","uptime_seconds":...,"index_loaded":true}
```

Installation is covered in [Guaardvark]({{% relref "/oss/guaardvark" %}}); nothing here repeats it.

### 2. The embedding model

Every install pulls `nomic-embed-text` into Ollama. If retrieval returns nothing at all, confirm it is
there before suspecting the index:

```bash
ollama list | grep nomic-embed-text            # nomic-embed-text:latest   0.27 GB
curl -s http://localhost:11434/api/embed \
  -d '{"model":"nomic-embed-text:latest","input":"test"}' | head -c 80
```

768 numbers coming back means the embedding leg is healthy.

### 3. Put documents in

Three routes, in increasing order of usefulness for a manual:

**Upload one file** — indexes on arrival.

```bash
curl -X POST http://localhost:5055/api/files/upload \
  -F "file=@page.md" -F "folder_path=Kwik5_Docs" -F "auto_index=true"
```

The folder must already exist (`POST /api/files/folder`), and a name with a space becomes an
underscore: `"Kwik5 Docs"` is created and stored as `Kwik5_Docs`. Uploading into a folder name that
does not exist is a validation error, not an auto-create.

**Import a directory tree** — one background job, structure preserved.

```bash
curl -X POST http://localhost:5055/api/files/bulk-import \
  -H 'Content-Type: application/json' \
  -d '{"source_path":"/Users/you/docs","target_folder":"Kwik5_Docs","dry_run":true}'
```

Run it with `dry_run: true` first: it answers with the exact file count it would import. Then repeat
with `"dry_run": false`, and poll the job:

```bash
curl -s http://localhost:5055/api/files/bulk-import/<job_id>/status
# {"status":"complete","stats":{"imported":356,"skipped":0,"errors":0,"queued_for_indexing":356}}
```

Two rules apply to `source_path`, both enforced, both surprising the first time:

- it must be **under your home folder** (a dot-named directory is refused as hidden);
- it is **not filtered by extension** — point it at a directory holding 356 `.md` files and 1,055
  `.png` files and it imports all 1,411, sending every image through the vision pipeline. Stage the
  text you want first:

```bash
rsync -a --include='*/' --include='*.md' --exclude='*' \
  ~/kwik5-document/content/ ~/kwik5-docs-md/
```

**Reindex what is already there** — `POST /api/index/bulk` with `folder_ids` or `document_ids` (it
rejects an empty body). Use it after an embedding-model change, or to pick up rows left behind.

### 4. Prove it is actually working {#is-it-actually-working}

The report to trust is the **vector row count**, not the health score. A backend can report
`health_level: excellent`, `health_score: 1.0`, zero issues — and still hold one chunk.

```bash
curl -s http://localhost:5055/api/rag-debug/system-health \
  | python3 -c 'import json,sys; d=json.load(sys.stdin)["data"]["index_stats"]["cached_indexes"]["global"]["vector_store"]; print(d["table"], d["rows"], "rows", d["embed_dim"], "dims")'
```

```
data_guaardvark_global_768 2910 rows 768 dims
```

`rows` equal to about one per chunk and hundreds of `documents` means you have a corpus. `rows: 1`
means you do not, whatever else the response says.

> **`STORED` is not `INDEXED`.** A document's `index_status` reads `STORED` when the file is in the
> library and was never meant to be searchable — 312 of them can sit there, correctly, outside the
> index. Only `INDEXED` rows have vectors. Do not "fix" `STORED` by reindexing: check
> `INDEXED` minus `rows` instead, which is the real inconsistency.

## The worked example: indexing this manual

`kwik5-document` is 356 Markdown files (1.3 MB of text) and 1,055 screenshots. Index the prose only —
a caption's text is already in the page that embeds it, and the vision pipeline costs GPU-hours for
nothing retrieval can use.

```bash
# 1. stage the text, keep the tree
rsync -a --include='*/' --include='*.md' --exclude='*' \
  ~/GitHub/kwik5-document/content/ ~/GitHub/kwik5-docs-md/

# 2. create the target folder (name is normalised to underscores)
curl -X POST http://localhost:5055/api/files/folder \
  -H 'Content-Type: application/json' -d '{"name":"Kwik5 Docs","path":"Kwik5 Docs"}'

# 3. dry run, then import
curl -X POST http://localhost:5055/api/files/bulk-import \
  -H 'Content-Type: application/json' \
  -d '{"source_path":"/Users/you/GitHub/kwik5-docs-md","target_folder":"Kwik5_Docs","dry_run":false}'
```

356 documents produced **2,910 chunks** in a few minutes on CPU: roughly eight per page, which is what
`chunk_size` 1000 / `chunk_overlap` 200 gets you from a page of documentation. The importer keeps the
directory structure, so the folders mirror the manual — `Kwik5_Docs/kwik_editor`,
`Kwik5_Docs/kwik_CLI`, and so on.

Markdown is chunked **structurally**, not by sentence: each chunk carries
`parsed_by: markdown_sections` and a section path, which is why a hit reads
`Section: Classes > --color / --dummy-color` instead of losing its heading. Nothing needs configuring
for this — the splitter recognises `.md` and does it.

Once indexed, the manual is quotable from any repository on the machine, which is the point.

## Using it from the CLI

No project is required: `kwik rag` works in any directory, like `kwik help` or `kwik request`.

### `kwik rag search` — passages, no model

```bash
kwik rag search "how do I add a layer with a class" --limit 3
```

```
==> 1. put.md  (score 0.727)
    Document: put.md. Section: PUT > create a new layer > attach a new class.
==> 2. layer_add.md  (score 0.725)
    Document: layer_add.md. Section: Classes > `--color` / `--dummy-color`.
==> 3. book_page.md  (score 0.724)
    Document: book_page.md. Section: Adding more layers later.

3 passage(s) from http://localhost:5055
```

This is the retrieval endpoint without a language model in the path: half a second warm, deterministic,
and the only mode to script against. `--json` gives the same rows plus `node_id`, `chunk` and the
retrieval time:

```bash
kwik rag search "page navigation" --limit 2 --json | jq -r '.results[] | "\(.score) \(.source)"'
```

Both `search "blend mode"` and `search blend mode` are the same question — the words are joined.

### `kwik rag ask` — an answer with sources

```bash
kwik rag ask "what does the exporter do with blend modes"
```

```
Kwik supports specific Photoshop blend modes: Normal, Multiply, Screen, and Linear Dodge.
If a blend mode is used that is not included in this list, the layers must be merged in
Photoshop; otherwise the image rendered in the Simulator will not match the one in Photoshop.

sources:
  blend_mode.md  (score 0.715)
  exporter.md  (score 0.653)
```

The answer is written by the active chat model (§ *Ask is not search*).

### `kwik rag status` — is the backend up, is the index real

```bash
kwik rag status
```

```
==> Guaardvark 3.10.0 at http://localhost:5055
    vectors: 2910  documents: 356  dims: 768
 ok knowledge base has content
```

Exit code 5 when the index holds fewer than ten chunks, because "the process is up" and "there is
something to find" are different questions and only the second one makes `search` useful.

### Endpoint

Resolution order, first match wins:

1. `--url`
2. `GUAARDVARK_URL`
3. a stored `rag.json` under the CLI's support directory
4. `http://localhost:5055` on macOS, `http://localhost:5000` everywhere else

```bash
kwik rag status --url http://192.168.1.20:5055     # a box on the LAN
GUAARDVARK_URL=http://localhost:5000 kwik rag search "font" --limit 1
```

### Exit codes

| code | meaning | next step |
|---|---|---|
| 0 | the question was asked | — no results is still 0 |
| 1 | usage — no query, unknown subcommand | read the usage block |
| 4 | cannot reach the backend | start it, or pass `--url` |
| 5 | it answered and refused (404/503), or the index is empty | `kwik rag status` |

A 404 is called out separately from an offline backend: something is listening on that port and it is
not the route you asked for — usually an older Guaardvark, or an unrelated server on 5055/5000.

## Ask is not search

`search` returns what the corpus contains. `ask` asks a model to *write* an answer from what the
corpus contains — and when the corpus does not contain the answer, a model will still write one.

That is not hypothetical here. Asking *"how do I build page navigation in kwik"* returns a competent
paragraph about **creating books**, sourced from `kwik_CLI.md` and `kwik_editor.md` — because the
navigation page in this manual is a stub:

```yaml
title: (TODO)Navigation Thumbnails
```

Retrieval behaved correctly; it found all three navigation files, and one of them is a TODO list.
Synthesis then reached for the nearest well-written text. `search` would have shown you the stub and
the component names, which is the truth.

So:

- **default to `search`** — for scripting, for agents, and for any question where you would rather see
  the source than a summary of it;
- use `ask` when you want prose and the corpus is known to cover the topic;
- treat a confident `ask` answer with no high-scoring source as a corpus gap, not an answer.

## Limits

- **One index, global.** Projects get their own tables in the API, but `kwik rag` queries the global
  index; it has no `--project`.
- **Front matter is indexed.** Each page's YAML header becomes its own small chunk, so `search` can
  return a hit whose entire text is `title:` and `weight:`. Harmless, but it is why a low-scoring hit
  can look empty.
- **Reranking needs the cross-encoder installed** (`BAAI/bge-reranker-v2-m3`, 2.3 GB, Apache-2.0,
  fetched by *Settings → Knowledge*, never by a search). Without it the order comes from the vector
  and keyword legs alone, which is serviceable and noticeably less precise.
- **The index is not versioned with the manual.** Editing a page does not reindex it; re-upload or
  `POST /api/index/bulk` the changed file. A stale chunk quotes a sentence the page no longer has, and
  nothing marks it stale.
- **Only one heavy model owns the GPU at a time.** An embedding pass and a video render will queue
  against each other, so index a corpus before starting a batch, not during one.

## Related

- [Guaardvark]({{% relref "/oss/guaardvark" %}}) — the backend, its fork, and why its documentation lives in its own repositories.
- [Running it all locally]({{% relref "/oss/local" %}}) — the variables that point the book pipeline at a local Guaardvark.
- [The CLI reference]({{% relref "/kwik_CLI" %}}) — `kwik request`, the generic HTTP escape hatch `kwik rag` is built on.
