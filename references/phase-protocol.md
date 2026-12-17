# Phase protocol (shared by every research/audit command)

Run in the user's project directory. The script path is `${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py`; abbreviate it as `pgs` below. State lives in `./growth` (override with env `PGS_DIR`).

## Before work
1. If `growth/state/state.json` is missing, run `python3 pgs setup`, then tell the user to run `/init` first (unless this IS init).
2. Run `python3 pgs start <phase>`. If it fails, the approval gate is closed or the workflow is paused: **stop**, tell the user exactly what must be approved first, and do nothing else. Never work around a closed gate.
3. Read [evidence-standards](evidence-standards.md) and [report-template](report-template.md). Read `growth/config/project.yaml` and earlier **approved** reports; treat them as input. Check `growth/evidence/` for fresh evidence and reuse it (see staleness in `config`).

## During work
- Read-only everywhere. Do not edit plugin or website source, readme files, or git history. Writing under `growth/` is allowed.
- Use the specialist subagents of this plugin for wide fan-out work when they exist (names in each command). Give each a precise scope and ask for findings with sources. Verify their key claims yourself before writing them up: a subagent's report is evidence to check, not a verdict.
- Save raw evidence to `growth/evidence/` (reviews, pain points, page inventories) so later phases do not repeat the research.
- Check tools before relying on them: if a browser, search, or GA4 tool is not actually available, say so and continue with what is. Never assume access.

## After work
1. Write the report to `growth/reports/<report-name>.md` following the template.
2. Register each recommendation: `python3 pgs rec-add <phase> <CRITICAL|HIGH|MEDIUM|LOW> <LOW|MEDIUM|HIGH> "<title>"`. Use the ID it prints (R1, R2 …) in the report.
3. Run `python3 pgs report <phase> growth/reports/<report-name>.md`.
4. Reply with: a short summary, the top recommendations with IDs, limitations, and the approval commands (`/approve`, `/approve R1,R3`, `/revise`, `/reject`). Then **stop**. Silence is not approval. Do not start the next phase.

## Approval vocabulary
Only the user's own `/approve`, `/reject`, `/revise`, `/pause`, `/resume` change approval state. An approval of research is not approval of implementation; implementation needs `/implement` and the recommendations to be approved.
