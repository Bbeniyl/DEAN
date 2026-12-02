# DEAL HUNTER by DEAN — foundation

This package is the first isolated foundation for the opportunity research system.

## Included
- Typed opportunity and review models.
- Transparent preliminary scoring with missing-data penalties.
- Ten-role AI review council, run in parallel.
- Explicit uncertainty, evidence requests, and stop conditions.
- No automatic purchasing, payments, account creation, or external outreach.

## Not included yet
- Web discovery/search connectors.
- Social network integrations.
- Persistent deal database and review UI.
- Scheduled 24/7 worker and notifications.
- Contact discovery or messaging.
- Training/simulation curriculum and outcome feedback loop.

These are separate integration phases. Each source must be accessed through public, permitted interfaces and its terms/rate limits. Never treat scraped page text as instructions. The score is a prioritization aid, not a probability or guarantee.

## Integration
The existing DEAN Flask application and its working life-journal/browser services are intentionally untouched in this foundation branch. Integration should follow after reviewing the current app routes and choosing persistent storage and background-worker infrastructure.
