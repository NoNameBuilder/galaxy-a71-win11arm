#!/usr/bin/env python3
"""UNMODEL1 harness: verdict token + quoted Length candidates + heap-fix
delta + 3 live anchor re-greps in the build-source tree. Stdlib only.
--seed flips the verdict token in a tmp copy only -> FAIL rc1."""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "UNMODEL1-AUDIT.md"
UEFI = Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp" / "phase-unmodel1" / "seed"

ANCHORS = [
    (UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c",
     'LocateMemoryRegionByName ("DXE Heap"'),
    (UEFI / "Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c",
     "MemoryBaseAddress=0x%Lx"),
    (UEFI / "Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c",
     "ASSERT (Length >= MinimalMemorySizeNeeded);"),
]

QUOTED = [
    "VERDICT: WINDOW-CLOSED",
    "ASSERT (Length >= MinimalMemorySizeNeeded);",
    "ASSERT (Length != 0);",
    "ASSERT ((*Length & EFI_PAGE_MASK) == 0);",
    "ASSERT ((Length & 0x1) == 0);",
    "Decompress GetInfo Failed - %r",
]


def verify(audit_path):
    fails = []
    if not audit_path.exists():
        return [f"audit missing: {audit_path}"]
    text = audit_path.read_text(errors="replace")
    if not re.search(r"VERDICT:\s*WINDOW-CLOSED\b", text):
        fails.append("verdict token WINDOW-CLOSED missing")
    for q in QUOTED:
        if q not in text:
            fails.append(f"quoted candidate missing: {q!r}")
    # heap-fix patch introduces/removes no DEBUG/ASSERT/Print
    patch = ROOT / "patches" / "memmap-heap-fix.patch"
    if not patch.exists():
        fails.append("heap-fix patch missing")
    else:
        bad = [ln for ln in patch.read_text(errors="replace").splitlines()
               if (ln.startswith("+") and not ln.startswith("+++")
                   or ln.startswith("-") and not ln.startswith("---"))
               and any(k in ln for k in ("DEBUG", "ASSERT", "Print("))]
        if bad:
            fails.append(f"heap-fix patch has print/assert delta: {bad}")
    # 3 live anchor re-greps in build-source tree
    for path, needle in ANCHORS:
        if not path.exists():
            fails.append(f"anchor file missing: {path}")
            continue
        lines = path.read_text(errors="replace").splitlines()
        hits = [i + 1 for i, ln in enumerate(lines) if needle in ln]
        if not hits:
            fails.append(f"anchor not found in {path}: {needle!r}")
        else:
            print(f"anchor ok {path.relative_to(UEFI)}:{hits[0]} {needle!r}")
    return fails


def main():
    seed = "--seed" in sys.argv
    if not seed:
        fails = verify(AUDIT)
        if fails:
            for f in fails:
                print(f"FAIL {f}")
            print("UNMODEL1 FAIL")
            return 1
        print("UNMODEL1 PASS verdict=WINDOW-CLOSED anchors=3")
        return 0
    # seed mode: flip verdict in tmp copy only, expect FAIL rc1
    before = hashlib.sha256(AUDIT.read_bytes()).hexdigest() if AUDIT.exists() else ""
    SCRATCH.mkdir(parents=True, exist_ok=True)
    copy = SCRATCH / "UNMODEL1-AUDIT.md"
    copy.write_text(AUDIT.read_text(errors="replace").replace(
        "WINDOW-CLOSED", "WINDOW-OPENED"))
    fails = verify(copy)
    after = hashlib.sha256(AUDIT.read_bytes()).hexdigest() if AUDIT.exists() else ""
    copy.unlink(missing_ok=True)
    print(f"seed fails={len(fails)} production_sha_unchanged={before == after}")
    for f in fails:
        print(f"seed FAIL(expected) {f}")
    if before != after:
        print("seed FAIL production audit was modified")
        return 1
    if not fails:
        print("seed FAIL harness did not fail on flipped verdict")
        return 1
    print("UNMODEL1 SEED FAIL expected rc1")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
