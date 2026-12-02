# DEAL HUNTER by DEAN — Product Specification (V1)

## Product goal
Build a 24/7 opportunity-research and deal-execution copilot that discovers lawful, accessible opportunities across many markets; verifies evidence; models potential returns and downside; identifies relevant counterparties; prepares a practical execution and resale plan; and teaches the owner through each step.

## User-approved operating profile
- Geography: international.
- Categories: open-ended, any lawful opportunity type.
- Investment ceiling: no preset ceiling; never interpret this as permission to spend.
- Risk appetite: high; high risk must be explicitly disclosed and evidence-checked.
- Minimum profit filter: none; rank opportunities by expected net value, effort, liquidity, and evidence.
- Final authority: the owner. No purchases, payments, contracts, account creation, or binding messages without explicit approval.

## Ten virtual roles
1. Opportunity scout.
2. Trader / unit-economics analyst.
3. Deal-structure and brokerage specialist (must flag licensing questions by jurisdiction).
4. Negotiator.
5. Market analyst.
6. Counterparty research analyst (public facts only; no unsupported trust claims).
7. Risk officer / red team.
8. Operations and logistics lead.
9. Sales and exit strategist.
10. Chief strategist / synthesis lead.

The roles must disagree where warranted. The synthesis must preserve minority objections, distinguish verified facts from assumptions, and request missing evidence rather than fabricate consensus.

## End-to-end workflow
1. Discover public/authorized sources and record provenance, timestamps, terms/access method, and source URL.
2. Normalize candidate opportunities and deduplicate.
3. Enrich with comparable listings and evidence of completed transactions where available.
4. Estimate gross margin, all-in costs, cash tied up, time to exit, liquidity, and downside scenarios.
5. Research sellers/buyers/suppliers using lawful public information. Do not infer identity or reliability from appearance or weak signals.
6. Red-team fraud, title/ownership, authenticity, condition, legal/tax/licensing, sanctions, import/export, privacy, and payment risks as applicable.
7. Produce at least two execution paths (principal resale vs. agency/consignment/other lawful structure) where relevant.
8. Create a physical checklist, document checklist, negotiation plan, buyer acquisition plan, logistics plan, and fallback/exit plan.
9. Teach the owner: explain the reasoning, scripts, questions, common mistakes, and when to use qualified professionals.
10. Require human approval at every consequential external action.
11. Record outcomes and lessons; use them to improve ranking and playbooks, with provenance and correction history.

## Opportunity report required fields
- Original source URL and capture time.
- Raw seller claims, clearly labeled unverified.
- Asking price/currency and valuation evidence.
- Comparable prices and whether they are asking prices or completed sales.
- All-in cost model and sensitivity ranges.
- Potential net profit and cash requirement.
- Time-to-sale and liquidity assumptions.
- Counterparty verification steps.
- Legal / tax / licensing questions by jurisdiction.
- Fraud and operational red flags.
- Recommended execution path and alternatives.
- Buyer personas and lawful contact paths.
- Negotiation script and walk-away conditions.
- Physical inspection, documents, payment, transfer, transport, storage and resale checklists.
- Confidence, missing evidence, minority objections, and explicit decision state.

## Learning and simulation
- Build original lessons from lawful source material: open research, public guidance, licensed materials, case studies, and documented outcomes.
- Do not claim access to every course or all internet knowledge.
- Simulate seller, buyer, negotiator, risk officer, and reviewer roles.
- Grade practice on preparation, questions, evidence, negotiation discipline, risk handling, and execution.
- Capture post-deal outcomes and distinguish causal evidence from anecdotes.

## Access and safety boundaries
- Use official APIs, search APIs, feeds, public pages, or other explicitly permitted access.
- Respect platform terms, rate limits, robots directives where applicable, authentication, and privacy restrictions.
- No credential sharing in chat, scraping behind login without authorization, bypassing CAPTCHAs/paywalls, impersonation, spam, or unauthorized account access.
- Public contact data is not proof of trustworthiness. Minimize personal data collection.
- Never make legal, tax, authenticity, or financial guarantees. Flag when licensed professionals are needed.
- No autonomous payments, purchases, contracts, or binding offers.

## Architecture roadmap
A. Foundation package: models, transparent scoring, ten-role review council. (Initial implementation)
B. Source registry and search adapters with provenance/rate limits.
C. Persistent Postgres schema for opportunities, sources, evidence, reviews, contacts, learning notes, and outcomes.
D. Background worker + scheduler for recurring discovery and retries.
E. Deal dashboard, alerting, deduplication, filters, and approval queue.
F. Counterparty research and buyer discovery using permitted public sources.
G. Deal playbooks, simulations, and personalized learning.
H. Human-approved communication and execution workflows.
I. Evaluation: false-positive rate, evidence completeness, realized net profit, time-to-close, losses, and learning quality.

## Non-goals for V1
- Scanning literally every URL on the internet.
- Guaranteeing profitable opportunities.
- Treating model opinions as ten independent human experts.
- Automating transactions or bypassing platform access restrictions.
- Assuming all deal types are unregulated.
