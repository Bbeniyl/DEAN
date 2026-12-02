# DEAL HUNTER — Zero-Cost-First Build Plan

## Objective
Build and validate a useful first version with **$0 in new recurring spend**. Existing ChatGPT access, GitHub, and the already-created Render free services are treated as available infrastructure, but their free-tier limits are respected. No paid API, paid database, paid worker, or upgrade is required for this phase.

This is a best-effort zero-cost MVP, not a promise of unlimited uptime or unlimited worldwide coverage.

## Decisions for Phase 1

### 1. No OpenAI API dependency
- Do not call the OpenAI API from the deployed application in Phase 1.
- Use deterministic code for parsing, normalization, deduplication, basic arithmetic, and transparent scoring.
- Use the user's existing ChatGPT conversation as the human-in-the-loop analysis layer: the app prepares an evidence packet; the user can ask ChatGPT to perform the deeper ten-role review.
- Keep the model adapter interface so a paid or free model provider can be added later, but disabled by default.
- Never assume a ChatGPT subscription includes API credits.

### 2. Search without a paid search API
Start with sources that explicitly expose public RSS/Atom feeds or documented public APIs and permit the intended use. Add source adapters one at a time, with source URL, capture time, access method, terms/limits notes, and raw claim provenance.
- No generic scraping of arbitrary websites.
- No bypassing logins, paywalls, CAPTCHAs, anti-bot controls, or platform restrictions.
- User-submitted public URLs are supported as a manual intake path.
- Optional later: Tavily's published free tier currently advertises 1,000 API credits/month without a credit card. It is optional, not a prerequisite, and must stop at the free quota; no automatic upgrade or paid fallback.

### 3. Scheduling without a paid background worker
- Use GitHub Actions scheduled/manual workflows for low-frequency discovery and tests, subject to the repository's visibility, included minutes, and current GitHub limits.
- Start with a small schedule (for example, once or twice daily), not continuous crawling.
- If Actions is unavailable or its limits are reached, manual runs remain possible.
- Do not rely on a Render Free web service for always-on background work: Render documents that free web services spin down after 15 minutes idle and have other restrictions.

### 4. Storage without a paid database
- Phase 1 stores normalized snapshots and learning records as versioned JSON files in the existing repository, with access matching the repository's privacy setting.
- Do not store secrets, sensitive personal data, or unnecessary contact details in the repository.
- Add export/import and periodic backup instructions.
- Do not use Render Free Postgres as the long-term system of record: Render documents that Free Postgres expires after 30 days and has no backups.
- Revisit a database only when actual volume or workflow requirements justify it and a durable free option has been verified.

### 5. Existing hosting
- Keep the current Render free service for the user-facing interface if it can host the MVP within its limits.
- No plan upgrade, new paid service, paid disk, or paid database.
- Avoid deployment to production until the branch passes tests and the user approves.

## Phase 1 deliverables
1. Source registry with a strict allow-list of RSS/Atom/documented public APIs.
2. Feed/API adapters with rate limits, provenance, retries, and deduplication.
3. Local/Actions-run pipeline that produces a structured candidate list.
4. Transparent rule-based cost/profit estimates; every unknown cost is explicitly marked unknown, never silently treated as zero.
5. A compact evidence packet per opportunity for manual ten-role review in ChatGPT.
6. JSON snapshot persistence and export.
7. Tests using fixture data; no external API keys required for tests.
8. A visible "free-tier limits / last run / source coverage" status in the dashboard.

## Guardrails
- $0 new spend is the target for Phase 1. If a required capability cannot be delivered within that constraint, pause and present alternatives before proceeding.
- No billing-enabled API keys, paid plan upgrades, purchases, account creation, messages, contracts, or other consequential external actions without explicit user approval.
- Never describe a source list as "the whole internet." Report exactly which sources were checked and when.
- Never present asking prices as completed-sale evidence.
- Never claim a counterparty is trustworthy based only on public profile data.
- Clearly distinguish verified facts, seller claims, estimates, assumptions, and missing evidence.

## Known free-tier constraints verified for planning
- Tavily pricing page currently advertises 1,000 free API credits/month without a credit card; free access can change and requests stop when quota is exhausted.
- Render Free web services spin down after 15 minutes without inbound traffic; local filesystem changes are ephemeral.
- Render Free Postgres is limited to 1 GB, expires after 30 days, and has no backups.
- GitHub Free currently lists 2,000 Actions minutes/month for private repositories and free Actions minutes for public repositories; repository visibility and current billing settings must be checked before relying on this.

## Phase 2 — only after Phase 1 works
- Compare optional free search/model providers and verify terms, quota, reliability, and privacy.
- Add deeper model analysis only with a hard budget cap and explicit approval.
- Add durable storage only after evaluating exportability, retention, backups, and actual cost.
- Expand sources based on measured quality, not source count.
