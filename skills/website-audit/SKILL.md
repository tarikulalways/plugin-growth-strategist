---
name: website-audit
description: Audit the live website and its repo for how well it answers customer pain points; builds the pain-point-to-content matrix, finds unsupported claims, and uses GA4 only if truly connected. Needs approved /product-audit.
disable-model-invocation: true
argument-hint: "[optional focus or note]"
---
# /website-audit

User note (may be empty): $ARGUMENTS

1. Read ${CLAUDE_PLUGIN_ROOT}/references/phase-protocol.md and follow it for phase `website-audit`.
2. Then follow ${CLAUDE_PLUGIN_ROOT}/workflows/website-content-gap.md.

Remember: read-only, evidence-labelled, report to `growth/reports/website-audit-report.md`, register recommendations, then stop and wait for `/approve`.
