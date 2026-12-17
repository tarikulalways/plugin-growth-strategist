# Workflow: implementation (approved recommendations only)

1. `python3 pgs status` and `python3 pgs rec-list`. Determine the target IDs: the IDs the user passed to `/implement`, or, if none, ask which approved IDs. Never default to "everything".
2. `python3 pgs gate-implement R1,R3`. If it fails, stop and show which IDs are not approved. Do not implement rejected, proposed or unknown IDs.
3. Re-read the approved reports for each ID (WHY, WHAT, HOW). Re-confirm any claim you will publish against the product audit; never introduce features that do not exist, invented testimonials, statistics or performance claims.
4. Identify the repository (website repo, plugin repo for readme.txt, etc.). Run `git status`. If there are uncommitted changes the user did not ask you to touch, do not overwrite them: work on a new branch from the current HEAD and leave their files alone, or stop and ask if conflict is unavoidable.
5. Create a safe branch: `git switch -c growth/<short-ids-slug>`.
6. Inspect affected files, then make small, reviewable edits. Preserve existing functionality and unrelated changes.
7. Show `git diff --stat` and the diff to the user.
8. Do **not** commit, merge, push, deploy or publish to WordPress.org unless the user explicitly asks for that action in this conversation. When they do, record it with `python3 pgs authorize <commit|merge|deploy|wporg-publish>` and gate the action with `python3 pgs check-auth <scope>` immediately before doing it (single use).
9. `python3 pgs impl-log R1,R3 <branch> "<summary>"`, write `growth/reports/implementation-report.md` (IDs, files changed, diff summary, what was deliberately not done, how to verify, how to roll back), then ask the user to review and run `/verify`.
