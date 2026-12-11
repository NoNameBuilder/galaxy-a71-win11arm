#!/usr/bin/env python3
"""GUIDE34 harness: canonical R08->R11->R09 token in each edited file (stdlib only).

Edited files: BISECT-PROTOCOL.md (D1), OUTCOME-AUDIT.md (D2/D3/D4).
Seed --seed: copies of edited texts in tmp/phase-guide34/ with sequence
token flipped R08->R11->R09 -> R08->R09->R11; seeded verify must FAIL rc1.
Production files untouched; seed scratch self-cleans.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANON = "R08\u2192R11\u2192R09"  # R08→R11→R09
FLIPPED = "R08\u2192R09\u2192R11"
fails = passes = 0


def check(name, ok, detail=""):
    global fails, passes
    if ok:
        passes += 1
        print(f"PASS {name} {detail}".rstrip())
    else:
        fails += 1
        print(f"FAIL {name} {detail}".rstrip())


def find(text, needle):
    for ln in text.splitlines():
        if needle in ln:
            return ln
    return ""


def verify(bisect, outcome, audit):
    global fails, passes
    fails = passes = 0
    # D1: BISECT 2-B1b line canonical, stale wording gone
    b24 = find(bisect, "2-B1b")
    check("bisect-d1-canonical", "sequence-gated after r08rev split, before R09 (sequence R08→R11→R09)" in b24)
    check("bisect-no-stale-d1", "after r08rev/V-R09only" not in bisect)
    check("bisect-sequence-token", CANON in bisect)
    b25 = find(bisect, "2-B1c")
    check("bisect-present-preserved", "R09FD4 PASS" in b25 and "present, 87 desc, Heap 2/1" in b25
          and "1564672 B" in b25 and "10cd638f" in b25 and "pending-build" not in b25)

    # D3: OUTCOME R25 labelled diagnostic order + canonical token
    r25 = find(outcome, "| R25 |")
    check("outcome-r25-diagnostic-label",
          "SPLITSPEC diagnostic order, distinct from flash sequence R08→R11→R09" in r25)
    check("outcome-r25-token-preserved", "moves to V-R09only, then V-R11only" in r25)

    # D2: OUTCOME R26 labelled diagnostic order, flash sequence first
    r26 = find(outcome, "| R26 |")
    check("outcome-r26-sequence", "sequence R08→R11→R09" in r26)
    check("outcome-r26-diagnostic-label",
          "quoted diagnostic order, distinct from flash sequence" in r26)
    check("outcome-r26-token-preserved", '"moves to V-R09only, then V-R11only"' in r26)
    check("outcome-r26-present-preserved",
          "present, 1564672 B" in r26 and "10cd638f\u202699dd0d" in r26 and "pending-build" not in r26)

    # D4: sequence notes swapped to canonical, stale order gone
    check("outcome-d4-canonical",
          "R11-only R25 sequence-gated after R08, then R11, then R09" in outcome)
    check("outcome-no-stale-d4", "then R09, then R11" not in outcome)
    check("outcome-sequence-token", CANON in outcome)
    check("outcome-no-flipped", FLIPPED not in outcome)

    # GUIDE34 audit tokens, incl. D5 correction note (SPECX2 not edited)
    for d in ["D1", "D2", "D3", "D4", "D5"]:
        check(f"audit-{d.lower()}-token", d in audit)
    check("audit-d5-current-line", "TEST-GUIDE.md:644" in audit)
    check("audit-d5-not-edited", "SPECX2-AUDIT.md" in audit and "NOT edited" in audit)
    print(f"RESULT passes={passes} fails={fails}")
    return fails


def main():
    bisect = (ROOT / "BISECT-PROTOCOL.md").read_text()
    outcome = (ROOT / "OUTCOME-AUDIT.md").read_text()
    audit_path = ROOT / "GUIDE34-AUDIT.md"
    audit = audit_path.read_text() if audit_path.exists() else ""
    check_audit_exists = audit_path.exists()
    if "--seed" in sys.argv:
        tmpdir = ROOT / "tmp" / "phase-guide34"
        tmpdir.mkdir(parents=True, exist_ok=True)
        sb = tmpdir / "seed-BISECT-PROTOCOL.md"
        so = tmpdir / "seed-OUTCOME-AUDIT.md"
        sb.write_text(bisect.replace(CANON, FLIPPED))
        so.write_text(outcome.replace(CANON, FLIPPED))
        print(f"SEED tmp={tmpdir} flipped {CANON} -> {FLIPPED} in tmp copies only")
        n = verify(sb.read_text(), so.read_text(), audit)
        for p in (sb, so):
            try:
                p.unlink()
            except FileNotFoundError:
                pass
        try:
            tmpdir.rmdir()
        except OSError:
            pass
        print(f"SEED-RESULT fails={n} scratch_absent={not tmpdir.exists()}")
        return 1 if n else 0
    if not check_audit_exists:
        print("FAIL audit-exists GUIDE34-AUDIT.md missing")
        return 1
    return 1 if verify(bisect, outcome, audit) else 0


if __name__ == "__main__":
    sys.exit(main())
