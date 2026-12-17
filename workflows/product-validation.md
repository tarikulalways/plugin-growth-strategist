# Workflow: product validation

Follow [phase protocol](../references/phase-protocol.md) and [product validation](../references/product-validation.md). Prerequisite: approved market research.

1. Locate Free and Pro code from config (confirm by reading plugin headers and licence checks). If Pro code is unavailable, mark Pro claims UNVERIFIED.
2. Fan out `product-auditor` over the plugin(s): feature inventory with file references, settings, workflows, notifications, integrations, email behaviour, compatibility, error handling, security/reliability, doc accuracy.
3. For **every approved pain point** assign SOLVED / PARTIALLY SOLVED / NOT SOLVED / UNVERIFIED with a traced explanation. Re-open the key files yourself for any SOLVED verdict.
4. List strengths, weaknesses, missing features, competitor comparison on verified features, and marketing claims not supported by code (from README, readme.txt and website text).
5. Report to `growth/reports/product-audit-report.md`. Product improvements are recommendations only; do not change code.
