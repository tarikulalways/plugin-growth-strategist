---
name: resume
description: Resume a paused workflow. Approval gates still apply.
disable-model-invocation: true
argument-hint: ""
---
# /resume

Arguments: $ARGUMENTS

Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py resume`, then `pgs.py status`, and tell the user the recommended next command. Do not start the next phase automatically.
