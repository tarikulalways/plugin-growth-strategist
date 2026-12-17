---
name: content-strategy
description: Create a customer-focused website content blueprint (homepage, features, use cases, Free vs Pro, pricing, FAQ, docs, tutorials, blog, comparison pages, videos, objection handling) from approved research and audits. Needs approved /website-audit.
disable-model-invocation: true
argument-hint: "[optional focus or note]"
---
# /content-strategy

User note (may be empty): $ARGUMENTS

1. Read ${CLAUDE_PLUGIN_ROOT}/references/phase-protocol.md and follow it for phase `content-strategy`.
2. Read the approved market-research, product-audit and website-audit reports and `growth/evidence/`. Use only approved findings. Optionally delegate drafting to the `content-strategist` subagent, then verify its output against the product audit.
3. For every recommended content item (homepage, problem-solution sections, feature pages, use cases, Free vs Pro, pricing, FAQ, docs, tutorials, blog articles, competitor comparison pages, demo/educational videos, objection handling) specify: target customer, pain point (PP id), search intent, main message, content objective, suggested headline, suggested page structure, product feature involved, Free or Pro relevance, CTA, supporting evidence, priority.
4. No unsupported claims; do not copy competitor text or layout. Skip content the website already covers well.
5. Report to `growth/reports/content-strategy-report.md`; register one recommendation per content item (or tight group); then stop and wait for `/approve`.
