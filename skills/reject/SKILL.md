---
name: reject
description: Reject the report waiting for approval, or only the listed recommendation IDs. Rejected items are never implemented.
disable-model-invocation: true
argument-hint: "[R1,R3] [reason]"
---
# /reject

Arguments: $ARGUMENTS

Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py reject` with `--recs` for any IDs given and `--note` for a reason the user typed. Show the output and say what remains pending. Do not start any other work.
