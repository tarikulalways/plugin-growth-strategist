# Product validation

Goal: decide what our plugin really does, independent of any marketing.

## Method
1. Map the code: entry points, hooks, settings registration, REST/AJAX routes, database tables, cron jobs, emails, admin screens, and Free/Pro boundaries (licence checks).
2. For each customer pain point, **trace** the implementation from the trigger to the result. Read the code that executes, not just the feature name.
3. Test edge behaviour in code: error handling, empty states, large stores, permissions, escaping/nonces, uninstall cleanup.
4. Compare README, readme.txt, and website claims with what the code does.

## Verdicts
- **SOLVED** – verified implementation fully addresses the problem.
- **PARTIALLY SOLVED** – part works; state exactly what is missing.
- **NOT SOLVED** – no verified implementation.
- **UNVERIFIED** – not enough evidence (say what would verify it, e.g. a runtime test).
Every verdict cites file:line references and a one-paragraph trace, plus limitations and Free/Pro placement.

## Also report
Strengths, weaknesses, missing features, improvement ideas (as recommendations), and every **unsupported marketing claim** (claim, where it appears, why unsupported).

## Safety
Read-only. Do not run the plugin against real data or change source files in this phase.
