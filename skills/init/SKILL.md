---
name: init
description: Initialise a growth project for a WordPress plugin: inspect Free/Pro repos and the website repo, find competitors, check which browser/search/GA4 tools truly work, create the config and state, and write the initial project report. Run first.
disable-model-invocation: true
argument-hint: "[free-repo-path] [pro-repo-path] [website-url] [website-repo-path]"
---
# /init

Arguments (optional, any order of the above): $ARGUMENTS

Note: when the plugin is installed this is `/plugin-growth-strategist:init` (it can collide with Claude Code's built-in `/init`).

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py setup` to create `./growth` (config, state, reports, evidence) without overwriting existing files.
2. Read ${CLAUDE_PLUGIN_ROOT}/references/evidence-standards.md. Then `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pgs.py start init`.
3. **Discover, do not ask.** From the arguments and the current directory: find the Free plugin (main file header, readme.txt, version), the Pro plugin or Pro code inside the same repo (licence checks, Pro folders), the website repo and live URL (package.json, config, CNAME, README). Ask the user only for what cannot be found.
4. **Competitors:** propose direct and indirect competitors via WordPress.org search and web search (mark as proposed; `/market-research` verifies them).
5. **Access check (actually test, never assume):** browser tools, web search/fetch, the live website reachable, GA4 (is a GA4 connector/MCP present, can it read the configured property, which metrics?), git state of each repo. Record each as available / limited / unavailable with the reason, and the exact setup step for anything missing. Never write credentials anywhere.
6. Fill `growth/config/project.yaml` with only verified values (leave unknown fields empty).
7. Write `growth/reports/initial-project-report.md` using ${CLAUDE_PLUGIN_ROOT}/references/report-template.md (sections 4-9 may be short). Register recommendations (e.g. "grant GA4 read access") with `pgs.py rec-add init ...`, then `pgs.py report init growth/reports/initial-project-report.md`.
8. Summarise and stop. Ask the user to review and `/approve` before `/market-research`.
