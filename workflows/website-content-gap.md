# Workflow: website content gap

Follow [phase protocol](../references/phase-protocol.md) and [website content quality](../references/website-content-quality.md). Prerequisites: approved market research and product audit.

1. Inventory the live site (sitemap, navigation, key pages) and the website repository (templates, content files). Note any mismatch between source and live.
2. Fan out `website-auditor` for page-by-page review: homepage, product, features, pricing, FAQ, docs, blog, comparison pages, screenshots/video, nav, CTA, trust, mobile, structure, measurable performance.
3. Build the pain-point-to-website matrix for **every** approved pain point, using the product audit verdict as "My Plugin Solution". Classify coverage and cite page URLs. Do not recommend repeating content that is already adequate.
4. Cross-check website claims against the product audit: list INCORRECT OR UNSUPPORTED CLAIMS.
5. GA4: check if a GA4 tool/MCP is actually connected. If yes, report (with period and definitions) active users, sessions, country, source/medium, landing pages, engagement rate, key events, purchases if configured. If not, write `GA4 NOT AVAILABLE: <reason>` and how to connect it. Never estimate.
6. Report to `growth/reports/website-audit-report.md`.
