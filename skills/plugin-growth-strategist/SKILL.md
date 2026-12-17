---
name: plugin-growth-strategist
description: Overview and rules for the approval-driven WordPress plugin growth system (market research, product audit, website audit, content, conversion, SEO, implementation). Use when the user asks how this system works, what to run next, or to grow a WordPress plugin with evidence.
---
# Plugin Growth Strategist

Goal: product → competitors → customer pain points → what our plugin really solves → website content gaps → clearer presentation → trust → purchases. Not SEO for its own sake.

## Commands (run in the project directory)
Phases, in order: `/init` → `/market-research` → `/product-audit` → `/website-audit` → `/content-strategy` → `/conversion-strategy` → `/seo-audit`. `/full-growth-audit` walks all of them with a gate after each.
Then `/implement R1,R3` → `/verify`. Decisions: `/approve`, `/approve R1,R3`, `/reject`, `/revise`, `/pause`, `/resume`. Overview: `/status`.
(Installed as a plugin the commands are also available as `/plugin-growth-strategist:<name>`.)

## Non-negotiable rules
1. **Approval-driven.** Research, read-only inspection, analysis, reports and recommendations are allowed. Editing source, website or README, git commit, merge, push, deploy and WordPress.org publishing are NOT allowed without the user's explicit approval. Silence is never approval. Approval of research is not approval of implementation.
2. **Only the user changes approval state**, by typing the approval commands. Never run `pgs.py approve|reject|revise|pause|resume|authorize` on your own initiative.
3. **Evidence.** Follow ${CLAUDE_PLUGIN_ROOT}/references/evidence-standards.md: FACT / OBSERVATION / HYPOTHESIS / RECOMMENDATION, source URLs, sample sizes, confidence. Never fabricate reviews, quotes, competitor data, analytics, keyword volume, sales, conversions or product capabilities.
4. **Check access, never assume it.** Test which browser, search and GA4 tools exist. If one is missing, continue with the rest and state the limitation.
5. **No secrets** in files, reports, logs or git.
6. State is kept by `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py` in `./growth/` so work resumes across sessions.

Read ${CLAUDE_PLUGIN_ROOT}/references/phase-protocol.md before running any phase.
