#!/usr/bin/env python3
"""Stdlib harness for acpi/HANGSYNTH-AUDIT.md token asserts.
Seed: --seed flips a matrix class token in a tmp copy; seeded verify must FAIL.
"""
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi/HANGSYNTH-AUDIT.md"
TMP = ROOT / "tmp/phase-hangsynth"


def checks(text):
    fails = []
    def need(cond, msg):
        if not cond:
            fails.append(msg)
    ro = re.findall(r"\|\s*RO-\d+\s*\|", text)
    need(len(ro) == 10, f"ruled-out count {len(ro)} != 10")
    for tok in ("RO-01", "RO-10", "Length", "CheckSum", ":529 splits",
                "ArmCpuDxe attrs", "EnvDxe :529", "SecMain silent",
                "ValidateMemoryMap", "exception-handler-as-Length-paraphrase"):
        need(tok in text, f"missing ruled-out token {tok!r}")
    for name in ("R08", "R09", "R11", "R01"):
        need(re.search(rf"\b{name}\b", text) is not None, f"missing suspect {name}")
    mx = re.findall(r"^\|\s*MX-[A-Z0-9]+\s*\|", text, flags=re.M)
    need(len(mx) == 17, f"matrix rows {len(mx)} != 17")
    for cls in ("MX-A1", "MX-B1", "MX-C1", "MX-D1", "MX-D2", "MX-D3"):
        need(re.search(rf"^\|\s*{cls}\s*\|", text, flags=re.M) is not None,
             f"missing matrix class row {cls}")
    for cls in ("(A)", "(B)", "(C)", "(D)"):
        pass  # class letters covered by MX rows + section text
    for tok in ("Class A", "Class B", "Class C", "Class D", "D-later", "D-different",
                "MemoryProfileInit", "MemoryBaseAddress", "Loading driver",
                "Synchronous Exception"):
        need(tok in text, f"missing matrix variant token {tok!r}")
    for lh in ("LH-a", "LH-b", "LH-c", "LH-d"):
        need(lh in text, f"missing live hypothesis {lh}")
    for tok in ("DXEASSERT", "APCENSUS", "ABSENT", "0x794000", "0x966000",
                "0x1D2000", "144", "136", "seclog", "NOT recommended pre-photo"):
        need(tok in text, f"missing token {tok!r}")
    need("FX-04" in text and "FX-02" in text, "missing FD12 fix specs")
    return fails


def run(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    fails = checks(text)
    return fails


def main():
    if not AUDIT.exists():
        print(f"FAIL missing {AUDIT}")
        return 1
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "audit-seed.md"
        data = AUDIT.read_text(encoding="utf-8")
        if "| MX-A1 |" not in data:
            print("FAIL seed precondition: MX-A1 token absent")
            return 1
        seed.write_text(data.replace("| MX-A1 |", "| MX-Z1 |", 1), encoding="utf-8")
        fails = run(seed)
        seed.unlink(missing_ok=True)
        after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        if before != after:
            print("FAIL production audit mutated by seed")
            return 1
        if not fails:
            print("FAIL seed did not fail (expected rc1)")
            return 1
        print(f"SEED FAIL as required rc=1 fails={fails}")
        return 1
    fails = run(AUDIT)
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        return 1
    print("PASS hangsynth token asserts (ruled-out=10, matrix=17, suspects R08/R09/R11/R01, classes A/B/C/D)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
