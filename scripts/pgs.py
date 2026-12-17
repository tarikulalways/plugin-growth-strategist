#!/usr/bin/env python3
"""Project state and approval-gate manager for plugin-growth-strategist.

Stdlib only. State lives in the user's project at ./growth (override: PGS_DIR).
It never stores secrets. Every approval decision is appended to approvals.jsonl.
"""
import argparse, json, os, shutil, sys, datetime as dt
from pathlib import Path

PHASES = ["init", "market-research", "product-audit", "website-audit",
          "content-strategy", "conversion-strategy", "seo-audit"]
DEPS = {
    "init": [],
    "market-research": ["init"],
    "product-audit": ["market-research"],
    "website-audit": ["product-audit"],
    "content-strategy": ["website-audit"],
    "conversion-strategy": ["content-strategy"],
    "seo-audit": ["website-audit"],
}
REPORTS = {
    "init": "initial-project-report.md",
    "market-research": "market-research-report.md",
    "product-audit": "product-audit-report.md",
    "website-audit": "website-audit-report.md",
    "content-strategy": "content-strategy-report.md",
    "conversion-strategy": "conversion-strategy-report.md",
    "seo-audit": "seo-audit-report.md",
}
APPROVED = {"approved", "partially_approved"}
SCOPES = {"commit", "merge", "deploy", "wporg-publish"}
PRIORITIES = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
ROOT = Path(os.environ.get("PGS_DIR", "growth"))
STATE = ROOT / "state" / "state.json"
LOG = ROOT / "state" / "approvals.jsonl"
PLUGIN = Path(__file__).resolve().parent.parent


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def die(msg, code=2):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(code)


def load():
    if not STATE.exists():
        die(f"No project state at {STATE}. Run the init command first (python3 pgs.py setup).")
    return json.loads(STATE.read_text())


def save(s):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(s, indent=2, sort_keys=True) + "\n")
    tmp.replace(STATE)


def log(event, **kw):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"at": now(), "event": event, **kw}, sort_keys=True) + "\n")


def new_state():
    return {
        "version": 1, "created": now(),
        "phases": {p: {"status": "not_started", "report": None, "updated": None} for p in PHASES},
        "recommendations": {}, "paused": None,
        "authorizations": [], "implementations": [], "verifications": [],
    }


def current_pending(s):
    pend = [(v["updated"] or "", k) for k, v in s["phases"].items() if v["status"] == "pending_approval"]
    return max(pend)[1] if pend else None


def cmd_setup(a):
    for d in ("config", "state", "reports", "evidence"):
        (ROOT / d).mkdir(parents=True, exist_ok=True)
    cfg = ROOT / "config" / "project.yaml"
    if not cfg.exists():
        shutil.copy(PLUGIN / "config" / "project.example.yaml", cfg)
    if not STATE.exists():
        save(new_state())
        log("workspace_created")
    gi = ROOT / ".gitignore"
    if not gi.exists():
        gi.write_text("# never commit credentials\n*.key\n*.token\n.env\n")
    print(f"Workspace ready at {ROOT.resolve()}")


def cmd_status(a):
    s = load()
    if a.json:
        print(json.dumps(s, indent=2, sort_keys=True)); return
    print(f"Workspace: {ROOT.resolve()}")
    if s["paused"]:
        print(f"PAUSED at: {s['paused']['phase']} since {s['paused']['at']}")
    print("\nPhases:")
    for p in PHASES:
        v = s["phases"][p]
        print(f"  {p:<20} {v['status']:<18} {v['report'] or '-'}")
    recs = s["recommendations"]
    print(f"\nRecommendations: {len(recs)}")
    for st in ("proposed", "approved", "rejected", "implemented", "verified"):
        ids = [k for k, v in recs.items() if v["status"] == st]
        if ids:
            print(f"  {st:<12} {', '.join(sorted(ids, key=lambda x: int(x[1:])))}")
    print(f"\nPending approval: {current_pending(s) or 'none'}")
    print(f"Implementations: {len(s['implementations'])}   Verifications: {len(s['verifications'])}")
    open_auth = [x['scope'] for x in s['authorizations'] if not x['used']]
    print(f"Unused authorizations: {', '.join(open_auth) or 'none'}")
    print(f"Next: {next_step(s)}")


def next_step(s):
    if s["paused"]:
        return "/resume"
    pend = current_pending(s)
    if pend:
        return f"review {REPORTS[pend]} then /approve, /approve R1,R2, /revise or /reject"
    for p in PHASES:
        st = s["phases"][p]["status"]
        if st in ("revision_requested", "rejected", "in_progress"):
            return f"/{p} (re-run)"
        if st == "not_started":
            return f"/{p}"
    appr = [k for k, v in s["recommendations"].items() if v["status"] == "approved"]
    if appr:
        return f"/implement ({', '.join(appr)})"
    impl = [k for k, v in s["recommendations"].items() if v["status"] == "implemented"]
    if impl:
        return "/verify"
    return "all phases done; nothing pending"


def cmd_start(a):
    s = load()
    if a.phase not in PHASES:
        die(f"unknown phase {a.phase}")
    if s["paused"]:
        die(f"workflow is paused at {s['paused']['phase']}. Use /resume first.")
    pend = current_pending(s)
    if pend and pend != a.phase:
        die(f"{pend} report is waiting for approval. Approve, revise or reject it first.")
    missing = [d for d in DEPS[a.phase] if s["phases"][d]["status"] not in APPROVED]
    if missing:
        die(f"gate closed: {', '.join(missing)} must be approved before {a.phase}. "
            f"Current: " + ", ".join(f"{d}={s['phases'][d]['status']}" for d in missing))
    s["phases"][a.phase].update(status="in_progress", updated=now())
    save(s); log("phase_started", phase=a.phase)
    print(f"OK: {a.phase} started")


def cmd_report(a):
    s = load()
    p = Path(a.path)
    if not p.exists():
        die(f"report file {p} does not exist")
    s["phases"][a.phase].update(status="pending_approval", report=str(p), updated=now())
    save(s); log("report_ready", phase=a.phase, report=str(p))
    print(f"OK: {a.phase} report registered, waiting for user approval")


def cmd_rec_add(a):
    s = load()
    if a.priority not in PRIORITIES:
        die("priority must be one of " + "/".join(PRIORITIES))
    n = max([int(k[1:]) for k in s["recommendations"]] + [0]) + 1
    rid = f"R{n}"
    s["recommendations"][rid] = {"title": " ".join(a.title), "priority": a.priority,
                                 "complexity": a.complexity, "phase": a.phase,
                                 "status": "proposed", "created": now()}
    save(s); log("rec_added", id=rid, phase=a.phase)
    print(rid)


def cmd_rec_list(a):
    s = load()
    for k in sorted(s["recommendations"], key=lambda x: int(x[1:])):
        v = s["recommendations"][k]
        print(f"{k}\t{v['status']}\t{v['priority']}\t{v['phase']}\t{v['title']}")


def cmd_decide(a):
    s = load()
    phase = a.phase or current_pending(s)
    if not phase or s["phases"][phase]["status"] != "pending_approval":
        die("no report is waiting for approval. Silence is never approval; nothing changed.")
    ids = [x.strip().upper() for x in a.recs.split(",") if x.strip()] if a.recs else []
    mine = {k for k, v in s["recommendations"].items() if v["phase"] == phase}
    bad = [i for i in ids if i not in mine]
    if bad:
        die(f"{', '.join(bad)} do not belong to the {phase} report")
    ph = s["phases"][phase]
    if a.verdict == "approve":
        if ids:
            for i in ids:
                s["recommendations"][i]["status"] = "approved"
            ph["status"] = "partially_approved"
        else:
            for i in mine:
                if s["recommendations"][i]["status"] == "proposed":
                    s["recommendations"][i]["status"] = "approved"
            ph["status"] = "approved"
    elif a.verdict == "reject":
        targets = ids or sorted(mine)
        for i in targets:
            s["recommendations"][i]["status"] = "rejected"
        ph["status"] = "partially_approved" if ids and any(
            s["recommendations"][i]["status"] == "approved" for i in mine) else (
            "rejected" if not ids else "pending_approval")
    elif a.verdict == "revise":
        ph["status"] = "revision_requested"
    ph["updated"] = now()
    save(s)
    log("decision", verdict=a.verdict, phase=phase, report=ph["report"], recs=ids or "all", note=a.note or "")
    print(f"OK: {a.verdict} recorded for {phase} ({', '.join(ids) if ids else 'whole report'}); phase status = {ph['status']}")


def cmd_pause(a):
    s = load()
    cur = current_pending(s) or next((p for p in PHASES if s["phases"][p]["status"] == "in_progress"), "none")
    s["paused"] = {"phase": cur, "at": now()}
    save(s); log("paused", phase=cur); print(f"OK: paused at {cur}")


def cmd_resume(a):
    s = load()
    if not s["paused"]:
        die("not paused")
    ph = s["paused"]["phase"]; s["paused"] = None
    save(s); log("resumed", phase=ph)
    print(f"OK: resumed. Approval gates still apply. Next: {next_step(s)}")


def cmd_gate_implement(a):
    s = load()
    if s["paused"]:
        die("workflow is paused")
    ids = [x.strip().upper() for x in a.recs.split(",") if x.strip()]
    if not ids:
        die("name the recommendation IDs to implement")
    for i in ids:
        r = s["recommendations"].get(i)
        if not r:
            die(f"{i} does not exist")
        if r["status"] != "approved":
            die(f"{i} is '{r['status']}', not approved. Not implementing.")
    print("OK: all approved: " + ", ".join(ids))


def cmd_authorize(a):
    s = load()
    if a.scope not in SCOPES:
        die("scope must be one of " + ", ".join(sorted(SCOPES)))
    s["authorizations"].append({"scope": a.scope, "at": now(), "note": a.note or "", "used": False})
    save(s); log("authorized", scope=a.scope, note=a.note or "")
    print(f"OK: one-time authorization recorded for {a.scope}")


def cmd_check_auth(a):
    s = load()
    for x in s["authorizations"]:
        if x["scope"] == a.scope and not x["used"]:
            x["used"] = True; save(s); log("authorization_used", scope=a.scope)
            print(f"OK: {a.scope} authorized (consumed)"); return
    die(f"no unused user authorization for {a.scope}. Ask the user, then record it.", 3)


def cmd_impl_log(a):
    s = load()
    ids = [x.strip().upper() for x in a.recs.split(",")]
    for i in ids:
        if s["recommendations"].get(i, {}).get("status") != "approved":
            die(f"{i} is not approved")
        s["recommendations"][i]["status"] = "implemented"
    s["implementations"].append({"at": now(), "recs": ids, "branch": a.branch, "summary": a.summary})
    save(s); log("implemented", recs=ids, branch=a.branch); print("OK: implementation logged")


def cmd_verify_log(a):
    s = load()
    ids = [x.strip().upper() for x in a.recs.split(",")] if a.recs else []
    if a.result == "pass":
        for i in ids:
            if i in s["recommendations"]:
                s["recommendations"][i]["status"] = "verified"
    s["verifications"].append({"at": now(), "result": a.result, "recs": ids, "report": a.report})
    save(s); log("verified", result=a.result, recs=ids); print("OK: verification logged")


def cmd_stale(a):
    s = load(); cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days)
    out = []
    for p in PHASES:
        u = s["phases"][p]["updated"]
        if u and dt.datetime.strptime(u, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc) < cutoff:
            out.append(p)
    print("stale (>%dd): %s" % (a.days, ", ".join(out) or "none"))


def main():
    ap = argparse.ArgumentParser(prog="pgs.py")
    sp = ap.add_subparsers(dest="c", required=True)
    sp.add_parser("setup").set_defaults(f=cmd_setup)
    x = sp.add_parser("status"); x.add_argument("--json", action="store_true"); x.set_defaults(f=cmd_status)
    x = sp.add_parser("start"); x.add_argument("phase"); x.set_defaults(f=cmd_start)
    x = sp.add_parser("report"); x.add_argument("phase"); x.add_argument("path"); x.set_defaults(f=cmd_report)
    x = sp.add_parser("rec-add"); x.add_argument("phase"); x.add_argument("priority"); x.add_argument("complexity")
    x.add_argument("title", nargs="+"); x.set_defaults(f=cmd_rec_add)
    sp.add_parser("rec-list").set_defaults(f=cmd_rec_list)
    for v in ("approve", "reject", "revise"):
        x = sp.add_parser(v); x.add_argument("--recs"); x.add_argument("--phase"); x.add_argument("--note")
        x.set_defaults(f=cmd_decide, verdict=v)
    sp.add_parser("pause").set_defaults(f=cmd_pause)
    sp.add_parser("resume").set_defaults(f=cmd_resume)
    x = sp.add_parser("gate-implement"); x.add_argument("recs"); x.set_defaults(f=cmd_gate_implement)
    x = sp.add_parser("authorize"); x.add_argument("scope"); x.add_argument("--note"); x.set_defaults(f=cmd_authorize)
    x = sp.add_parser("check-auth"); x.add_argument("scope"); x.set_defaults(f=cmd_check_auth)
    x = sp.add_parser("impl-log"); x.add_argument("recs"); x.add_argument("branch"); x.add_argument("summary")
    x.set_defaults(f=cmd_impl_log)
    x = sp.add_parser("verify-log"); x.add_argument("result", choices=["pass", "fail", "partial"])
    x.add_argument("report"); x.add_argument("--recs"); x.set_defaults(f=cmd_verify_log)
    x = sp.add_parser("stale"); x.add_argument("--days", type=int, default=30); x.set_defaults(f=cmd_stale)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
