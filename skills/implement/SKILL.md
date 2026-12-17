---
name: implement
description: Implement only user-approved recommendations (e.g. /implement R1,R3) on a new git branch, show the diff, and write an implementation report. Never commits, merges, pushes, deploys or publishes without separate explicit approval.
disable-model-invocation: true
argument-hint: "R1,R3"
---
# /implement

Requested IDs: $ARGUMENTS

Follow ${CLAUDE_PLUGIN_ROOT}/workflows/implementation.md exactly. Hard stops: gate check fails → stop; rejected/unapproved IDs → do not touch; no invented features, testimonials, statistics or performance claims; no commit/merge/push/deploy/WordPress.org publish unless the user explicitly asks in this conversation (then record and consume the authorization with `pgs.py authorize` / `check-auth`). Report: `growth/reports/implementation-report.md`.
