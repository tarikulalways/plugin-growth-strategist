---
name: approve
description: Approve the report waiting for approval (all its recommendations), or only the listed IDs (/approve R1,R3). Records the decision in the approval log.
disable-model-invocation: true
argument-hint: "[R1,R3]"
---
# /approve

Arguments: $ARGUMENTS

Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py approve`, adding `--recs R1,R3` only if the user typed IDs (no IDs = the whole current report). If it errors because nothing is pending, say so; never approve anything else. Show the script output, then the recommended next command. Approval opens the gate for the next phase and for `/implement` of the approved IDs only.
