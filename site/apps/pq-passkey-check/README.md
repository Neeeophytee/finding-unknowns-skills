# PQ Passkey Check web bundle

This directory contains the static browser build of [smukh/pq-passkey-check](https://github.com/smukh/pq-passkey-check), version 0.1.0 (Apache-2.0). Font and bundled software licenses are included in the bundle.

To update, check out the reviewed release in that repository, run `npm ci && npm run build` with Node 24, and replace `bundle/` with its `dist/` contents. Run the site tests and `python3 scripts/build_site.py` from this repository before deploying the complete generated directory.

The site generator serves the interactive checker at `/pq-passkey-check` and its assets under `/pq-passkey-check/`. Each algorithm test and signature verification runs in the visitor’s browser. The hosting build does not receive passkey reports or credentials.
