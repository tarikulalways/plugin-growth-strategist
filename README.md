# Plugin Growth Strategist

An approval-driven [Claude Code](https://code.claude.com) plugin that helps grow a WordPress plugin with evidence instead of guesses:

**understand the product → study competitors → find real customer pain points → verify what your plugin actually solves → find website content gaps → improve presentation, trust and conversion.**

Every phase produces a report with sourced evidence and numbered recommendations (R1, R2 …). Nothing is changed until you approve it.

## Install

```bash
# from GitHub (inside Claude Code)
/plugin marketplace add tarikulalways/plugin-growth-strategist
/plugin install plugin-growth-strategist@plugin-growth-strategist

# or try it locally without installing
claude --plugin-dir /path/to/plugin-growth-strategist
```

Requirements: Claude Code, `python3` (standard library only), `git`. Optional: browser tools (Claude in Chrome), a GA4 connector/MCP. Nothing optional is mandatory; if it is missing the system says so and continues.

## Commands

Installed as a plugin, every command is also available as `/plugin-growth-strategist:<name>`. Use that form for `init`, which otherwise collides with Claude Code's built-in `/init`.

| Command | What it does |
|---|---|
| `/init` | Find Free/Pro repos, website, competitors; test which tools and GA4 really work; create config and state |
| `/market-research` | Competitors, pricing, Free vs Pro, reviews (1-5 stars), support forums → pain point database |
| `/product-audit` | Trace the real code; mark each pain point SOLVED / PARTIALLY SOLVED / NOT SOLVED / UNVERIFIED |
| `/website-audit` | Pain-point-to-page coverage matrix, unsupported claims, GA4 (only if connected) |
| `/content-strategy` | Evidence-backed content blueprint (pages, FAQ, docs, articles, comparisons, videos) |
| `/conversion-strategy` | Visitor → customer journey, measured blockers vs hypotheses |
| `/seo-audit` | Technical, on-page and content SEO; never invents volume, rankings or backlinks |
| `/full-growth-audit` | All phases in order, with an approval gate after each |
| `/implement R1,R3` | Implement only approved items on a new git branch; shows the diff |
| `/verify` | Check what was implemented; reports only checks that really ran |
| `/status` | Where things stand and what to run next |
| `/approve` `/approve R1,R3` `/reject` `/revise` `/pause` `/resume` | Your decisions |

## First run

```bash
cd ~/my-project-folder          # any folder; state is written to ./growth
claude
> /plugin-growth-strategist:init /path/to/free-plugin /path/to/pro-plugin https://my-site.example /path/to/website-repo
> /approve
> /market-research
```

Dependencies: `init` → `market-research` → `product-audit` → `website-audit` → `content-strategy` → `conversion-strategy`; `seo-audit` needs only an approved `website-audit`. A phase refuses to start while its prerequisite is not approved (enforced by `scripts/pgs.py`, not just by prompt text).

## Approval model

| Allowed by default | Needs your explicit approval |
|---|---|
| Research, read-only inspection, analysis, reports, recommendations | Editing plugin source, website or README |
| | `git commit`, merge, push |
| | Production deploy, WordPress.org publishing |

- `/approve` approves the current report and all its recommendations. `/approve R1,R3` approves only those; the rest stay pending and cannot be implemented.
- Silence is never approval. Research approval is not implementation approval.
- Approval commands are user-invoked only (`disable-model-invocation: true`), so the model cannot trigger them itself.
- Commit/merge/deploy/publish need a separate, single-use authorization recorded in the log.
- Honest limit: these are prompt rules plus a state script. They are not an OS sandbox. For hard guarantees also use Claude Code permission rules (e.g. deny `git push`) in your settings.

## Where things are stored

In the folder where you run the commands (`PGS_DIR` overrides `./growth`):

```
growth/config/project.yaml       paths, URLs, competitors (no secrets)
growth/state/state.json          phases, recommendation IDs and statuses, implementations, verifications
growth/state/approvals.jsonl     timestamped approval log
growth/evidence/                 reusable raw evidence (reviews, pain points, page inventories)
growth/reports/*.md              every report
```

Add `growth/` to the project's `.gitignore` if it should stay private. Never put tokens or passwords in these files.

## Connecting GA4 (optional)

Claude Code has no built-in GA4 access. Connect a read-only GA4 connector or MCP server you trust, restart, then run `/init`: it tests whether the property can be read. Without it, reports say `GA4 NOT AVAILABLE` and continue; no analytics numbers are ever estimated.

## Layout

```
.claude-plugin/        plugin.json, marketplace.json
skills/<command>/      one SKILL.md per command (17)
agents/                7 read-only specialist subagents
workflows/             step-by-step procedures the commands follow
references/            shared standards (evidence, templates, checklists)
config/                project.example.yaml
scripts/pgs.py         state, gates and approval log (stdlib only)
tests/test_gates.sh    fictional-data test of gates and approvals
reports/               skill build report
```

## Tests

`tests/test_gates.sh` exercises the gates, partial approvals, pause/resume and single-use authorizations with fictional data. `claude plugin validate .` checks the plugin structure.

## Known limitations

- Competitor research quality depends on the tools available in your session (web fetch/search, browser). Blocked pages are reported, not bypassed.
- No backlink, keyword-volume or ranking data without an external source you connect.
- Subagent results are checked by the main agent, but a human review of each report is the real control.

MIT licence.
