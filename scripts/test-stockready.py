#!/usr/bin/env python3
"""STOCKREADY harness. Stdlib only, metadata stat only (no content reads).

default   validate STOCK-READY.md (tokens, UNKNOWNs, <=42 lines) + stat
          on-disk AP zip size (no sha/content read; APVERIFY pending).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AP_DISK = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
           "user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
AP_INNER = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
            "user_low_ship_MULTI_CERT_meta_OS13.tar.md5")
AP_OLD = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
          "user_low_ship_MULTI_CERT.tar.md5.zip")
AP_PATH = Path("/home/signalss/Downloads") / AP_DISK
AP_SIZE = 5853721210
AP_PATTERN = ("AP_<PDA>_<CSC?>_<changelist>_REV00_"
              "user_low_ship_MULTI_CERT.tar.md5")
NEEDLES = [
    "SM-A715F",
    AP_DISK,
    AP_INNER,
    "_meta_OS13",
    "7367731322 bytes",
    "_FirmwareInfo_Samfw.com.txt",
    "5853721210 bytes",
    "/home/signalss/Downloads/" + AP_DISK,
    "on disk now",
    "You do not need to fetch or move it",
    AP_PATTERN,
    "UNKNOWN",
    "<CSC?>",
    "CSC token is NOT derivable from the BL filename",
    "INFERRED prefix, not in BL filename",
    "INFERRED reuse of BL field 2, `A715FXXSBDXB1`",
    "INFERRED reuse of BL field 4, `MQB77793475`",
    "INFERRED reuse of BL field 5",
    "INFERRED reuse of BL suffix",
    "applied to AP by inference",
    "INFERRED wrapping",
    "Do not relabel it a proven CSC token",
    "recorded as-is, no meaning claimed",
    "`~/Downloads/`",
    "recovery = our boot images only",
    "may not boot Android after a `--BOOT` flash",
    "Recovery / Download Mode remain reachable",
    "no `--AP` token",
    "heimdall flash --BOOT out/stock-boot-DXB1.img",
    "AP tar itself is not heimdall-flashed",
    "pending APVERIFY — not claimed here",
    "AP file to AP slot",
    "No temporal slot order asserted",
    "wrong-variant AP (5G/other model",
    "must not be used",
    "SM-A716*",
    "50958440 bytes is BL only",
]
FORBIDDEN = [
    "You fetch one file",
    "Exact name to get",
    "Size: UNKNOWN locally",
    AP_OLD,
]


def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    for n in FORBIDDEN:
        if n in text:
            fails.append(f"stale/forbidden token present: {n[:80]}")
    nlines = len(text.splitlines())
    if nlines > 42:
        fails.append(f"too many lines: {nlines} > 42")
    return fails


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "STOCK-READY.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    for n in FORBIDDEN:
        print(("ok  " if n not in text else "FAIL") + f" absent {n[:80]}")
    print(f"ok   lines <= 42 ({len(text.splitlines())})"
          if len(text.splitlines()) <= 42 else "FAIL lines > 42")
    # metadata-only stat of on-disk AP zip (exists + exact size, no reads)
    try:
        sz = os.path.getsize(AP_PATH)
        ok = sz == AP_SIZE
        print(("ok  " if ok else "FAIL") + f" AP on-disk stat size={sz}")
        if not ok:
            fails.append("AP stat size")
    except Exception as e:
        print(f"FAIL AP on-disk stat: {e}")
        fails.append("AP stat")
    flipped = text.replace("SM-A715F", "SM-A716F")
    if validate(flipped):
        print("ok   seed: flipped model token SM-A715F->SM-A716F rejected")
    else:
        print("FAIL seed: flipped model token accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
