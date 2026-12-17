# Workflow: full growth audit

Run the phases in this order, one at a time: `init` → `market-research` → `product-audit` → `website-audit` → `content-strategy` → `conversion-strategy` → `seo-audit`.

For each phase:
1. Check `python3 pgs status`. If the phase is already approved and its evidence is fresh, say so and skip it (never silently: list it as "already approved, reused").
2. Run that phase's command procedure (read its skill's SKILL.md and workflow).
3. Produce its report, summarise findings and recommendations, ask for approval, **stop and wait**. Do not continue in the same turn.
4. The user decides with `/approve`, `/approve R1,R3`, `/revise`, `/reject` or `/pause`. When they run `/full-growth-audit` again (or `/resume`), continue with the first phase that is not approved.
5. If a phase cannot run for missing access, explain the limitation, ask only for the specific permission needed, and offer to continue with reduced scope after the user decides.

When all seven are approved, write `growth/reports/full-growth-audit-report.md`: executive summary, one section per phase (status, top findings), the consolidated recommendation list with statuses (R-IDs, priority, approved/rejected/pending), limitations, and the recommended next command (`/implement R…`). This summary report needs no approval of its own. Implementation is never part of the audit.
