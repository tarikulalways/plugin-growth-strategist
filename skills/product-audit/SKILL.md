---
name: product-audit
description: Audit the real capabilities of the Free and Pro plugin source code and classify every approved customer pain point as SOLVED, PARTIALLY SOLVED, NOT SOLVED or UNVERIFIED. Needs approved /market-research.
disable-model-invocation: true
argument-hint: "[optional focus or note]"
---
# /product-audit

User note (may be empty): $ARGUMENTS

1. Read ${CLAUDE_PLUGIN_ROOT}/references/phase-protocol.md and follow it for phase `product-audit`.
2. Then follow ${CLAUDE_PLUGIN_ROOT}/workflows/product-validation.md.

Remember: read-only, evidence-labelled, report to `growth/reports/product-audit-report.md`, register recommendations, then stop and wait for `/approve`.
