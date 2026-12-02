# DEAL HUNTER by DEAN — no-cost discovery foundation

This package is deliberately independent from DEAN's existing Flask application.
It can collect approved public RSS/Atom feeds with Python's standard library;
it does not need an OpenAI key, paid search API, database, or third-party Python
package.

## Run locally

1. Add only feeds you have reviewed and are permitted to use to `feeds.json`.
2. For each feed, set `url` and an exact `allowed_hosts` list.
3. Run:

```bash
python -m deal_hunter.cli --config deal_hunter/feeds.json --output data/deal_hunter_snapshot.json
```

The initial registry is intentionally empty. No feed has been assumed approved.
The collector records source URL, feed URL, retrieval time, publication time,
and marks entries as `source_claim_unverified`. It does not assert that a listing
is genuine, available, correctly priced, or profitable.

## Safety and cost controls

- HTTPS only; exact host allow-list; bounded timeout and response size.
- RSS/Atom only; no arbitrary page crawling, login, CAPTCHA, paywall, or bypass.
- No API keys and no paid model calls.
- Failed feeds are reported individually; one failure does not stop other feeds.
- Missing deal costs remain unknown. Profit is not calculated until all three
  values (asking price, resale estimate, and costs) are supplied.
- JSON output is portable. A deployment must use durable storage; Render's
  ephemeral filesystem must not be treated as long-term storage.
- The existing DEAN app is not modified or deployed by this package.

## Tests

```bash
python -m unittest discover -s tests -v
```

Next integration steps: validate a small list of real feed sources and their
terms, add candidate classification with transparent unknown values, then
build a review screen. No scheduled external collection is enabled yet.
