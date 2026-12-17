---
name: pause
description: Pause the current workflow; no phase can start until /resume.
disable-model-invocation: true
argument-hint: ""
---
# /pause

Arguments: $ARGUMENTS

Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py pause`, confirm where it stopped and that nothing further will run until `/resume`.
