---
title: Store Purchases, Setup
weight: 5
aliases:
  - "/advanced/bookstore/paid_iap_setup/"
translation: pending
translation_note: English body; Japanese pending
---

[Store Purchases, Verified]({{% relref "paid_iap.md" %}}) is the design. This page is the work: two
Workers, two environment pairs, one shared secret, and the operations you run once it is live.

Everything below runs against the sample's `cloudflare/` directory unless it says otherwise. The
commands are `npx wrangler` because a reader needs no vendored toolchain; if you have a `wrangler` on
`PATH`, drop the `npx`.

## What gets deployed

| Piece | Directory | Binds / secrets | Its job |
| --- | --- | --- | --- |
| gate | `cloudflare/` | R2 `BOOKS`, secret `AUTH_SECRET`, var `GATE_MODE` | verify a token, stream an object, answer 401/403/404/200 |
| entitlement service | `cloudflare/entitlement/` | KV `GRANTS`, secret `AUTH_SECRET`, secrets for Apple/Google, vars `VERIFY_MODE`, `TOKEN_TTL`, `PRODUCTS` | verify a store transaction once, keep the grant, mint tokens |
| buckets | Cloudflare R2 | `bookshop` (production), `bookshop-sandbox` (staging) | the packed bookshop, private, no lifecycle rule |
| app glue | `Solar2D/App/entitlement.lua` | `model.entitlementURL` | sign in, fetch and cache the token, hand it to `auth()` |

The two Workers **share one value**: `AUTH_SECRET`. The entitlement service signs with it; the gate
verifies with it. Different values is the single most common setup failure, and it looks like every
download answering `401` while the purchase clearly succeeded.

## Local, debug, no store account

Two terminals and one command. Nothing here needs Apple, Google, or a paid developer account.

```bash
cd cloudflare
openssl rand -hex 32 > /tmp/dev-secret            # one value for both Workers
cp .dev.vars.example .dev.vars
printf 'AUTH_SECRET=%s\nGATE_MODE=strict\n' "$(cat /tmp/dev-secret)" > .dev.vars

npx wrangler r2 bucket create bookshop-sandbox    # once, remote; --local state is separate
./scripts/upload.sh --local                       # seed the dev bucket with the packed tree
npx wrangler dev --ip 127.0.0.1 --port 8787 --local
```

```bash
cd cloudflare/entitlement
cp .dev.vars.example .dev.vars
printf 'AUTH_SECRET=%s\nVERIFY_MODE=debug\nTOKEN_TTL=14400\n' "$(cat /tmp/dev-secret)" > .dev.vars
npx wrangler dev --ip 127.0.0.1 --port 8788 --local
```

```bash
cd cloudflare
node entitlement/scripts/proof.mjs                # the whole chain, 12 assertions
```

```
PASS  purchase -> 200 with a token                 PASS  the same transaction again -> 200 (idempotent)
PASS  the token is scoped to the book (sub=bookOne) PASS  the same transaction for another subject -> 409
PASS  gate + token -> 200 · gate without a token -> 401
PASS  refund notification -> 204 · refresh -> 403 not_entitled · gate -> 401
PASS  the token issued before the refund still works (by design until exp)
```

Then point the app at it and watch the shop work with a real token:

```lua
-- Solar2D/App/bookstore.lua
model.entitlementURL = "http://127.0.0.1:8788"
```

`kwik run` → tap bookOne → buying completes instantly because `iap_badger` is in debug mode on the
Simulator → `App/entitlement.lua` posts the synthetic transaction → the gate logs `200` for the
manifest, the thumbnail and every zip.

| knob | where | meaning |
| --- | --- | --- |
| `VERIFY_MODE=debug` | entitlement `.dev.vars` | accept `debug`-prefixed receipts, **refuse** anything that looks real |
| `DEBUG_RECEIPT_PREFIX` | entitlement var | what "synthetic" means, default `debug` |
| `GATE_MODE=strict` | gate `.dev.vars` | normal verification; `forbid-once` and `reject-all` exist to observe the 403 and 401 paths |
| `.dev.vars` | both | git-ignored; `wrangler dev` says "Using secrets defined in .dev.vars" when it picks one up |

## Staging on Cloudflare

The default environment (`wrangler deploy` with no `--env`) *is* staging: it binds
`bookshop-sandbox` and the entitlement service starts in `VERIFY_MODE=debug`.

```bash
# 1. the bucket and the books
cd cloudflare
npx wrangler r2 bucket create bookshop-sandbox        # once per account
./scripts/upload.sh --remote                          # -> bookshop-sandbox

# 2. the gate
npx wrangler deploy                                   # -> kwik-bookshop.<account>.workers.dev
printf '%s' "$(openssl rand -hex 32)" > /tmp/stage-secret
printf '%s' "$(cat /tmp/stage-secret)" | npx wrangler secret put AUTH_SECRET

# 3. the entitlement service
cd entitlement
npx wrangler kv namespace create GRANTS                # copy the id into wrangler.toml
npx wrangler deploy                                   # -> bookshop-entitlement.<account>.workers.dev
printf '%s' "$(cat /tmp/stage-secret)" | npx wrangler secret put AUTH_SECRET

# 4. prove it from the outside
cd ..
node entitlement/scripts/proof.mjs \
  --gate https://kwik-bookshop.<account>.workers.dev \
  --ent  https://bookshop-entitlement.<account>.workers.dev
```

A staging service in `debug` mode **cannot** grant a real purchase — by design. Staging proves
plumbing: token minting, the gate's verification, idempotency, revocation. It cannot prove that Apple
or Google will say "yes" to a live transaction; that is what production credentials are for.

## Production

Same Workers, second environment, second bucket, second secret store, **separate KV**.

```bash
cd cloudflare
./scripts/upload.sh --remote --bucket bookshop         # production books
npx wrangler deploy --env production                   # gate: kwik-bookshop, bucket `bookshop`
printf '%s' "$(openssl rand -hex 32)" > /tmp/prod-secret
printf '%s' "$(cat /tmp/prod-secret)" | npx wrangler secret put AUTH_SECRET --env production
```

The entitlement service needs four things beyond the staging setup, and the first two are the ones
that quietly go wrong:

| Step | Command | Why |
| --- | --- | --- |
| its own KV | `npx wrangler kv namespace create GRANTS_PROD`, then replace the placeholder in `[[env.production.kv_namespaces]]` | wrangler does **not** inherit bindings into an environment. Miss it and production writes grants into the staging namespace, where a staging wipe deletes them |
| the six vars | state `VERIFY_MODE`, `TOKEN_TTL`, `PRODUCTS`, `APPLE_BUNDLE_ID`, `APPLE_ENV`, `GOOGLE_PACKAGE_NAME` under `[env.production.vars]` | `vars` are not inherited either. `wrangler deploy --env production --dry-run` warns when one is missing, and the service refuses rather than guesses — see below |
| the shared secret | `printf '%s' "$(cat /tmp/prod-secret)" \| npx wrangler secret put AUTH_SECRET --env production` | must equal the production gate's `AUTH_SECRET`, and must not be the staging one |
| Apple | `npx wrangler secret put APPLE_PRIVATE_KEY --env production` (the `.p8`, with literal `\n`), `APPLE_KEY_ID`, `APPLE_ISSUER_ID` | App Store Server API client JWT, ES256 |
| Google | `npx wrangler secret put GOOGLE_SERVICE_ACCOUNT_JSON --env production` | `purchases.products.get`, `androidpublisher` scope |

A production Worker with an incomplete configuration does not half-work: it **fails closed**. With
`PRODUCTS` unset it answers `503 products_not_configured` instead of granting whatever a store
verifies, with a nonsensical `TOKEN_TTL` it answers `503 token_ttl_not_configured`, and `GET /health`
returns `503` with the reasons spelled out (`PRODUCTS is empty: refusing to grant anything`,
`AUTH_SECRET is not set: no token can be minted`). Check `/health` before blaming the store.

Then, in the two consoles:

- **App Store Connect** → App Information → *App Store Server Notifications* → version 2 → URL
  `https://bookshop-entitlement.<account>.workers.dev/notifications/apple`.
- **Play Console** → Monetise → *Real-time developer notifications* → a Pub/Sub topic, with a push
  subscription to `…/notifications/google`.

Set `TOKEN_TTL` to the time the largest book takes to download, not to a session. **The token's TTL is
your revocation latency**: the gate is stateless, so a refunded user keeps working until the token
they hold expires.

## Operations

| Task | Command | Notes |
| --- | --- | --- |
| repack a book | `kwik bookserver pack bookOne` then `./scripts/upload.sh --remote --bucket bookshop` | no redeploy: the object key is the request path |
| wipe staging | `./scripts/wipe-bucket.sh --remote bookshop-sandbox` | production refuses without `--i-mean-production` |
| revoke one user | `npx wrangler kv key delete "user:u_8f21" --namespace-id <id> --remote` | also delete `txn:<platform>:<id>` or a replay re-grants |
| inspect a grant | `npx wrangler kv key get "user:u_8f21" --namespace-id <id> --remote` | the value is the list of books |
| rotate the secret | new value → `secret put AUTH_SECRET` on **both** Workers | every live token starts answering 401; the app refreshes on the next `403` or launch. Do it in low traffic |
| watch the gate | `npx wrangler tail kwik-bookshop` | 401 spike = secret mismatch; 403 spike = clients not refreshing |
| check the service | `curl -s https://bookshop-entitlement.<account>.workers.dev/health` | returns `{verifyMode, tokenTtl, apple, google, grants}` |
| a `501` from `/entitlement` | — | `verification_not_configured`: a credential is missing; **fail-closed by design**, never an accept |

Two things to write down for whoever is on call:

1. **Apple refunds do not arrive yet.** `/notifications/apple` answers `501` in `live` mode because the
   ASSN JWS chain is not validated in this implementation. Until it is, revoke Apple refunds by hand
   (the `kv key delete` pair above) and treat `TOKEN_TTL` as the exposure window.
2. **Google refunds do arrive** — the RTDN route parses and revokes; the proof asserts it.

## What this page does not claim

The live verification paths are written but unexercised here: no Apple `.p8` and no Play service
account were used, so what is proven is the shape of the requests and the fail-closed behaviour, not
the stores' answers. The identity in the sample is a per-install id, which bounds the guarantee — a
deployment with real accounts should use the account id as `user` and keep `storeUser` as the
cross-check. And the production KV binding is missing from `wrangler.toml` today; the table above is
the fix.
