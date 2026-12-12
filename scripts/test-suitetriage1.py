#!/usr/bin/env python3
"""SUITETRIAGE1 harness: validate SUITETRIAGE1-AUDIT.md against the retained
RUNNER1 report (tmp/phase-runner1/full-report.json, read-only).
Stdlib only. Default: live asserts -> PASS rc0 / FAIL rc1.
--seed: flip the 1713 count token in a scratch copy of the audit under
tmp/phase-suitetriage1/ and validate the copy -> must FAIL rc1 (expected).
Exit: 0=PASS 1=FAIL.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "SUITETRIAGE1-AUDIT.md"
REPORT = ROOT / "tmp" / "phase-runner1" / "full-report.json"
RUNNER = ROOT / "scripts" / "run-host-tests.py"
SCRATCH = ROOT / "tmp" / "phase-suitetriage1"

SUM_TOK = "1713+1063+17=2793"
BUG_TOK = "NO-DISCOVERY-BUG"
TAX_TOK = "973+31+5+6+9+4+35=1063"


def validate(audit_path):
    fails = []
    try:
        text = audit_path.read_text(encoding="utf-8")
    except OSError as e:
        return [f"audit unreadable: {e}"]
    for tok in (SUM_TOK, BUG_TOK, TAX_TOK):
        if tok not in text:
            fails.append(f"token missing: {tok}")
    try:
        rep = json.loads(REPORT.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return fails + [f"report unparseable: {e}"]
    s = rep.get("summary", {})
    exp = {"PASS": 1713, "FAIL": 1063, "TIMEOUT": 17,
           "SKIP-EXCLUDED": 4, "RUN": 2793, "DISCOVERED": 2797}
    if s != exp:
        fails.append(f"summary {s} != {exp}")
    if s.get("PASS", 0) + s.get("FAIL", 0) + s.get("TIMEOUT", 0) != 2793:
        fails.append("counts do not sum to 2793")
    names = [r.get("name") for r in rep.get("results", [])]
    if len(names) != 2793 or len(set(names)) != 2793:
        fails.append(f"results len/unique {len(names)}/{len(set(names))} != 2793")
    excl = set(rep.get("excluded_hardcoded", []))
    if excl & set(names):
        fails.append(f"excluded in run set: {sorted(excl & set(names))}")
    if set(rep.get("skip_excluded", [])) != excl:
        fails.append("skip_excluded != excluded_hardcoded")
    # discovery mechanism: non-recursive SCRIPTS.glob, verdict token matches
    try:
        runner = RUNNER.read_text(encoding="utf-8")
    except OSError as e:
        fails.append(f"runner unreadable: {e}")
    else:
        if 'SCRIPTS.glob("test-*.py")' not in runner:
            fails.append("runner glob line changed (re-audit discovery)")
        if ".rglob(" in runner:
            fails.append("runner now recursive (re-audit discovery)")
        if BUG_TOK in text and 'SCRIPTS.glob("test-*.py")' in runner \
                and ".rglob(" not in runner:
            pass  # audit NO-DISCOVERY-BUG verdict matches live mechanism
        elif BUG_TOK in text:
            fails.append("audit NO-DISCOVERY-BUG but runner mechanism differs")
    return fails


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "SUITETRIAGE1-AUDIT.seed.md"
        flipped.write_text(
            text.replace(SUM_TOK, "1712+1063+17=2793"), encoding="utf-8")
        fails = validate(flipped)
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("FAIL seed: flipped count token accepted")
        return 1
    fails = validate(AUDIT)
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("RESULT FAIL")
        return 1
    print(f"PASS {SUM_TOK} token present")
    print(f"PASS {BUG_TOK} verdict matches live non-recursive glob")
    print(f"PASS report parses summary=1713/1063/17 RUN=2793 DISCOVERED=2797")
    print("PASS excluded 4 absent from run set")
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
