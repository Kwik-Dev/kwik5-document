---
title: Store Purchases, Verified
weight: 4
aliases:
  - "/advanced/bookstore/paid_iap/"
translation: pending
translation_note: English body; Japanese pending
---

Selling a book through the App Store or Google Play looks solved: `iap_badger` takes the money and
records `unlock_<book>` on the device. But that flag lives in the app's own storage, and the bookshop
that serves the pages is a server. Those two facts have to be reconciled, or the shop is either open
to everyone or closed to paying customers.

This page is the design for that reconciliation — **model C**: the store's transaction is verified by
a server you own, that server decides who is entitled to which book, and the Worker that gates the
bytes only ever checks a signature.

> Everything described here now exists in the two repositories — the plugin hands your code the
> transaction, and the sample carries an entitlement service with a script that proves the chain in
> debug mode. Neither is in a release yet, and the live halves (Apple, Google, their refund
> notifications) need your store credentials. The last section is the status, piece by piece.

The work itself — two Workers, the two environment pairs, the secret both of them share, and the
operations you run afterwards — is [Store Purchases, Setup]({{% relref "paid_iap_setup.md" %}}).

## The two truths that must agree

| | decides | lives in | can be forged |
| --- | --- | --- | --- |
| the store | that money changed hands | Apple / Google | no |
| the device | that this install may open the book | `iap_badger` inventory | **yes**, it is local storage |
| the server (this page) | that this **user** owns **this book** | your database | no, if the transaction was verified |

A bookshop that trusts only the device is open to anyone who edits the device. A bookshop that trusts
only the store cannot tell who is asking. Model C joins them: the store's proof is verified once, the
result is stored against a user, and access is granted per request by a token.

## The flow, end to end

```mermaid
sequenceDiagram
    autonumber
    participant U as Reader
    participant App as Solar2D app<br>IAPBadger
    participant S as App Store / Google Play
    participant E as Entitlement service<br>holds AUTH_SECRET
    participant W as Worker<br>verifies tokens
    participant R as R2<br>private bucket

    U->>App: tap bookOne, buy
    App->>S: store.purchase(productId)
    S-->>App: transaction{receipt, identifier, productIdentifier, userId, state}
    App->>E: POST /entitlement {user, platform, productId, receipt, identifier}
    E->>S: verify: App Store Server API / Play Developer API
    S-->>E: valid, purchased, not refunded
    E->>E: upsert user → bookOne (keyed by transaction id)
    E-->>App: 200 {token: HS256(sub=bookOne, uid, exp)}

    App->>W: GET /bookshop/bookOne/assets.json<br>Authorization: Bearer token
    W->>W: verify HMAC with env.AUTH_SECRET
    W->>R: get bookshop/bookOne/assets.json
    R-->>W: object
    W-->>App: 200 manifest
    App->>W: GET /bookshop/bookOne/images/page1.zip (same token)
    W-->>App: 200 zip bytes
```

Three properties of that diagram matter more than the rest:

- **the app never holds `AUTH_SECRET`.** It holds a token: a signature with an expiry. The key that
  produces signatures exists only in the entitlement service and in the Worker's environment.
- **verification happens once, at purchase**, not on every download. Downloads cost a signature check.
- **the token is short-lived**, so a refund or a revoked account takes effect by *not* renewing it.

## A second device, a refund, an expired token

The same machinery covers the three cases that break naive designs.

```mermaid
sequenceDiagram
    autonumber
    participant App as App on device 2
    participant S as App Store / Google Play
    participant E as Entitlement service
    participant W as Worker

    Note over App,S: restore: no new money, same proof
    App->>S: store.restore()
    S-->>App: transaction{…, originalIdentifier}
    App->>E: POST /entitlement (same receipt, new device)
    E-->>App: 200 {token}   (idempotent on transaction id)

    Note over S,E: refund / revocation
    S->>E: ASSN v2 / RTDN notification
    E->>E: delete user → bookOne
    App->>E: refresh at launch
    E-->>App: 403 not_entitled
    App->>W: (no token) → 401 · book stays unreachable

    Note over App,W: expiry mid-download
    App->>W: GET page2.zip (token expired)
    W-->>App: 403 token expired
    App->>E: refresh
    E-->>App: 200 {new token}
    App->>W: retry once → 200
```

The `403 → refresh → retry once` step is already the plugin's behaviour; the 401/403 split is what
makes it possible (see [the contract]({{% relref "server.md" %}}#the-worker-answers-four-statuses)).

**A refund does not retract a token that has already been issued.** The Worker is stateless: it checks
a signature and an expiry, so a token minted before the refund keeps working until `exp`. That is why
`exp` is sized to a download rather than a session — **the token's TTL is the revocation latency** —
and why the reference proof asserts the surviving token instead of pretending it fails. Instant
revocation would need the gate to ask a store on every request, which is the round trip this design
exists to avoid.

## Requirements, by side

### The app (Solar2D + IAPBadger)

| # | Requirement | Notes |
| --- | --- | --- |
| A1 | Capture the transaction the store returns | `iap_badger` already passes it to the purchase listener: `productIdentifier`, `receipt`, `signature`, `identifier`, `originalReceipt`, `userId`, `state`. The plugin currently forwards only the product name — this is the one blocking change. |
| A2 | Have an identity to attach it to | a login, a licence key, or a first-launch account. Without it the verified transaction is a bearer blob anyone can replay. |
| A3 | POST the transaction to the entitlement service | once per purchase and once per restore; retry with backoff, idempotent by transaction id. |
| A4 | Cache the token, never the key | refresh at launch and on `403`; `auth(book)` returns `{ Authorization = "Bearer " .. token }`. |
| A5 | Keep working offline for content already on the device | `<book>/copyright.txt` decides that, not the server. |
| A6 | Never ship `AUTH_SECRET` | Lua bytecode is readable; a shipped key makes the gate decorative. |

### The entitlement service (yours)

| # | Requirement | Notes |
| --- | --- | --- |
| E1 | Verify the transaction with the store | Apple: App Store Server API (`GET /inApps/v1/transactions/{id}`, JWT signed with your `.p8`) or legacy `verifyReceipt`. Google: `purchases.products.get` with a service account. Keys stay here. |
| E2 | Store `user → books`, keyed by transaction id | idempotent: a restore, a replay, or a double-tap must not create a second grant. |
| E3 | Mint short-lived HS256 tokens | `sub` = the book (or the whole shop), `uid`, `iat`, `exp`. Size `exp` to the largest download, not to the smallest. |
| E4 | Listen for refunds and revocations | Apple App Store Server Notifications V2, Google Real-time Developer Notifications. A refund must delete the grant, not just hide it. |
| E5 | Answer quickly and without receipts in logs | one round trip at purchase; store the transaction id, not the receipt blob. |

### The Worker (already built)

| # | Requirement | Notes |
| --- | --- | --- |
| W1 | Verify the signature with `env.AUTH_SECRET` | constant-time compare; no bucket credentials in the app. |
| W2 | Answer `401` anonymous, `403` bad/expired, `404` missing, `200` object | the store's retry policy depends on exactly this split. |
| W3 | Scope a token to a book where possible | `sub` in the path; it is why a `bookOne` token cannot read `bookFree`. |
| W4 | Stream from a private bucket only | no public bucket URL, no signed-URL leakage in `assets.json`. |

## The endpoints this design needs

```
POST /entitlement
{ "user": "u_8f21", "platform": "apple", "productId": "bookOne",
  "receipt": "<base64>", "identifier": "<transaction id>" }

200 { "token": "eyJhbGciOiJIUzI1NiJ9…", "expiresAt": 1797318000 }
403 { "error": "not_entitled" }
409 { "error": "already_entitled" }          // optional, for a friendly UI
```

```
POST /notifications/apple     // ASSN V2 signedPayload
POST /notifications/google    // RTDN Pub/Sub push
204
```

One endpoint the diagrams imply but the list above needs: the app has to be able to ask again. A
refund, a reinstall or a token that expired mid-download all end with the app holding no usable token,
and re-sending a receipt it no longer has is not an option:

```
GET /entitlement?user=u_8f21[&book=bookOne]
200 { "token": "…", "expiresAt": 1797318000 }   // scoped to what that user owns
403 { "error": "not_entitled" }
```

The token is what the Worker sees:

```json
{ "sub": "bookOne", "uid": "u_8f21", "iat": 1797314400, "exp": 1797318000 }
```

`sub` must match what your Worker checks. In the reference test bed it must appear in the request
path, which is what stops a token for one book being used on another.

## Testing without Apple or Google

`iap_badger` runs in **debug mode on the Simulator**, so purchases complete without a real store. Give
the entitlement service a `VERIFY_MODE` of its own:

| mode | behaviour | use |
| --- | --- | --- |
| `debug` | accepts the Simulator's synthetic transactions, refuses anything with a real-app receipt | running the whole chain locally, in CI |
| `live` | only real store responses count | staging and production |

Two things `live` must refuse rather than trust, and the reference implementation does: a receipt it
cannot verify (Apple's `.p8` / Play's service account missing → `501`, never an accept), and an Apple
notification whose JWS chain it cannot validate — ASSN payloads are signed, and a deployment that
cannot check Apple's certificate chain must answer `501` for `/notifications/apple` rather than
believe the body.

That mirrors the `GATE_MODE` switch on the Worker (`strict`, `forbid-once`, `reject-all`), which is what
made the `403`-retry path observable without waiting for a token to expire.

## What exists today, and what has to be built

| Piece | State |
| --- | --- |
| `book.url`, `book.headers`, `book.auth(book)` | **shipped** (`20261215-0626`) |
| `401` no retry, `403` retried exactly once, per-book failure, unreachable ≠ not purchased | **shipped** |
| Worker verifying HS256, private bucket, 401/403/404/200 | **shipped** as a reference (`cloudflare/` in the sample, `bookshop-testbed` in kwik5-cloud) |
| the app receiving the transaction (A1) | **implemented** on `feat/bookstore-purchase-transaction` (plugin PR): `purchaseListener(product, transaction)`, `IAP.lastTransaction`, and the transaction carried on `command:purchaseCompleted` — purchase and restore |
| identity in the bookstore (A2) | **implemented** on `feat/bookstore-model-c` (sample PR): a per-install id (`install_id.txt` in Application Support), plus `storeUser` recorded from Apple's `appAccountToken` / Google's `obfuscatedExternalAccountId`. A per-install id alone bounds the guarantee — the store's own user id is what stops a replayed receipt on another device |
| entitlement service (E1–E5) | **implemented** there too: `cloudflare/entitlement/` — `POST`/`GET /entitlement`, `/notifications/apple`, `/notifications/google`, `/health`; grants in KV; tokens minted with the gate's `AUTH_SECRET` |
| verification against Apple and Google | **shapes implemented, unverified without credentials**: ES256 client JWT + `GET /inApps/v1/transactions/{id}` (`appAccountToken`, `revocationDate → 403`), `purchases.products.get` (`obfuscatedExternalAccountId`). `VERIFY_MODE=live` answers `501` rather than accept |
| Apple ASSN chain validation | **missing on purpose**: live answers `501` for `/notifications/apple` instead of believing an unsigned body; debug parses and revokes |
| refund/revocation path | **implemented**: both notification routes revoke the grant; the token issued before the refund keeps working until `exp`, so the TTL *is* the revocation latency |
| proof of the chain | `cloudflare/entitlement/scripts/proof.mjs` — 12 assertions: purchase → token → gate `200`, idempotent replay, `409` for another subject, refund → refresh `403` → gate `401`, and the surviving pre-refund token asserted rather than pretended |

None of this is in a release yet: A1 is a plugin branch, the service is a sample branch, and neither
has been tagged. What remains unprovable without your store account is the two live halves — Apple's
or Google's answer to a real transaction, and an ASSN payload's certificate chain. Everything else is
asserted by `proof.mjs` in debug mode.
