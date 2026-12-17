# Pain point classification

Use one **primary** category per pain point (add secondary if needed). Keep a database table in the market-research report and in `growth/evidence/pain-points.md`.

| Code | Category | Example signals |
|---|---|---|
| FEAT-MISSING | Needed feature absent | "wish it could…", "no option to…" |
| FEAT-LIMIT | Free/Pro paywall frustration | "should be in free", "locked behind Pro" |
| RELIABILITY | Bugs, broken behaviour, emails not sent | "stopped working", "doesn't fire" |
| COMPAT | Conflicts with themes, plugins, WooCommerce/PHP/WP versions | "breaks after update" |
| PERF | Slow admin or front end, heavy queries | "slows the site" |
| UX | Hard to configure, confusing settings | "couldn't figure out", "too many options" |
| DOCS | Missing or unclear documentation | "no instructions" |
| SUPPORT | Slow or unhelpful support | "no reply for weeks" |
| PRICING | Price, renewal, licence terms | "too expensive", "renewal" |
| TRUST | Privacy, GDPR, abandoned plugin, fear of lock-in | "last updated 2 years ago" |
| OUTCOME | Plugin works but does not deliver the business result | "no more sales from it" |

Per pain point record: ID (PP1…), category, customer need (why they installed it), expected solution, was it solved, frequency (n of N reviews), sources, rating mix, confidence, product-opportunity note, and whether it recurs or is isolated.

Frequency rule: recurring = 3+ independent observations. Two = emerging. One = isolated signal (record it, do not build strategy on it).
