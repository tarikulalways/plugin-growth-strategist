# Evidence standards

Every important statement in every report is traceable to evidence. This file is the single source of truth; commands link here instead of repeating it.

## Labels (use on every finding)
- **FACT** – directly verified (a file, a page, a number from an authorised data source).
- **OBSERVATION** – directly seen in a website, review, forum thread or codebase, but not independently confirmed.
- **HYPOTHESIS** – a plausible explanation that still needs validation. Say what would validate it.
- **RECOMMENDATION** – a proposed action. Must cite at least one FACT or OBSERVATION and carry an ID (R1, R2 …).

## What to record per source type
- **Review / forum post:** source URL, rating, date (if shown), short relevant excerpt (keep excerpts brief, quote only what is needed), pain-point class, confidence.
- **Product claim:** file path and line (`src/Foo.php:120`) plus a one-line trace of what the code really does and its limits.
- **Website claim:** page URL (and section).
- **Analytics:** property, report period, metric definition, dimension. Never round or extrapolate.
- **Competitor facts (features, pricing):** URL and the date it was read. Pricing goes stale quickly.

## Confidence
- **HIGH** – 5+ independent observations across 2+ sources, or directly verified in code.
- **MEDIUM** – 3-4 observations, or one reliable source.
- **LOW** – 1-2 observations. One review never proves a market trend; label it an isolated signal.
Always report sample size (e.g. "31 reviews read across 4 plugins").

## Never fabricate
Reviews, quotations, competitor features or pricing, analytics, keyword volume, rankings, backlinks, sales, conversion rates, or product capabilities. If a number is not available, write `NOT AVAILABLE – <why>` and continue.

## Access and etiquette
Respect robots directives, rate limits, logins and terms of service. Do not bypass authentication. If a source is blocked, record it under Limitations.

## New vs. known
Mark each finding **NEW**, **PREVIOUSLY APPROVED**, **UNVERIFIED ASSUMPTION** or **OUTDATED** (older than `research.stale_after_days`). Do not redo expensive research that is still fresh; read `growth/evidence/` first.

## Secrets
Never write tokens, passwords, API keys or OAuth secrets into any file, report, log or commit.
