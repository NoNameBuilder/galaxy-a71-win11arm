#!/usr/bin/env python3
"""LZ4Q harness. Stdlib only, local reads only (no device, no emulation).

default   validate LZ4-AUDIT.md tokens; census counts recomputed live
          for HEIMHELP appendix, FLASHCMD whole file, heimdall binary.
<path>    validate that audit copy instead.
--seed    copy audit to tmp/phase-lz4q/, flip verdict token, validate
          the copy -> FAIL rc1 expected; scratch copy removed.
Exit 0=PASS 1=FAIL.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "LZ4-AUDIT.md"
HEIMHELP = ROOT / "HEIMHELP-AUDIT.md"
FLASHCMD = ROOT / "FLASHCMD-AUDIT.md"
BINARY = Path("/usr/bin/heimdall")
SCRATCH = ROOT / "tmp" / "phase-lz4q"
PAT = re.compile(r"lz4", re.I)


def heimhelp_appendix_occ():
    lines = HEIMHELP.read_text(errors="replace").splitlines()
    idx = [i for i, l in enumerate(lines) if l.startswith("## Appendix A")]
    if not idx:
        return None
    return sum(len(PAT.findall(l)) for l in lines[idx[0]:])


def file_occ(path):
    return sum(len(PAT.findall(l))
               for l in path.read_text(errors="replace").splitlines())


def binary_occ():
    if not BINARY.exists():
        return None
    return BINARY.read_bytes().lower().count(b"lz4")


def validate(text):
    fails = []
    hh = heimhelp_appendix_occ()
    fc = file_occ(FLASHCMD)
    bc = binary_occ()
    dyn = [
        "LZ4Q_VERDICT=UNKNOWN",
        f"HEIMHELP_APPENDIX_LZ4_OCC={hh}",
        f"FLASHCMD_LZ4_OCC={fc}",
        f"BINARY_LZ4_COUNT={bc}",
    ]
    needles = dyn + [
        "boot.img.lz4",
        "17972985",
        "Help absence does not prove unsupported",
        "Odin on a Windows host, load each",
        "package file into the slot matching its own filename prefix",
        "gated on a device test",
        "TOP_MD_LZ4_OCC=100",
        "TOP_MD_HIT_LINES=77",
        "ACPI_MD_LZ4_OCC=0",
    ]
    forbidden = ["LZ4Q_VERDICT=SUPPORTED"]
    for n in needles:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    for n in forbidden:
        if n in text:
            fails.append(f"forbidden token present: {n[:80]}")
    if text.count("LZ4Q_VERDICT=UNKNOWN") != 1:
        fails.append("verdict token count != 1")
    return fails, needles, forbidden, (hh, fc, bc)


def run_validate(label, text):
    fails, needles, forbidden, counts = validate(text)
    print(f"{label} heimhelp_appendix_occ={counts[0]} "
          f"flashcmd_occ={counts[1]} binary_lz4_count={counts[2]}")
    for n in needles:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    for n in forbidden:
        print(("ok  " if n not in text else "FAIL") + f" absent {n[:80]}")
    print("PASS" if not fails else "FAIL " + "; ".join(fails))
    return fails


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        try:
            text = AUDIT.read_text(errors="replace")
        except Exception as e:
            print(f"FAIL cannot read {AUDIT}: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "LZ4-AUDIT-seed.md"
        flipped = text.replace("LZ4Q_VERDICT=UNKNOWN",
                                 "LZ4Q_VERDICT=SUPPORTED")
        seed.write_text(flipped)
        print(f"seed copy {seed} verdict flipped UNKNOWN->SUPPORTED")
        try:
            fails = run_validate("seed:", seed.read_text(errors="replace"))
        finally:
            seed.unlink(missing_ok=True)
            print("ok   seed copy removed")
        return 1 if fails else 0
    path = Path(arg) if arg else AUDIT
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path}")
    fails = run_validate("audit:", text)
    flipped = text.replace("LZ4Q_VERDICT=UNKNOWN",
                             "LZ4Q_VERDICT=SUPPORTED")
    ffails, _, _, _ = validate(flipped)
    if ffails:
        print("ok   seed: flipped verdict token rejected")
    else:
        print("FAIL seed: flipped verdict token accepted")
        fails = fails + ["seed"]
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
