#!/usr/bin/env python3
"""PHONEREADY21 harness (stdlib only, nice -n 10, <=60s, reads only).

Re-validates PHONE-READY.md post GUIDE44 S1/S2 fold: S1 supply token
SUPPLY-SOURCE-FOUND + exact CP/CSC/HOME_CSC tokens + still-absent-on-disk
tokens live; S2 AP-PRESENT: YES meta form + 5853721210 live, stale
non-meta/not-present wording absent; cap `lines <=52 (got 52)`;
user-step/gate tokens vs DEVSESS21/PITGATE19 unchanged. Plus source-audit
tokens and this audit's tokens.

Usage: python3 scripts/test-phoneready21.py [--seed]
Env: PHONEREADY21_PHONE=<path> overrides PHONE-READY.md path.
--seed: copy PHONE-READY.md to tmp/phase-phoneready21/, flip
SUPPLY-SOURCE-FOUND -> SUPPLY-SOURCE-LOST in copy, validate copy ->
FAIL rc1 expected; production untouched; scratch self-cleaned.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-phoneready21"
SUPPLY = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD_SHA = "3a13fea440d8c50295ae8aafbf9112c0821d7a5f"
PHONEREADY20_HEAD = "67566c6d297be3c4ddb700d1294692d533bcf411"
DEVSESS21_HEAD = "329b31ec857478b29510eb0e336f76d547dc5f0b"
PITGATE19_HEAD = "329b31ec857478b29510eb0e336f76d547dc5f0b"
PHOTOREC19_HEAD = "329b31ec857478b29510eb0e336f76d547dc5f0b"
OLD_HEAD = "977939417929662d845c80a97eacc12ce922d913"
PHOTO_SHA = "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"

PHONE_TOKENS = [
    "SUPPLY-SOURCE-FOUND",
    SUPPLY,
    CP_TOK,
    CSC_TOK,
    HOME_TOK,
    "CP-PRESENT: NO",
    "CSC-PRESENT: NO",
    "HOME_CSC-PRESENT: NO",
    "slot readiness 2/4",
    "user download same-package needed",
    "AP-PRESENT: YES",
    AP_META,
    "It is present locally now (5853721210 B)",
    "until same-package CP+CSC arrive the phone may not boot Android after a `--BOOT` flash",
    "CSC/OJM-only or BL-only files cannot restore the boot partition.",
    "Do not invent restore steps — ask the agent.",
    "Model must be SM-A715F only. Battery at least 50%.",
    "If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet.",
    "do not reflash boot10/boot11 just to recreate Stage 0.",
    "Hold Volume Down + Power until the warning screen — the blue Download Mode screen showing model SM-A715F.",
    "Alt entry (agent): from recovery `adb reboot download`",
    "Use a USB data cable (not charge-only), plugged directly into the computer.",
    "`sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash.",
    "heimdall detect",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.",
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "BOOT raw_token=... parsed_int=...",
    "`BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size in raw `tmp/phase-flash-pit.txt`, no abort.",
    "Gate: img size must be ≤ BOOT size else STOP — do not flash.",
    "img size must be ≤ BOOT size else STOP — do not flash.",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "photograph the FULL screen, top to bottom, all lines, no crop.",
    "After `BOOT upload successful`, run no reboot command: the phone reboots itself.",
    "Fill PHOTO-INTAKE.md (one form per flash + boot)",
    "Agent transcribes all visible lines (hex verbatim, last line first) and records outcome class (A)/(B)/(C).",
    "No positive `heimdall detect`: stop. Do not retry blindly.",
    "hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until power-off",
]
PHONE_ABSENT = [AP_NONMETA, "It is not present locally yet"]

AUDIT_TOKENS = [
    "RUNBOOK-CURRENT", "PHONEREADY21", "SUPPLY-SOURCE-FOUND", "AP-PRESENT: YES",
    "lines <=52 (got 52)", PHONE_SHA, HEAD_SHA, "3a13fea",
    PHONEREADY20_HEAD, "67566c6", DEVSESS21_HEAD, "329b31e",
    OLD_HEAD, "9779394", "tmp/phase-phoneready21/", "test-phoneready21",
    "GUIDE44", "WEBSTOCK2", "STOCKZIP1", "PITGATE19", "DEVSESS21",
    "SPEC-CURRENT", "PHOTOREC19", "PHOTO-CURRENT", "PHONEREADY20",
    "BOOT-SIZE-NOT-FOUND", "5853721210", "slot readiness 2/4",
    "size=389", "rc=2", "67108864", "measured-dump-governs",
    "mtime_ns=1797012606081462440", "S1", "S2",
    PHOTO_SHA, PARSER_SHA, BISECT_SHA, "1517568",
]

SOURCE_TOKENS = [
    ("PHONEREADY20-AUDIT.md", "RUNBOOK-CURRENT"),
    ("PHONEREADY20-AUDIT.md", PHONE_SHA),
    ("PHONEREADY20-AUDIT.md", "lines <=52 (got 52)"),
    ("PHONEREADY20-AUDIT.md", PHONEREADY20_HEAD),
    ("PHONEREADY20-AUDIT.md", "67566c6"),
    ("PHONEREADY20-AUDIT.md", "SPEC-CURRENT"),
    ("PHONEREADY20-AUDIT.md", "SUPPLY-SOURCE-FOUND"),
    ("PHONEREADY20-AUDIT.md", "AP-PRESENT: YES"),
    ("PHOTOREC19-AUDIT.md", "PHOTO-CURRENT"),
    ("PHOTOREC19-AUDIT.md", PHOTO_SHA),
    ("PHOTOREC19-AUDIT.md", DEVSESS21_HEAD),
    ("PHOTOREC19-AUDIT.md", "329b31e"),
    ("PHOTOREC19-AUDIT.md", "SPEC-CURRENT"),
    ("PHOTOREC19-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("PHOTOREC19-AUDIT.md", "MemoryBaseAddress="),
    ("PITGATE19-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("PITGATE19-AUDIT.md", "size=389"),
    ("PITGATE19-AUDIT.md", "rc=2"),
    ("PITGATE19-AUDIT.md", "67108864"),
    ("PITGATE19-AUDIT.md", "measured-dump-governs"),
    ("PITGATE19-AUDIT.md", PARSER_SHA),
    ("PITGATE19-AUDIT.md", PITGATE19_HEAD),
    ("PITGATE19-AUDIT.md", "mtime_ns=1797012606081462440"),
    ("PITGATE19-AUDIT.md", "1517568"),
    ("DEVSESS21-AUDIT.md", "SPEC-CURRENT"),
    ("DEVSESS21-AUDIT.md", DEVSESS21_HEAD),
    ("DEVSESS21-AUDIT.md", "329b31e"),
    ("DEVSESS21-AUDIT.md", "67566c6"),
    ("DEVSESS21-AUDIT.md", "AP-PRESENT: YES"),
    ("DEVSESS21-AUDIT.md", "67108864"),
    ("DEVSESS21-AUDIT.md", PHOTO_SHA),
    ("DEVSESS21-AUDIT.md", PARSER_SHA),
    ("DEVSESS21-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("DEVSESS21-AUDIT.md", "5853721210"),
    ("GUIDE44-AUDIT.md", PHONE_SHA),
    ("GUIDE44-AUDIT.md", "lines <=52 (got 52)"),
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


def validate_phone(text, prefix=""):
    n = norm(text)
    check(text.count("SUPPLY-SOURCE-FOUND") >= 1,
          f"{prefix}PHONE SUPPLY-SOURCE-FOUND count >=1 (got {text.count('SUPPLY-SOURCE-FOUND')})")
    check(text.count("AP-PRESENT: YES") >= 1,
          f"{prefix}PHONE AP-PRESENT: YES count >=1 (got {text.count('AP-PRESENT: YES')})")
    for tok in PHONE_TOKENS:
        check(tok in n, f"{prefix}PHONE token: {tok[:70]}")
    for tok in PHONE_ABSENT:
        check(tok not in n, f"{prefix}PHONE stale absent: {tok[:70]}")
    nlines = len(text.splitlines())
    check(nlines <= 52, f"{prefix}lines <=52 (got {nlines})")
    check(nlines == 52, f"{prefix}lines ==52 unchanged (got {nlines})")


def read_rel(rel):
    p = ROOT / rel
    return p.read_text(errors="replace") if p.exists() else None


def verify_sources():
    for rel, tok in SOURCE_TOKENS:
        src = read_rel(rel)
        check(src is not None and tok in norm(src), f"source {rel}: {tok[:60]}")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    phone_env = os.environ.get("PHONEREADY21_PHONE")
    phone_path = pathlib.Path(phone_env) if phone_env else ROOT / "PHONE-READY.md"
    if not phone_path.is_absolute():
        phone_path = (ROOT / phone_path).resolve()
    audit_path = ROOT / "PHONEREADY21-AUDIT.md"
    if not phone_path.exists() or not audit_path.exists():
        print(f"BLOCKED phone/audit absent: phone={phone_path} audit={audit_path}")
        return 2
    try:
        text = phone_path.read_text(errors="replace")
        print(f"INFO phone_lines={len(text.splitlines())} phone_bytes={phone_path.stat().st_size} "
              f"phone_sha256={hashlib.sha256(phone_path.read_bytes()).hexdigest()}")
        if seed:
            if "SUPPLY-SOURCE-FOUND" not in norm(text):
                print("FAIL seed token SUPPLY-SOURCE-FOUND not in PHONE-READY")
                return 1
            before = hashlib.sha256(phone_path.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "PHONE-READY.md"
            flipped = text.replace("SUPPLY-SOURCE-FOUND", "SUPPLY-SOURCE-LOST")
            copy_path.write_text(flipped)
            print(f"seed: flipped SUPPLY-SOURCE-FOUND -> SUPPLY-SOURCE-LOST in {copy_path.relative_to(ROOT)}")
            validate_phone(flipped, prefix="seed ")
            check(hashlib.sha256(phone_path.read_bytes()).hexdigest() == before,
                  "seed production PHONE-READY untouched")
        else:
            validate_phone(text)
            check(hashlib.sha256(phone_path.read_bytes()).hexdigest() == PHONE_SHA,
                  "PHONE sha256 == GUIDE44/PHONEREADY20 live sha")
            audit = norm(audit_path.read_text(errors="replace"))
            for tok in AUDIT_TOKENS:
                check(tok in audit, f"audit token: {tok[:70]}")
            verify_sources()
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
