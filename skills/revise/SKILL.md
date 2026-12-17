---
name: revise
description: Ask for revisions to the report waiting for approval; records the request and re-opens the phase so it can be re-run with your feedback.
disable-model-invocation: true
argument-hint: "<what to change>"
---
# /revise

Arguments: $ARGUMENTS

Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py revise --note "<the user's revision request>"`. Then revise the report to address the feedback: re-run only what is needed (reuse fresh evidence), keep recommendation IDs where the item still exists, re-register with `pgs.py report <phase> <path>` and ask for approval again. Do not implement anything.
