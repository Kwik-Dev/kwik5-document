# Security

## Reporting a vulnerability

Use GitHub's **Private vulnerability reporting** on this repository (Security → Report a
vulnerability), or email **support@kwiksher.com**. An advisory is preferred: it stays private from
the first message and we can fix, release and disclose in one place.

Please do not open a public issue for a vulnerability. We aim to answer within a week.

## What this repository holds, and what it cannot leak

* **This repository is prose and images.** There is no executable code path, so a vulnerability here
  means a bad link or a third-party image, not remote execution.
* **Images are the sensitive part.** Only images we hold the right to publish belong in `content/`;
  `NOTICE` names the ones that came from elsewhere.
* **Do not paste credentials** into a page, even as an example — the manual is mirrored and indexed.

## Supported versions

The latest release of each channel is supported. Kwik is pre-1.0 where it is pre-1.0 — the
`version.txt` a release stamps and `kwik version` are the truth; older tags are not patched.

## Not a security boundary

Kwik's paid product is **Kwik Cloud** (GPU time and the credit ledger). Everything in this
repository runs on the user's machine and talks to no server of ours except where the user configures
one — so a bug here is a local bug, not a leak of someone else's data.
