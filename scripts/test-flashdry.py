#!/usr/bin/env python3
"""Harness for FLASHDRY-AUDIT.md (host-only, stdlib, text reads only).

Default: recomputes step rows in the audit table, asserts the step-count
token (Steps found: N) matches, the rc2 token contract
(BOOT-SIZE-NOT-FOUND / exit 2), sha-verify + flash + gate + intake verbatim
tokens in audit and sources. Executes no device commands.

--seed: copies the audit into tmp/phase-flashdry/, flips the step-count
token (11 -> 999) in the copy; asserts on the copy FAIL -> exit 1
(expected); production audit untouched. Scratch self-cleans every exit.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit/source missing).
"""
import argparse
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FLASHDRY-AUDIT.md"
SOURCES = ["TEST-GUIDE.md", "PHONE-READY.md", "BISECT-PROTOCOL.md", "PITPARSE5-AUDIT.md"]
SCRATCH = ROOT / "tmp" / "phase-flashdry"
STEP_ROW = re.compile(r"^\| (\d+)\. ", re.M)

AUDIT_TOKENS = [
    "heimdall detect",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "BOOT-SIZE-NOT-FOUND",
    "exit 2",
    "sha256sum out/Mu-a71-boot-bisect.img",
    "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "1517568",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "BOOT upload successful",
    "img size must be ≤ BOOT size else STOP — do not flash",
    "Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.",
    "Same session, before the flash",
    "Stage 0 skipped — phone already off",
    "GAP rows: 3",
    "USER-GAP rows: 8",
]

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def step_count(text):
    return len(STEP_ROW.findall(text))


def audit_fails(text, n):
    toks = AUDIT_TOKENS + [f"Steps found: {n}"]
    return [t for t in toks if t not in text]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip step-count token in tmp audit copy; must FAIL rc1")
    args = ap.parse_args()
    if not AUDIT.is_file() or any(not (ROOT / f).is_file() for f in SOURCES):
        missing = [f for f in SOURCES if not (ROOT / f).is_file()]
        print(f"BLOCKED: audit={AUDIT.is_file()} missing={missing}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    audit_before = sha(AUDIT)
    sources_before = {f: sha(ROOT / f) for f in SOURCES}
    a = AUDIT.read_text(errors="replace")
    n = step_count(a)

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        try:
            needle = f"Steps found: {n}"
            flipped = a.replace(needle, "Steps found: 999")
            copy = SCRATCH / "FLASHDRY-AUDIT-seed.md"
            copy.write_text(flipped)
            print(f"seed copy: {copy} ({needle} -> Steps found: 999)")
            check("seed: step-count token flipped in tmp copy",
                  flipped != a and "Steps found: 999" in flipped and needle not in flipped)
            fails = audit_fails(flipped, n)
            check("seed: audit token asserts FAIL on flipped copy (expected)",
                  len(fails) > 0, f"missing={fails}")
            print(f"seed missing tokens (expected): {fails}")
            check("seed: production audit untouched", sha(AUDIT) == audit_before)
            check("seed: sources untouched",
                  all(sha(ROOT / f) == sources_before[f] for f in SOURCES))
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): "
                  f"{len(fails)} token failure(s), {CHECKS} checks"
                  + (" - expected" if fails else " - UNEXPECTED"))
            return 1 if fails else 0
        finally:
            if SCRATCH.is_dir():
                shutil.rmtree(SCRATCH, ignore_errors=True)
            print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")

    check("FLASHDRY-AUDIT.md present", AUDIT.is_file())
    check("step rows found == 11", n == 11, f"n={n}")
    check("step-count token matches found rows", f"Steps found: {n}" in a)
    for t in AUDIT_TOKENS:
        check(f"audit token {t!r}", t in a)
    check("GAP rows G1-G3 present", all(f"| G{i} |" in a for i in (1, 2, 3)))
    check("USER-GAP rows U1-U8 present", all(f"| U{i} |" in a for i in range(1, 9)))

    tg = (ROOT / "TEST-GUIDE.md").read_text(errors="replace")
    pr = (ROOT / "PHONE-READY.md").read_text(errors="replace")
    bi = (ROOT / "BISECT-PROTOCOL.md").read_text(errors="replace")
    pp = (ROOT / "PITPARSE5-AUDIT.md").read_text(errors="replace")
    check("PHONE-READY 49 lines",
          len(pr.splitlines()) == 49, f"lines={len(pr.splitlines())}")
    check("source: flash cmd in all 3 flow docs",
          all("heimdall flash --BOOT out/Mu-a71-boot-bisect.img" in t for t in (tg, pr, bi)))
    check("source: print-pit cmd in all 3 flow docs",
          all("heimdall print-pit > tmp/phase-flash-pit.txt" in t for t in (tg, pr, bi)))
    check("source: pit-parse cmd in all 3 flow docs",
          all("python3 scripts/pit-parse.py tmp/phase-flash-pit.txt" in t for t in (tg, pr, bi)))
    check("source: gate token in all 3 flow docs",
          all("must be ≤ BOOT size else STOP" in t for t in (tg, pr, bi)))
    check("source: sha verify in BISECT+TEST, absent PHONE (U1)",
          "sha256sum out/Mu-a71-boot-bisect.img" in bi
          and "sha256sum out/Mu-a71-boot-bisect.img" in tg
          and "sha256sum" not in pr)
    check("source: rc2 token in BISECT+PITPARSE5, absent PHONE (U2)",
          "BOOT-SIZE-NOT-FOUND" in bi and "BOOT-SIZE-NOT-FOUND" in pp
          and "BOOT-SIZE-NOT-FOUND" not in pr)
    check("source: no heimdall reboot token in flow docs (G1)",
          all("heimdall reboot" not in t for t in (tg, pr, bi)))
    check("source: Fill PHOTO-INTAKE in TEST+PHONE",
          "Fill PHOTO-INTAKE.md (one form per flash + boot)" in tg
          and "Fill PHOTO-INTAKE.md (one form per flash + boot)" in pr)
    check("sources untouched during harness",
          all(sha(ROOT / f) == sources_before[f] for f in SOURCES))
    check("audit untouched during harness", sha(AUDIT) == audit_before)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
          f"{len(FAILS)} failure(s), {CHECKS} checks, steps={n}")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
