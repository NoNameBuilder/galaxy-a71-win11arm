#!/usr/bin/env python3
"""GPU ACPI lane harness (stdlib only).

Temp-merges acpi/extra-gpu.dsl into a COPY of acpi/a71.dsl under
tmp/phase-gpu/ (sources never modified) and checks:
  1. iasl: 0 errors, and no _CLS package-length remark (2106) in output.
  2. Every Memory32Fixed base in the fragment is a `reg` base in sm7150.dtsi.
  3. No duplicate device/object names between fragment and base
     (the fragment's Scope(GPU0) _CLS is an intentional replacement of
     a71.dsl:410, handled by the merge rule below, not a duplicate).

Merge rule (documented in acpi/extra-gpu.dsl): the base _CLS line
/Package (0x04)/ is removed from the TEMP copy only, because a Scope
redefinition appended on top is iasl Error 6074.

Usage: python3 scripts/test-gpu-acpi.py [--dts PATH] [--base DSL] [--fragment DSL]
Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-gpu"
DEFAULT_DTS = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok:
        fails.append(label)


def dts_reg_bases(path):
    """Bases from 2-cell reg entries: <hi base zero size> groups of 4."""
    text = path.read_text(errors="replace")
    bases = set()
    for m in re.finditer(r"\breg\s*=\s*((?:<[^;{}]*>[\s,]*)+);", text, re.S):
        toks = re.findall(r"<([^>]*)>", m.group(1))
        nums = []
        for t in toks:
            nums += [int(x, 0) for x in re.findall(r"0x[0-9a-fA-F]+|\d+", t)]
        if len(nums) >= 2 and len(nums) % 2 == 0 and len(nums) % 4 == 0:
            for i in range(0, len(nums), 4):
                bases.add(nums[i + 1])
        elif len(nums) >= 1:
            bases.add(nums[0])
    return bases


def frag_mmio_bases(text):
    return [int(x, 16) for x in re.findall(r"Memory32Fixed\s*\(\s*\w+,\s*(0x[0-9a-fA-F]+)", text)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dts", type=Path, default=DEFAULT_DTS)
    ap.add_argument("--base", type=Path, default=ROOT / "acpi/a71.dsl")
    ap.add_argument("--fragment", type=Path, default=ROOT / "acpi/extra-gpu.dsl")
    args = ap.parse_args()

    for p in (args.dts, args.base, args.fragment):
        if not p.exists():
            print(f"FAIL missing-input {p}")
            return 1
    if not shutil.which("iasl"):
        print("FAIL iasl-not-found")
        return 1

    base_text = args.base.read_text()
    frag_text = args.fragment.read_text()

    # --- check 3: duplicate names (fragment _CLS Scope = replacement) ---
    # Bare reserved names (_HID/_CRS/...) legitimately repeat under
    # different devices; full-path duplicates are caught by iasl below
    # (Error 6074). Hard check here: new Device names vs base devices.
    frag_devs = set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", frag_text))
    base_devs = set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", base_text))
    dup_devs = frag_devs & base_devs
    print(f"INFO fragment devices={sorted(frag_devs)} base devices={len(base_devs)}")
    check("duplicate-names=0", not dup_devs, f"dup={sorted(dup_devs)}")

    # --- check 2: fragment MMIO bases in dtsi reg set ---
    bases = dts_reg_bases(args.dts)
    mmio = frag_mmio_bases(frag_text)
    print(f"INFO dtsi reg bases={len(bases)} fragment MMIO={['0x%08X' % b for b in mmio]}")
    check("mmio-in-dtsi", all(b in bases for b in mmio),
          ", ".join("0x%08X:%s" % (b, "ok" if b in bases else "MISSING") for b in mmio))

    # --- check 1: temp merged compile ---
    SCRATCH.mkdir(parents=True, exist_ok=True)
    merged = SCRATCH / "merged-gpu.dsl"
    lines = base_text.splitlines(True)
    # drop final DefinitionBlock '}' (test-extra-acpi.sh pattern)
    body = "".join(lines[:-1])
    removed = 0
    if re.search(r"Scope\s*\(\\_SB\.GPU0\)", frag_text) and "_CLS" in frag_text:
        body, removed = re.subn(r"^[^\n]*Name\s*\(\s*_CLS[^\n]*\n", "", body, count=1, flags=re.M)
    print(f"INFO merge: base _CLS lines removed from temp copy = {removed} (replacement rule)")
    merged.write_text(body + frag_text + "}\n")

    proc = subprocess.run(["iasl", "-p", str(SCRATCH / "DSDT-gpu"), str(merged)],
                          capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    print(out)
    m = re.search(r"Compilation (?:successful|failed)\. (\d+) Errors?", out)
    errors = int(m.group(1)) if m else -1
    check("iasl-0-errors", proc.returncode == 0 and errors == 0, f"rc={proc.returncode} errors={errors}")
    check("cls-warning-absent", "2106" not in out and "_CLS" not in out,
          "2106/_CLS" if ("2106" in out or "_CLS" in out) else "")
    check("aml-produced", (SCRATCH / "DSDT-gpu.aml").exists())

    print(f"RESULT {'FAIL' if fails else 'PASS'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
