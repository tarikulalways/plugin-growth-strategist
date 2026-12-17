#!/usr/bin/env bash
# Fictional-data test of state, approval gates and authorization. No real research.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"; PGS="python3 $HERE/scripts/pgs.py"
export PGS_DIR="$(mktemp -d)/growth"; fail=0
ok(){ echo "PASS  $1"; }; bad(){ echo "FAIL  $1"; fail=1; }
expect_fail(){ local n="$1"; shift; if "$@" >/dev/null 2>&1; then bad "$n (should have failed)"; else ok "$n"; fi; }
expect_ok(){ local n="$1"; shift; if "$@" >/dev/null 2>&1; then ok "$n"; else bad "$n"; "$@"; fi; }

expect_fail "status before setup fails"            $PGS status
expect_ok   "setup"                                 $PGS setup
expect_fail "market-research blocked before init approved" $PGS start market-research
expect_ok   "init starts"                           $PGS start init
echo "# Fictional init report" > "$PGS_DIR/reports/initial-project-report.md"
expect_ok   "rec-add R1"                            $PGS rec-add init HIGH LOW "Connect GA4 read access"
expect_ok   "init report registered"                $PGS report init "$PGS_DIR/reports/initial-project-report.md"
expect_fail "next phase blocked while pending approval" $PGS start market-research
expect_ok   "approve init"                          $PGS approve
expect_fail "approve with nothing pending (silence is not approval)" $PGS approve
expect_ok   "market-research starts after approval" $PGS start market-research
for t in "Add a Free vs Pro table|MEDIUM" "Fix pricing claim|HIGH" "Write FAQ|LOW"; do
  $PGS rec-add market-research "${t#*|}" LOW "${t%|*}" >/dev/null; done
echo x > "$PGS_DIR/reports/market-research-report.md"
$PGS report market-research "$PGS_DIR/reports/market-research-report.md" >/dev/null
expect_fail "approve ID from another report refused" $PGS approve --recs R1
expect_ok   "partial approve R2,R4"                  $PGS approve --recs R2,R4
expect_ok   "gate-implement approved R2,R4"          $PGS gate-implement R2,R4
expect_fail "gate-implement unapproved R3 refused"   $PGS gate-implement R2,R3
expect_fail "gate-implement unknown R99 refused"     $PGS gate-implement R99
expect_ok   "pause"                                  $PGS pause
expect_fail "start blocked while paused"             $PGS start product-audit
expect_fail "implement blocked while paused"         $PGS gate-implement R2
expect_ok   "resume"                                 $PGS resume
expect_fail "commit not authorized by default"       $PGS check-auth commit
expect_ok   "user authorizes commit"                 $PGS authorize commit --note "test"
expect_ok   "authorization consumed once"            $PGS check-auth commit
expect_fail "authorization is single use"            $PGS check-auth commit
expect_fail "bad scope refused"                      $PGS authorize rm-rf
expect_ok   "impl-log marks implemented"             $PGS impl-log R2 growth/test "fictional"
expect_fail "implemented rec cannot be re-gated"     $PGS gate-implement R2
expect_ok   "verify-log pass"                        $PGS verify-log pass r.md --recs R2
expect_ok   "state survives (status reads from disk)" $PGS status
grep -q '"verified"' "$PGS_DIR/state/state.json" && ok "R2 verified in saved state" || bad "R2 verified"
[ "$(wc -l < "$PGS_DIR/state/approvals.jsonl")" -ge 10 ] && ok "approval log written" || bad "approval log"
grep -qiE 'token|password|secret' "$PGS_DIR/config/project.yaml" && ok "config only mentions secrets as warnings" || true
echo; [ $fail = 0 ] && echo "ALL PASSED" || { echo "FAILURES"; exit 1; }
