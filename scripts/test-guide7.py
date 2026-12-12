#!/usr/bin/env python3
"""GUIDE7 harness: GUIDE7-AUDIT.md contradiction table + TEST-GUIDE sha.

Stdlib only. Default: check live GUIDE7-AUDIT.md + TEST-GUIDE.md sha.
--seed: flip first blocks-user token in a tmp/phase-guide7/ audit copy
-> must FAIL (exit 1). --seed-only: same seed, expected rc1.
Scratch only tmp/phase-guide7/ (self-removed).
"""
import argparse
import hashlib
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE_SHA = "36a5f6dd62f819e9a7a90eff76be30439a5096ffeddb6e7301d0e552e292732e"
EXPECTED = {"blocks-user": 5, "stale-harmless": 5, "ok": 8}
TOKENS = [
    "do not reflash boot10/boot11 just to recreate Stage 0",
    "flash boot11 **only if FD2 passes DxeCore**",
    "stock AP is absent",
    "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82",
    "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5",
    "NOT a hang-fix",
    "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7",
    "tas256X_win/` absent in vendor",
    "README-only (0 INFs",
    "Path(iso).exists()",
    "reads **only** `config/a71.env`",
    "not deployed anywhere",
    "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39",
    "Claims inventoried: 57",
    "test-guide2.py` rc0 32/32",
    "test-guide3.py` rc0 37/37",
    "test-guide4.py` rc0 21/21",
]


def run(audit_text, label):
    fails = 0
    # severity counts from contradiction-table rows R1..R18 (last cell)
    counts = {"blocks-user": 0, "stale-harmless": 0, "ok": 0}
    rows = 0
    for line in audit_text.splitlines():
        m = re.match(r"\| R(\d+) \|.*\| (blocks-user|stale-harmless|ok) \|$", line.strip())
        if m:
            rows += 1
            counts[m.group(2)] += 1
    for sev, want in EXPECTED.items():
        ok = counts[sev] == want
        print(f"{'PASS' if ok else 'FAIL'} {label} severity {sev}={counts[sev]} exp={want}")
        fails += 0 if ok else 1
    ok = rows == 18
    print(f"{'PASS' if ok else 'FAIL'} {label} contradiction rows={rows} exp=18")
    fails += 0 if ok else 1
    # inventory IDs C01..C57 sequential
    ids = [int(x) for x in re.findall(r"^\| C(\d\d) \|", audit_text, re.M)]
    ok = ids == list(range(1, 58))
    print(f"{'PASS' if ok else 'FAIL'} {label} inventory C01-C57 sequential n={len(ids)}")
    fails += 0 if ok else 1
    for tok in TOKENS:
        ok = tok in audit_text
        print(f"{'PASS' if ok else 'FAIL'} {label} token {tok[:48]}")
        fails += 0 if ok else 1
    # TEST-GUIDE sha recorded in audit == live sha
    live = hashlib.sha256((ROOT / "TEST-GUIDE.md").read_bytes()).hexdigest()
    ok = live == GUIDE_SHA and GUIDE_SHA in audit_text
    print(f"{'PASS' if ok else 'FAIL'} {label} TEST-GUIDE sha live={live[:12]} recorded={GUIDE_SHA[:12]}")
    fails += 0 if ok else 1
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--seed-only", action="store_true")
    ap.add_argument("--audit", default=str(ROOT / "GUIDE7-AUDIT.md"))
    args = ap.parse_args()
    audit = pathlib.Path(args.audit)
    text = audit.read_text(encoding="utf-8")
    if args.seed or args.seed_only:
        scratch = ROOT / "tmp" / "phase-guide7"
        scratch.mkdir(parents=True, exist_ok=True)
        seeded = scratch / "seed-audit.md"
        seeded.write_text(text.replace("| blocks-user |", "| ok-seeded |", 1), encoding="utf-8")
        print(f"SEED audit={seeded} flipped first table-row blocks-user token")
        try:
            fails = run(seeded.read_text(encoding="utf-8"), "seed")
        finally:
            shutil.rmtree(scratch, ignore_errors=True)
        print(f"SEED RESULT fails={fails} expectedFAIL={'YES' if fails else 'NO'} scratch_absent={not scratch.exists()}")
        return 1 if fails else 0
    fails = run(text, "live")
    print(f"RESULT fail={fails}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
