#!/usr/bin/env python3
"""GUIDE29 harness (stdlib only).

Asserts FLASHDRY G1-G3 gap lines added to TEST-GUIDE.md:
 G1 explicit boot/no-reboot + wait timeout after flash (step 9),
 G2 print-pit rc/non-empty stop check before pit-parse (steps 5->6),
 G3 BOOT-size unit gloss in the <= compare (steps 6->7).
Plus order at step positions, no invented `heimdall reboot` command,
flash census unchanged (5), GUIDE26 dd expansion preserved.

Usage: python3 scripts/test-guide29.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip the G2 added line in a tmp/phase-guide29/ copy,
verify copy -> FAIL rc1 expected, production doc untouched,
seed copy + scratch self-cleaned.
"""
import argparse
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide29"

G1_TOKENS = [
    ("After `BOOT upload successful`, run no reboot command: the phone reboots itself.", "G1 no-reboot-command line"),
    ("Wait for freeze or UI", "G1 wait for freeze or UI"),
    ("<TIMEOUT TBD by protocol owner>", "G1 timeout TBD placeholder (not invented)"),
    ("'no freeze/UI within timeout'", "G1 no-freeze/UI report token"),
    ("Do not unplug/replug before the photo unless told.", "G1 do-not-unplug/replug"),
]
G2_TOKENS = [
    ("Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse.", "G2 print-pit rc/non-empty/Entry# check"),
    ("On rc≠0 or empty file: stop, report exact heimdall output, do not flash.", "G2 on-fail stop"),
]
G3_TOKENS = [
    ("Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry;", "G3 record BOOT size with unit as printed"),
    ("state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare.", "G3 conversion-to-bytes next to parsed_int"),
    ("eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.", "G3 unclear-unit eyeball/both-numbers/no-flash"),
]
DD_EXPANDED = ("dd if=out/a71-winpe.img of=<host_esp_slice> "
               "bs=512 skip=34 count=1638400")
DD_SHORTHAND = "dd ... bs=512 skip=34 count=1638400"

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
    for token, label in G1_TOKENS + G2_TOKENS + G3_TOKENS:
        check(token in text, f"{prefix}{label}")
    check("heimdall reboot" not in text,
          f"{prefix}G1 no invented `heimdall reboot` command")
    # Step-position order (FLASHDRY 11-step table).
    g1 = line_no(lines, G1_TOKENS[0][0])
    photo = line_no(lines, "Photograph the screen as soon as it freezes")
    check(g1 is not None and photo is not None and g1 < photo,
          f"{prefix}G1 step 9 before step 10 photo (G1 L{g1} < photo L{photo})")
    print_pit = line_no(lines, "heimdall print-pit > tmp/phase-flash-pit.txt")
    g2 = line_no(lines, G2_TOKENS[0][0])
    pit_parse = line_no(lines, "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt")
    check(None not in (print_pit, g2, pit_parse) and print_pit < g2 < pit_parse,
          f"{prefix}G2 step 5->6 print-pit < G2 < pit-parse ({print_pit}<{g2}<{pit_parse})")
    parser = line_no(lines, "Parser is entry-aware")
    g3 = line_no(lines, G3_TOKENS[0][0])
    gate = line_no(lines, "Gate: image size must be ≤ BOOT size else STOP — do not flash.")
    check(None not in (parser, g3, gate) and parser < g3 < gate,
          f"{prefix}G3 step 6->7 parser < G3 < gate ({parser}<{g3}<{gate})")
    flash = [ln for ln in lines if "heimdall flash --BOOT" in ln]
    check(len(flash) == 5, f"{prefix}flash census unchanged ==5 (n={len(flash)})")
    check(DD_EXPANDED in text, f"{prefix}GUIDE26 dd expanded form preserved")
    check(DD_SHORTHAND not in text, f"{prefix}GUIDE26 dd shorthand still absent")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--doc", default=None)
    args = ap.parse_args()
    doc_path = ROOT / "TEST-GUIDE.md"
    if args.doc:
        doc_path = pathlib.Path(args.doc)
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED guide doc absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if args.seed:
        seed_token = G2_TOKENS[0][0]
        if seed_token not in text:
            print(f"FAIL seed G2 token not in doc: {seed_token}")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-TEST-GUIDE.md"
        seeded_lines = [ln for ln in text.splitlines() if seed_token not in ln]
        seeded = "\n".join(seeded_lines) + "\n"
        seed_path.write_text(seeded)
        print(f"SEED stripped one added line (G2) in {seed_path.relative_to(ROOT)}")
        verify_doc(seeded, prefix="seed:")
        prod = ROOT / "TEST-GUIDE.md"
        now = hashlib.sha256(
            prod.read_text(errors="replace").encode()).hexdigest() if prod.exists() else None
        check(now == before, "seed: production doc untouched")
        try:
            seed_path.unlink()
            if not any(SCRATCH.iterdir()):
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
