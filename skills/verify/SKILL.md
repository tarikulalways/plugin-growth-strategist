---
name: verify
description: Verify implemented changes against approved recommendations: build, tests, links, rendering, responsive layout, SEO metadata, content and feature-claim accuracy, CTA behaviour, accessibility. Reports only checks that actually ran.
disable-model-invocation: true
argument-hint: "[R-ids, default: all implemented]"
---
# /verify

IDs (default all implemented): $ARGUMENTS

1. `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py status`; read `growth/reports/implementation-report.md` and the approved reports for those IDs. If nothing is implemented, say so and stop.
2. Inspect the branch diff. Confirm every change maps to an approved ID and nothing else changed (list any out-of-scope change).
3. Run what exists and **record the real result of each**: build, tests, link check, page rendering (browser tools if available), responsive widths (e.g. 375/768/1280), SEO metadata (title, description, canonical, headings), content accuracy and feature-claim accuracy against the product audit, CTA behaviour, practical accessibility (alt text, labels, contrast, headings).
4. A check that could not run is reported as NOT RUN with the reason; never as passed.
5. Write `growth/reports/verification-report.md` (per ID: expected vs actual, pass/fail/partial, evidence). Record with `pgs.py verify-log <pass|fail|partial> growth/reports/verification-report.md --recs R1,R3` (use `pass` only if every check for those IDs actually passed).
6. Do not fix or commit anything here; list follow-ups and ask what to do.
