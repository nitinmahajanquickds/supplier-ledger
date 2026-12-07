# Supplier Ledger

Static, AI-citable directory of US manufacturing suppliers. Every listing quotes the company's own website with a source link and check date. Target address: https://suppliers.rankcitations.com

Pipeline:
1. `python fetch_places.py <apify dataset id>...` merges Google Maps candidates (Apify `compass/crawler-google-places`) into `data/places.json`.
2. `python crawl.py` loads each candidate's own website and writes quoted evidence to `data/crawl/<domain>.json` (`--max-age-days 60` re-verifies stale data, `--reanalyse` recomputes from `data/raw`).
3. `python build.py` writes the site to `site/` plus `data/companies.json` and `data/build-stats.json`.
4. `python make_preview.py site /tmp/preview` makes a copy with relative links for path-prefixed hosts.

Rules (page thresholds, categories, evidence patterns, disclosure) live in `config.py`. Corrections, removals and client labels go in `data/overrides.json` keyed by domain: `{"example.com": {"remove": true}}`, `{"example.com": {"client": true}}`, `{"example.com": {"name": "Correct Name"}}`.

Public repo for GitHub Pages: nitinmahajanquickds/supplier-ledger (created 7 Dec 2026).
