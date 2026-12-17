# Workflow: market research

Follow [phase protocol](../references/phase-protocol.md). Method: [competitor analysis](../references/competitor-analysis.md), [review analysis](../references/customer-review-analysis.md), [pain-point classes](../references/pain-point-classification.md).

1. Confirm the competitor list from config; discover more (direct and indirect). Show the final list in the report with the reason each was included.
2. Fan out `competitor-researcher` (one invocation per 2-3 competitors, in parallel) for listing, site, pricing, Free vs Pro, docs, changelog, positioning.
3. Fan out `customer-researcher` per competitor for reviews at all five ratings and the support forum.
4. Merge: dedupe pain points, count independent observations, set confidence, record sample sizes.
5. Build the competitor comparison matrix and the pain point database (ID, class, need, expectation, solved by competitor?, frequency, sources, confidence, opportunity).
6. Report to `growth/reports/market-research-report.md`. Recommendations at this stage are research-level (e.g. "validate PP4 in product audit", content themes), not code changes.
