---
title: "HTTP requests"
chapter: true
weight: 12
translation: pending
translation_note: English body; Japanese pending
---

`kwik request` sends one HTTP request and prints the response. It is a thin,
scriptable front for the host's `kwik.http.request`, and it exists so the
[interaction endpoint]({{% relref "/kwik_CLI/interact" %}}) can be driven and
stubbed without a browser or `curl`.

```text
kwik request <method> <url> [--json-body <json>] [--body <text>] [--file <path>]
                           [--header name:value] [--timeout s] [--fail] [--json]
```

```bash
$K request POST http://127.0.0.1:9090/hprint --json-body '"hello"'
$K request GET  http://127.0.0.1:9090/app --json
$K request POST http://127.0.0.1:9090/api/interaction/dispatch \
   --json-body '{"layer":"kwkwitch","channel":"tap"}' --json
```

## Body and headers

| Flag | What it sends |
|---|---|
| `--json-body <json>` | the body as JSON, with `Content-Type: application/json` |
| `--body <text>` | the text verbatim |
| `--file <path>` | the file's contents (`.json` is treated as JSON) |
| `--header <name:value>` | one header; repeatable |
| `--timeout <seconds>` | request timeout |

## Exit codes

The exit code reflects the **exchange**, not the HTTP status:

- **0** — any completed request, whatever its status (like `curl`).
- **4** — the endpoint could not be reached.
- **3** — only with `--fail`, on a non-2xx status.

`--json` prints `{status, ok, headers, body}`; without it, the body is printed.

## The host binding

`kwik.http.request(method, url, opts)` returns `{status, ok, headers, body}`:

- a **table body is JSON-encoded** and the `Content-Type` defaults to
  `application/json` (unless the caller named one);
- a **non-2xx status is a result, not an error**, so the caller can read whatever
  body the endpoint sent with it;
- `opts.headers` is a name → value table, `opts.timeout` is in seconds.

`kwik.http.download` is unchanged — this is a second, separate binding.

## Next

- [Interaction dispatch]({{% relref "/kwik_CLI/interact" %}}) — the endpoint `request` was built for
- [Internals]({{% relref "/kwik_CLI/internals" %}}) — the full Go→Lua host API
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes
