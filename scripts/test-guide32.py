#!/usr/bin/env python3
"""GUIDE32 harness (stdlib only).

Asserts PHONE-READY.md carries FLASHDRY G1-G3 lines (GUIDE29
TEST-GUIDE wording, GUIDE30 BISECT-PROTOCOL copies) at FLASHDRY
step positions in the phone sheet:
 G1 explicit boot/no-reboot + wait timeout after flash (step 9,
    inside PHONE-READY step 4, after flash, before PHOTO-INTAKE),
 G2 print-pit rc/non-empty stop check before pit-parse (steps 5->6),
 G3 BOOT-size unit gloss in the <= compare (steps 6->7).
Plus lines <=52 (cap), no invented `heimdall reboot` command,
preserved Download/power button tokens.
Present disposition as found (all G tokens present in doc; no
waived G -- see GUIDE32-AUDIT.md).

Usage: python3 scripts/test-guide32.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: flip button token (Volume Down -> Volume Up) in a
tmp/phase-guide32/ copy, verify copy -> FAIL rc1 expected,
production doc untouched, seed copy + scratch self-cleaned.
"""
import argparse
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide32"

G1_TOKENS = [
    ("After `BOOT upload successful`, run no reboot command: the phone reboots itself.", "G1 present: no-reboot-command line"),
    ("Wait for freeze or UI", "G1 present: wait for freeze or UI"),
    ("<TIMEOUT TBD by protocol owner>", "G1 present: timeout TBD placeholder (not invented)"),
    ("'no freeze/UI within timeout'", "G1 present: no-freeze/UI report token"),
    ("Do not unplug/replug before the photo unless told.", "G1 present: do-not-unplug/replug before photo"),
]
G2_TOKENS = [
    ("Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse.", "G2 present: print-pit rc/non-empty/Entry# check"),
    ("On rc≠0 or empty file: stop, report exact heimdall output, do not flash.", "G2 present: on-fail stop"),
]
G3_TOKENS = [
    ("Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry;", "G3 present: record BOOT size with unit as printed"),
    ("state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare.", "G3 present: conversion-to-bytes next to parsed_int"),
    ("eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.", "G3 present: unclear-unit eyeball/both-numbers/no-flash"),
]
BUTTON_TOKENS = [
    ("Volume Down + Power", "preserved button: Volume Down + Power"),
    ("Volume Down + Power ~10 s", "preserved button: ~10 s"),
    ("VolDn+Power", "preserved button: VolDn+Power"),
    ("for 10 seconds", "preserved button: for 10 seconds"),
]

fails = []
passes = 0


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def line_no(lines, token):
    for i, ln in enumerate(lines):
        if token in ln:
            return i + 1
    return None


def verify_doc(text, prefix=""):
    lines = text.splitlines()
    for token, label in G1_TOKENS + G2_TOKENS + G3_TOKENS + BUTTON_TOKENS:
        check(token in text, f"{prefix}{label}")
    check("heimdall reboot" not in text,
          f"{prefix}G1 no invented `heimdall reboot` command")
    check(len(lines) <= 52,
          f"{prefix}doc lines <=52 (got {len(lines)})")
    # FLASHDRY step positions adapted to PHONE-READY steps 3-4.
    print_pit = line_no(lines, "heimdall print-pit > tmp/phase-flash-pit.txt")
    g2 = line_no(lines, G2_TOKENS[0][0])
    pit_parse = line_no(lines, "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt")
    check(None not in (print_pit, g2, pit_parse) and print_pit < g2 < pit_parse,
          f"{prefix}G2 step 5->6 print-pit < G2 < pit-parse ({print_pit}<{g2}<{pit_parse})")
    record = line_no(lines, "BOOT raw_token=... parsed_int=...")
    g3 = line_no(lines, G3_TOKENS[0][0])
    gate = line_no(lines, "Gate: img size must be ≤ BOOT size else STOP")
    check(None not in (record, g3, gate) and record < g3 < gate,
          f"{prefix}G3 step 6->7 record < G3 < gate ({record}<{g3}<{gate})")
    flash = line_no(lines, "heimdall flash --BOOT out/Mu-a71-boot-bisect.img")
    g1 = line_no(lines, G1_TOKENS[0][0])
    intake = line_no(lines, "Fill PHOTO-INTAKE.md (one form per flash + boot)")
    check(None not in (flash, g1, intake) and flash < g1 < intake,
          f"{prefix}G1 step 9 flash < G1 < PHOTO-INTAKE ({flash}<{g1}<{intake})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--doc", default=None)
    args = ap.parse_args()
    doc_path = ROOT / "PHONE-READY.md"
    if args.doc:
        doc_path = pathlib.Path(args.doc)
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED runbook absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if args.seed:
        if "Volume Down + Power" not in text:
            print("FAIL seed button token not in doc: Volume Down + Power")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-PHONE-READY.md"
        seeded = text.replace("Volume Down + Power", "Volume Up + Power")
        seed_path.write_text(seeded)
        print(f"SEED flipped Volume Down -> Volume Up (all occurrences) "
              f"in {seed_path.relative_to(ROOT)}")
        verify_doc(seeded, prefix="seed:")
        prod = ROOT / "PHONE-READY.md"
        now = hashlib.sha256(
            prod.read_text(errors="replace").encode()).hexdigest() if prod.exists() else None
        check(now == before, "seed: production doc untouched")
        try:
            seed_path.unlink()
            if SCRATCH.exists() and not any(SCRATCH.iterdir()):
                SCRATCH.rmdir()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_doc(text)
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
