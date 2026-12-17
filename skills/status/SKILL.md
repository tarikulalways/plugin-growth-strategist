---
name: status
description: Show growth project status: configuration, access, completed and pending phases, approvals, rejected recommendations, implemented changes, verification, and the recommended next command.
argument-hint: ""
---
# /status

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py status` (if the workspace is missing, say to run `/init`) and `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py rec-list`.
2. Read `growth/config/project.yaml` and the last lines of `growth/state/approvals.jsonl`.
3. Present: configuration completeness, available/unavailable access, completed vs pending workflows, approved reports, pending approvals, rejected recommendations, implemented changes, verification status, stale evidence (`pgs.py stale --days 30`), and one recommended next command. Read-only; change nothing.
