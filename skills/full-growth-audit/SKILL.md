---
name: full-growth-audit
description: Run the whole research and audit sequence (init, market-research, product-audit, website-audit, content-strategy, conversion-strategy, seo-audit) one phase at a time with an approval gate after each. Safe to re-run to continue.
disable-model-invocation: true
argument-hint: "[optional note]"
---
# /full-growth-audit

User note (may be empty): $ARGUMENTS

Follow ${CLAUDE_PLUGIN_ROOT}/workflows/full-growth-audit.md. After each phase: report, summary, recommendations, ask for approval, and **stop**. Never run two phases in one turn, never skip a phase silently, and never implement anything. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py status` first to resume from the right place.
