---
name: seo-audit
description: Audit technical, on-page and content SEO of the plugin website (and WordPress.org listing) without inventing keyword, ranking, backlink or Core Web Vitals data. Needs approved /website-audit.
disable-model-invocation: true
argument-hint: "[optional focus or note]"
---
# /seo-audit

User note (may be empty): $ARGUMENTS

1. Read ${CLAUDE_PLUGIN_ROOT}/references/phase-protocol.md and follow it for phase `seo-audit`.
2. Follow ${CLAUDE_PLUGIN_ROOT}/references/seo-checklist.md. Delegate wide checks to the `seo-specialist` subagent if useful; verify key findings yourself.
3. Cover technical SEO, on-page SEO, content SEO (using approved pain points and customer language) and off-page. Backlink analysis only with a reliable data source; otherwise state it is unavailable. Mark anything unmeasured `NOT AVAILABLE`.
4. Report to `growth/reports/seo-audit-report.md`; register recommendations; stop and wait for `/approve`.
