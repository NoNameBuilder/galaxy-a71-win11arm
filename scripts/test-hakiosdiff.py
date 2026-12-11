#!/usr/bin/env python3
"""HAKIOSDIFF harness (stdlib only).

Clone-mode (tmp/phase-hakiosdiff/hakios/ present): pristine descriptor
count + DXE Heap descriptor name/range parsed verbatim from the clone
at runtime, DSC/FDF build tokens, live==pristine sha256 snapshot.
Post-cleanup static mode (clone absent): same expectations from
HAKIOSDIFF-AUDIT.md tokens + patches/* bodies + live tree (read-only).

Usage: python3 scripts/test-hakiosdiff.py [--seed]
Exit: 0 PASS, 1 FAIL.
--seed: copy MemoryMapLib.c source to tmp/phase-hakiosdiff/
seed-MemoryMapLib.c, flip heap name token DXE Heap -> DXE Heaq,
verify seed copy -> FAIL rc1, production sources untouched, seed removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-hakiosdiff"
CLONE = SCRATCH / "hakios"
CLONE_PKG = CLONE / "a71/uefi/Platforms/Samsung/a71Pkg"
LIVE_PKG = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
LIVE_SEC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")

EXPECTED_COMMIT = "7f8ded7158576897706146550454d9d08b5d2837"
HEAP_LINE = '{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
SHA256 = {
    "Library/MemoryMapLib/MemoryMapLib.c": "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    "a71.dsc": "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
    "a71.fdf": "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f",
    "Include/DXE.inc": "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3",
    "Include/APRIORI.inc": "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a",
}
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


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None


def descriptors(text):
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        m = re.match(r'\s*\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),', line)
        if m:
            out.append((i, m.group(1), m.group(2), m.group(3)))
    return out


def verify_heap_source(text, label):
    ents = descriptors(text)
    check(len(ents) == 71, f"{label} descriptor count 71 (got {len(ents)})")
    heap = [e for e in ents if e[1] == "DXE Heap"]
    check(len(heap) == 1, f"{label} exactly one 'DXE Heap' descriptor (got {len(heap)})")
    if heap:
        line_no, name, addr, length = heap[0]
        check(name == "DXE Heap", f"{label} heap name verbatim 'DXE Heap' (got {name!r})")
        check(addr == "0x97700000" and length == "0x04500000",
              f"{label} heap range 0x97700000+0x04500000 (got {addr}+{length})")
        check(line_no == 48, f"{label} heap descriptor at line 48 (got {line_no})")
    check(HEAP_LINE in text, f"{label} heap line verbatim token")


def verify_static(audit_text):
    check(EXPECTED_COMMIT in audit_text, "audit embeds hakios commit 7f8ded7")
    check(HEAP_LINE in audit_text, "audit embeds pristine heap line verbatim")
    check("71 descriptors" in audit_text, "audit descriptor count 71 token")
    check('LocateMemoryRegionByName ("DXE Heap"' in audit_text, "audit SEC DXE Heap lookup token")
    check('"DXE_Heap"' in audit_text, "audit SEC DXE_Heap fallback token")
    check("scripts/fdbuild.sh" in audit_text, "audit build entry fdbuild.sh token")
    check("./unixnu build firmware" in audit_text, "audit unixnu build entry token")
    check("20 rows" in audit_text, "audit delta rows count token (20 rows)")
    for tok in ("memmap-fwregions", "memmap-heap-fix", "mu-sister-sync",
                "fv-trim-fix", "a71pkg-windows-acpi", "HakiShim"):
        check(tok in audit_text, f"audit names {tok}")
    check("FD2-passes" in audit_text and "FD2-fails-same" in audit_text,
          "audit bisect mapping both branches")
    check("DisplayReEnabler` count 0" in audit_text, "audit pristine DisplayReEnabler absent token")
    for rel, want in SHA256.items():
        check(want in audit_text, f"audit embeds sha {rel} {want[:12]}")
        check(sha(LIVE_PKG / rel) == want, f"live sha pristine {rel}")
    # patch bodies (post-cleanup static)
    def patch_text(name):
        p = ROOT / "patches" / name
        return p.read_text(errors="replace") if p.exists() else ""
    check('{"DXE Heap", 0x9A917000, 0x012E9000,' in patch_text("memmap-heap-fix.patch"),
          "heap-fix patch renames tail to DXE Heap 0x9A917000+0x12E9000")
    check("DXE Heap Upper" in patch_text("a71pkg-memmap-fwregions.patch"),
          "fwregions patch DXE Heap Upper token")
    check("DisplayReEnablerDxe" in patch_text("a71pkg-fv-trim.patch"),
          "fv-trim patch DisplayReEnablerDxe token")
    check("HakiShim" in patch_text("a71pkg-windows-acpi.patch"),
          "windows-acpi patch HakiShim drop token")
    # live SEC lookup (installed shared tree, pristine-intended)
    sec = LIVE_SEC.read_text(errors="replace") if LIVE_SEC.exists() else ""
    check('LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);' in sec, "live Sec.c DXE Heap lookup")
    check('LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);' in sec, "live Sec.c DXE_Heap fallback")
    check('Failed to Locate \\"DXE Heap\\" Memory Region!' in sec, "live Sec.c failure string")
    # sibling audits still carry the cited tokens
    fm = ROOT / "FDMEMMAP-AUDIT.md"
    check(fm.exists() and "memmap-fwregions" in fm.read_text(errors="replace"), "FDMEMMAP first-risky token")
    gap = ROOT / "acpi/GAP529-AUDIT.md"
    check(gap.exists() and "modelled-unreachable" in gap.read_text(errors="replace"), "GAP529 modelled-dead token")


def verify_clone():
    check(CLONE_PKG.exists(), "clone a71Pkg present")
    if not CLONE_PKG.exists():
        return
    mm = CLONE_PKG / "Library/MemoryMapLib/MemoryMapLib.c"
    check(mm.exists(), "clone MemoryMapLib.c present")
    if mm.exists():
        verify_heap_source(mm.read_text(errors="replace"), "clone")
        check(sha(mm) == SHA256["Library/MemoryMapLib/MemoryMapLib.c"], "clone MemoryMapLib.c sha == live/pristine")
    dsc = (CLONE_PKG / "a71.dsc").read_text(errors="replace") if (CLONE_PKG / "a71.dsc").exists() else ""
    check("PcdImageLargeAddressLoad|FALSE" in dsc, "clone DSC LargeAddressLoad FALSE")
    check("PcdPlatformBootTimeOut|0" in dsc, "clone DSC BootTimeOut 0")
    check("!include MooreaPkg/MooreaPkg.dsc.inc" in dsc, "clone DSC MooreaPkg include")
    fdf = (CLONE_PKG / "a71.fdf").read_text(errors="replace") if (CLONE_PKG / "a71.fdf").exists() else ""
    check("INF SiliciumPkg/Sec/Sec.inf" in fdf, "clone FDF Sec.inf entry")
    check("INF a71Pkg/Application/HakiShim/HakiShim.inf" in fdf, "clone FDF HakiShim present (pristine)")
    for inc in ("Include/DXE.inc", "Include/APRIORI.inc"):
        t = (CLONE_PKG / inc).read_text(errors="replace") if (CLONE_PKG / inc).exists() else ""
        check("DisplayReEnabler" not in t, f"clone {inc} no DisplayReEnabler (pristine)")
    check((CLONE / "a71/scripts/fdbuild.sh").exists(), "clone build entry a71/scripts/fdbuild.sh present")
    check((CLONE / "a71/scripts/install-uefi-platform.py").exists(), "clone install-uefi-platform.py present")


def main():
    seed = "--seed" in sys.argv
    audit_path = ROOT / "HAKIOSDIFF-AUDIT.md"
    if not audit_path.exists():
        print(f"FAIL audit absent: {audit_path}")
        return 1
    audit_text = audit_path.read_text(errors="replace")

    if seed:
        src = CLONE_PKG / "Library/MemoryMapLib/MemoryMapLib.c"
        if not src.exists():
            src = LIVE_PKG / "Library/MemoryMapLib/MemoryMapLib.c"
        if not src.exists():
            print("FAIL seed source absent")
            return 1
        before = sha(src)
        text = src.read_text(errors="replace")
        if "DXE Heap" not in text:
            print("FAIL seed token DXE Heap not in source")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-MemoryMapLib.c"
        seeded = text.replace('{"DXE Heap",', '{"DXE Heaq",', 1)
        seed_path.write_text(seeded)
        print(f"SEED flipped heap name token DXE Heap -> DXE Heaq in {seed_path.relative_to(ROOT)}")
        verify_heap_source(seeded, "seed")
        check(sha(src) == before, "seed: production source untouched")
        try:
            seed_path.unlink()
            if SCRATCH.exists() and not any(SCRATCH.iterdir()):
                SCRATCH.rmdir()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_static(audit_text)
    if CLONE_PKG.exists():
        print("MODE clone present")
        verify_clone()
    else:
        print("MODE post-cleanup (clone absent, static only)")
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
