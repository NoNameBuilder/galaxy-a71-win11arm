#!/usr/bin/env python3
"""PHONEREADY2 harness (stdlib only, nice -n 10, <=60s).

Asserts PHONEREADY2-AUDIT.md tokens: RUNBOOK-STALE verdict,
67108864-or-BOOT forms (PHONE-READY has BOOT symbolic, 67108864
count 0; sources carry 67108864), 52-line-cap form as found
(lines <=52 (got 52)), parser sha, dump 389B rc2, supply-source
tokens present-in-PHONE post-GUIDE44 (live-guard updated; audit-verdict
tokens vs PHONEREADY2-AUDIT.md preserved), AP meta-present tokens,
STATUS37 ABSENT snapshot token. Plus live checks on PHONE-READY /
dump / parser sha / STOCK-READY L40 / TEST-GUIDE :522-530.

Usage: python3 scripts/test-phoneready2.py [--seed]
Env: PHONEREADY2_AUDIT=<path> overrides audit path.
--seed: copy audit to tmp/phase-phoneready2/, flip 67108864 ->
67108865 in copy, validate copy -> FAIL rc1 expected; production
untouched; scratch self-cleaned every exit.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-phoneready2"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
SUPPLY = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"

AUDIT_TOKENS = [
    "RUNBOOK-STALE",
    "67108864",
    "BOOT raw_token=",
    "Gate: img size must be ≤ BOOT size else STOP — do not flash.",
    "lines <=52 (got 52)",
    "52 lines",
    "BOOT-SIZE-NOT-FOUND",
    "exit 2",
    "parsed_int",
    "BOOT_bytes = parsed_int × F",
    "APPLICABLE-4096",
    "PIT-BOOT-OVERSIZE",
    "SPEC-CURRENT",
    PARSER_SHA,
    "size=389",
    "measured-dump-governs",
    "web PIT is not a device dump",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "1517568",
    BISECT_SHA,
    "Volume Down + Power",
    "VolDn+Power",
    "~10 s",
    "blue Download Mode screen showing model SM-A715F",
    "Fill PHOTO-INTAKE.md (one form per flash + boot)",
    "BOOT upload successful",
    "no reboot command",
    SUPPLY,
    "SUPPLY-SOURCE-FOUND",
    CP_TOK,
    CSC_TOK,
    HOME_TOK,
    "CP-PRESENT: NO",
    "slot readiness 2/4",
    AP_NONMETA,
    AP_META,
    "It is not present locally yet",
    "AP-PRESENT: YES",
    "5853721210",
    "STATUS37-AUDIT.md",
    "ABSENT",
    "PITGATE2-AUDIT.md",
    "DEVSESS2-AUDIT.md",
    "STOCKSESS3-AUDIT.md",
]

fails = []
passes = 0


def norm(text):
    return re.sub(r"\s+", " ", text)


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def read_rel(rel):
    p = ROOT / rel
    return p.read_text(errors="replace") if p.exists() else None


def verify_audit(text, prefix=""):
    n = norm(text)
    for tok in AUDIT_TOKENS:
        check(tok in n, f"{prefix}audit token: {tok[:70]}")


def verify_live():
    phone = read_rel("PHONE-READY.md")
    check(phone is not None, "live PHONE-READY.md present")
    if phone is None:
        return
    lines = phone.splitlines()
    check(len(lines) == 52, f"live PHONE lines ==52 (got {len(lines)})")
    check(len(lines) <= 52, f"live PHONE lines <=52 (got {len(lines)})")
    check(phone.count("67108864") == 0, "live PHONE 67108864 count 0 (BOOT form governs)")
    check(phone.count("SUPPLY-SOURCE-FOUND") >= 1, "live PHONE SUPPLY-SOURCE-FOUND count >=1 (GUIDE44 present)")
    check(phone.count("CP_A715F") >= 1, "live PHONE CP_A715F count >=1 (GUIDE44 present)")
    check(AP_NONMETA not in phone, "live PHONE stale AP_NONMETA absent (GUIDE44)")
    check("It is not present locally yet" not in phone, "live PHONE stale not-present wording absent (GUIDE44)")
    pn = norm(phone)
    for tok in [
        "Gate: img size must be ≤ BOOT size else STOP — do not flash.",
        "BOOT raw_token=... parsed_int=...",
        "heimdall print-pit > tmp/phase-flash-pit.txt",
        "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
        "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
        "blue Download Mode screen showing model SM-A715F",
        "Fill PHOTO-INTAKE.md (one form per flash + boot)",
        "VolDn+Power",
        "Volume Down + Power ~10 s",
        "BOOT upload successful",
        AP_META,
        "AP-PRESENT: YES",
        "It is present locally now (5853721210 B)",
        SUPPLY,
        CP_TOK,
        CSC_TOK,
        HOME_TOK,
        "CP-PRESENT: NO",
        "CSC-PRESENT: NO",
        "HOME_CSC-PRESENT: NO",
        "slot readiness 2/4",
    ]:
        check(tok in pn, f"live PHONE token: {tok[:60]}")
    # Dump + parser (existing file only, no device ops)
    dump = ROOT / "tmp" / "phase-flash-pit.txt"
    check(dump.exists() and dump.stat().st_size == 389,
          f"live dump size=389 (got {dump.stat().st_size if dump.exists() else 'absent'})")
    if dump.exists():
        check(dump.read_text(errors="replace").count("--- Entry #") == 0,
              "live dump 0 Entry blocks")
        r = subprocess.run(
            ["python3", "scripts/pit-parse.py", "tmp/phase-flash-pit.txt"],
            cwd=ROOT, capture_output=True, text=True, timeout=30)
        check(r.returncode == 2, f"live parser rc2 (got {r.returncode})")
        check(r.stdout == "BOOT-SIZE-NOT-FOUND\n" and r.stderr == "BOOT-SIZE-NOT-FOUND\n",
              "live parser stdout/stderr BOOT-SIZE-NOT-FOUND verbatim")
    parser = ROOT / "scripts" / "pit-parse.py"
    check(parser.exists() and hashlib.sha256(parser.read_bytes()).hexdigest() == PARSER_SHA,
          "live parser sha256 match PITGATE2")
    # STOCK-READY L40 supply-source present
    stock = read_rel("STOCK-READY.md")
    check(stock is not None, "live STOCK-READY.md present")
    if stock is not None:
        sl = stock.splitlines()
        check(len(sl) == 42, f"live STOCK-READY 42 lines (got {len(sl)})")
        l40 = sl[39] if len(sl) >= 40 else ""
        for tok in [SUPPLY, "SUPPLY-SOURCE-FOUND", CP_TOK, "CP-PRESENT: NO", "slot readiness 2/4"]:
            check(tok in l40, f"live STOCK-READY L40 token: {tok[:60]}")
    # TEST-GUIDE gate lines 522-530
    tg = read_rel("TEST-GUIDE.md")
    check(tg is not None, "live TEST-GUIDE.md present")
    if tg is not None:
        tl = norm("\n".join(tg.splitlines()[521:530]))
        for tok in ["BOOT_bytes = parsed_int × F", "67108864", "APPLICABLE-4096",
                    "PIT-BOOT-OVERSIZE", "web PIT is not a device dump"]:
            check(tok in tl, f"live TEST-GUIDE :522-530 token: {tok[:60]}")
    # Source audit tokens live
    for rel, tok in [("PITGATE2-AUDIT.md", PARSER_SHA), ("PITGATE2-AUDIT.md", "size=389"),
                    ("DEVSESS2-AUDIT.md", "SPEC-CURRENT"), ("STOCKSESS3-AUDIT.md", "SPEC-CURRENT"),
                    ("STOCKSESS3-AUDIT.md", "SUPPLY-SOURCE-FOUND")]:
        src = read_rel(rel)
        check(src is not None and tok in norm(src), f"live source {rel}: {tok[:50]}")
    # STATUS37 snapshot-or-absent: report only, no live assertion
    s37 = ROOT / "STATUS37-AUDIT.md"
    print(f"INFO STATUS37-AUDIT.md {'PRESENT' if s37.exists() else 'ABSENT'} at harness run (snapshot-or-absent, not asserted)")
    # Downloads AP meta stat (names only)
    dl = pathlib.Path.home() / "Downloads"
    check((dl / AP_META).exists(), "live Downloads meta AP present")
    check(not (dl / AP_NONMETA).exists(), "live Downloads non-meta AP name absent")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    audit_env = os.environ.get("PHONEREADY2_AUDIT")
    audit_path = pathlib.Path(audit_env) if audit_env else ROOT / "PHONEREADY2-AUDIT.md"
    if not audit_path.is_absolute():
        audit_path = (ROOT / audit_path).resolve()
    if not audit_path.exists():
        print(f"BLOCKED audit absent: {audit_path}")
        return 2
    try:
        text = audit_path.read_text(errors="replace")
        if seed:
            if "67108864" not in norm(text):
                print("FAIL seed token 67108864 not in audit")
                return 1
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "PHONEREADY2-AUDIT.md"
            flipped = text.replace("67108864", "67108865")
            copy_path.write_text(flipped)
            print(f"seed: flipped 67108864 -> 67108865 in {copy_path.relative_to(ROOT)}")
            verify_audit(flipped, prefix="seed ")
            verify_live()
        else:
            verify_audit(text)
            verify_live()
    finally:
        cleanup()
    print(f"RESULT passes={passes} fails={len(fails)} scratch_absent={not SCRATCH.exists()}")
    if fails:
        print("OVERALL FAIL")
        return 1
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
