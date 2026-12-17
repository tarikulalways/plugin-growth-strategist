<div align="center">

# 🚀 Plugin Growth Strategist

**Evidence-based growth research for WordPress plugins, driven by Claude Code, controlled by your approvals.**

![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3%20(stdlib%20only)-yellow)

</div>

---

## 📖 Table of contents

1. [What it does](#-what-it-does)
2. [How it works](#-how-it-works)
3. [Install](#-install)
4. [Your first run (step by step)](#-your-first-run-step-by-step)
5. [Command reference](#-command-reference)
6. [The approval system](#-the-approval-system)
7. [Where your data is stored](#-where-your-data-is-stored)
8. [Connecting GA4 (optional)](#-connecting-ga4-optional)
9. [Troubleshooting & FAQ](#-troubleshooting--faq)
10. [What is inside this repo](#-what-is-inside-this-repo)
11. [Versioning](#-versioning)
12. [Limitations](#-limitations)

---

## ✨ What it does

Most plugin websites are built from guesses. This plugin replaces guesses with a repeatable process:

> **Understand your product → study competitors → find real customer pain points → verify what your plugin actually solves → find the gaps on your website → present the product so visitors trust it and buy.**

Give it four things and it does the research for you:

| You provide | It inspects |
|---|---|
| 🧩 Your plugin source (Free + Pro) | What each feature *really* does, traced through the code |
| 🌐 Your marketing website (URL + repo) | Whether pages answer customer questions, and whether claims are true |
| 🏁 Competitors (it also finds more) | WordPress.org listings, pricing, docs, 1-5★ reviews, support forums |
| 📊 GA4 (optional, read-only) | Real traffic and behaviour, never estimated |

Every phase ends with a **report** full of sourced evidence and numbered recommendations (**R1, R2, R3…**). **Nothing is changed until you approve it.**

---

## 🔄 How it works

```
 /init ─▶ /market-research ─▶ /product-audit ─▶ /website-audit ─▶ /content-strategy ─▶ /conversion-strategy
   │            │                   │                 │                   │                     │
 report       report              report            report              report                report
   │            │                   │                 │                   │                     │
 approve      approve             approve           approve             approve               approve
                                                       │
                                                       └─▶ /seo-audit ─▶ report ─▶ approve

          then, only for the recommendations YOU approved:

          /implement R1,R3 ─▶ diff on a new git branch ─▶ /verify ─▶ you decide what ships
```

- 🔒 **Gates are enforced by a script**, not only by instructions: a phase will not start until the phase before it is approved.
- 🧾 **Evidence labels**: every finding is a `FACT`, `OBSERVATION`, `HYPOTHESIS` or `RECOMMENDATION`, with a source URL or `file:line`.
- 🧠 **Memory across sessions**: progress is saved, so you can close Claude Code and continue tomorrow.

---

## 📦 Install

### Requirements

| Needed | Why |
|---|---|
| [Claude Code](https://code.claude.com) | Runs the commands |
| `python3` (3.8+) | State and approval-gate script, standard library only, nothing to `pip install` |
| `git` | Used by `/implement` to work on a safe branch |
| *Optional:* browser tools (Claude in Chrome) | Better page inspection |
| *Optional:* a GA4 connector / MCP server | Real analytics, see [GA4](#-connecting-ga4-optional) |

Nothing optional is mandatory. If it is missing, the report says so and the work continues.

### Option A: install from GitHub (recommended)

Run these inside Claude Code:

```text
/plugin marketplace add tarikulalways/plugin-growth-strategist
/plugin install plugin-growth-strategist@plugin-growth-strategist
```

Then restart Claude Code or run `/reload-plugins`.

### Option B: try it locally without installing

```bash
git clone https://github.com/tarikulalways/plugin-growth-strategist.git
claude --plugin-dir ./plugin-growth-strategist
```

`--plugin-dir` loads it for that session only. Handy for testing or while editing the plugin.

### Check that it works

Type `/plugin-growth-strategist:` in Claude Code. You should see the commands listed (`init`, `market-research`, `status`, …).

> ### ⚠️ Command names
> Installed plugins are namespaced: every command works as `/plugin-growth-strategist:<name>`.
> The short form (`/market-research`) works when no other command has that name.
> **Four names collide with Claude Code's own commands: `init`, `verify`, `status`, `resume`.** For those, always use the full form:
> `/plugin-growth-strategist:init`, `/plugin-growth-strategist:verify`, `/plugin-growth-strategist:status`, `/plugin-growth-strategist:resume`.

### Update to a newer version

```text
/plugin marketplace update plugin-growth-strategist
/plugin update plugin-growth-strategist@plugin-growth-strategist
```

Your project data in `growth/` is not touched by updates. See [Versioning](#-versioning).

---

## 🏁 Your first run (step by step)

**1. Open a working folder.** Any folder will do, for example `~/growth-work`. All state and reports are written to `./growth` inside it.

```bash
mkdir -p ~/growth-work && cd ~/growth-work
claude
```

**2. Initialise the project.** Point it at your code and site (paths are examples):

```text
/plugin-growth-strategist:init /home/me/plugins/my-plugin /home/me/plugins/my-plugin-pro https://my-plugin.com /home/me/sites/my-plugin-website
```

It finds the Free and Pro versions, the website, likely competitors, and **tests which tools really work** (browser, web search, GA4). It only asks questions about things it cannot discover.

**3. Read the report** at `growth/reports/initial-project-report.md`, then decide:

```text
/approve
```

**4. Run the next phases.** Each one produces a report and waits for you:

```text
/market-research        → read growth/reports/market-research-report.md → /approve
/product-audit          → read growth/reports/product-audit-report.md   → /approve
/website-audit          → read growth/reports/website-audit-report.md   → /approve
/content-strategy       → …                                             → /approve
/conversion-strategy    → …                                             → /approve
/seo-audit              → …                                             → /approve
```

Prefer one command? `/full-growth-audit` walks all phases and stops for approval after each. Run it again any time to continue where you stopped.

**5. Pick what to build.** Approve only the recommendations you want:

```text
/approve R2,R5,R7
```

**6. Implement and verify:**

```text
/implement R2,R5
/plugin-growth-strategist:verify
```

`/implement` makes the changes on a **new git branch**, shows you the diff, and stops. It never commits, merges, pushes, deploys or publishes unless you explicitly tell it to.

**7. Check progress any time:**

```text
/plugin-growth-strategist:status
```

---

## 🧭 Command reference

### Research and audit phases

| Command | Needs approved | What you get |
|---|---|---|
| `/plugin-growth-strategist:init` | nothing | Project config, access check, `initial-project-report.md` |
| `/market-research` | init | Competitor matrix, pricing, Free vs Pro, reviews at every star rating, forum themes, **pain point database** |
| `/product-audit` | market-research | What your code really does; each pain point marked **SOLVED / PARTIALLY SOLVED / NOT SOLVED / UNVERIFIED**; unsupported marketing claims |
| `/website-audit` | product-audit | **Pain-point-to-page matrix** (FULLY / PARTIALLY COVERED, MISSING, INCORRECT CLAIM), missing sections, GA4 if connected |
| `/content-strategy` | website-audit | Page-by-page content blueprint: headline, structure, message, CTA, Free/Pro, evidence |
| `/conversion-strategy` | content-strategy | Journey blockers (measured vs hypothesis), CTA, pricing, trust, tracking |
| `/seo-audit` | website-audit | Technical, on-page and content SEO; no invented volumes or rankings |
| `/full-growth-audit` | n/a | All of the above, one gate at a time, plus a final summary report |

### Build and check

| Command | What it does |
|---|---|
| `/implement R1,R3` | Implements **only** those approved items on a new branch and shows the diff |
| `/plugin-growth-strategist:verify` | Runs build, tests, link, layout, SEO-metadata and claim-accuracy checks. A check that did not run is reported as NOT RUN, never as passed |
| `/plugin-growth-strategist:status` | Phases, approvals, pending items, next command |

### Your decisions

| Command | Meaning |
|---|---|
| `/approve` | Approve the current report and all its recommendations |
| `/approve R1,R3` | Approve only those recommendations; the rest stay pending |
| `/reject` / `/reject R4` | Reject the report, or specific recommendations (never implemented) |
| `/revise <feedback>` | Ask for changes; the report is redone and comes back for approval |
| `/pause` | Freeze the workflow; nothing can start |
| `/plugin-growth-strategist:resume` | Unfreeze it (gates still apply) |

---

## 🔐 The approval system

| ✅ Allowed without asking | 🛑 Needs your explicit approval |
|---|---|
| Research | Editing plugin source, website or README |
| Read-only inspection | `git commit` |
| Analysis | `git merge` / push |
| Writing reports | Production deploy |
| Making recommendations | WordPress.org publishing |

Rules you can rely on:

- **Silence is never approval.** If nothing is waiting, `/approve` changes nothing.
- **Approving research does not approve implementation.** Implementation needs `/implement` *and* the recommendation to be approved.
- **The model cannot approve for you.** Approval commands can only be triggered by you typing them.
- **Commit / merge / deploy / publish** each need a separate, **single-use** authorization that is written to the log.
- Every decision is recorded with a timestamp in `growth/state/approvals.jsonl`.

> 💡 These controls are prompt rules plus a state script, not an operating-system sandbox. For hard guarantees, also add Claude Code permission rules in your settings, for example denying `git push`.

---

## 🗂 Where your data is stored

Created in the folder where you run the commands (set the `PGS_DIR` environment variable to use another location):

```text
growth/
├── config/project.yaml        paths, URLs, competitors (never secrets)
├── state/state.json           phases, recommendation IDs and statuses, implementations, verifications
├── state/approvals.jsonl      timestamped approval log
├── evidence/                  reusable raw evidence (reviews, pain points, page inventories)
└── reports/                   every report as Markdown
```

- Fresh evidence is **reused**, not re-researched. Evidence older than 30 days (configurable) is flagged as stale.
- Do **not** put tokens, passwords or API keys in these files. The plugin never writes them.
- Add `growth/` to your `.gitignore` if the research should stay private.

---

## 📈 Connecting GA4 (optional)

Claude Code has no built-in GA4 access. To use real analytics:

1. Set up a **read-only** GA4 connector or MCP server you trust.
2. Restart Claude Code.
3. Run `/plugin-growth-strategist:init`. It tests whether your property can actually be read and records the result.

With GA4, the website audit reports users, sessions, country, source/medium, landing pages, engagement rate, key events and purchases (if configured), always with the report period and metric definitions. Without it, reports say `GA4 NOT AVAILABLE` and continue. **Analytics numbers are never estimated.**

---

## 🛠 Troubleshooting & FAQ

**`/init` runs Claude Code's own init instead of this one.**
Use the full name: `/plugin-growth-strategist:init`. The same applies to `verify`, `status` and `resume`.

**"gate closed: … must be approved before …"**
A previous phase is not approved yet. Run `/plugin-growth-strategist:status`, read the pending report, then `/approve`.

**`/approve` says nothing is pending.**
No report is waiting. Run the next phase shown by `status`, or re-run a phase you sent back with `/revise`.

**It says a tool or GA4 is unavailable.**
Expected. It continues with the sources it has and lists the limitation. Connect the tool and re-run `/plugin-growth-strategist:init` to refresh the access check.

**Can it change my site or plugin by itself?**
No. Edits happen only through `/implement` for recommendations you approved, on a new branch. Commits, merges, pushes, deploys and WordPress.org publishing need your separate, explicit go-ahead.

**Does it invent reviews or numbers?**
It is instructed never to, and each finding must carry its source. Still, read the reports: human review is the real control. Anything unmeasurable is marked `NOT AVAILABLE`.

**I want to start over.**
Delete the `growth/` folder (or point `PGS_DIR` somewhere new) and run `init` again.

**Run the self-test** (fictional data only):

```bash
bash tests/test_gates.sh
```

---

## 🧱 What is inside this repo

```text
.claude-plugin/        plugin.json, marketplace.json
skills/<command>/      one SKILL.md per command (17)
agents/                7 read-only specialist subagents
                       competitor-researcher, customer-researcher, product-auditor,
                       website-auditor, content-strategist, conversion-analyst, seo-specialist
workflows/             step-by-step procedures the commands follow
references/            shared standards: evidence rules, report template, checklists
config/                project.example.yaml
scripts/pgs.py         state, gates, approval log (Python standard library only)
tests/test_gates.sh    fictional-data test of gates and approvals
reports/               skill build report
CHANGELOG.md           what changed in each version
```

---

## 🏷 Versioning

Current version: **1.0.0**. It follows [Semantic Versioning](https://semver.org): `MAJOR.MINOR.PATCH`.

| Bump | When |
|---|---|
| `PATCH` (1.0.1) | Bug fixes, wording and documentation fixes |
| `MINOR` (1.1.0) | New commands or features that keep existing behaviour |
| `MAJOR` (2.0.0) | Breaking changes, for example renamed commands or a changed `growth/` state format |

The version is kept in sync in `.claude-plugin/plugin.json` and the badge above, and every release is listed in [CHANGELOG.md](CHANGELOG.md).

---

## ⚠️ Limitations

- Competitor research quality depends on the tools in your session (web fetch/search, browser). Pages that block automated access are reported, not bypassed.
- No backlink, keyword-volume or ranking data unless you connect an external source.
- Subagent findings are checked by the main agent, but you should still review every report before approving.
- Pro code can only be verified if you provide it; otherwise Pro claims are marked `UNVERIFIED`.

---

<div align="center">

MIT licensed · Built for [Claude Code](https://code.claude.com)

</div>
