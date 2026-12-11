#!/usr/bin/env python3
"""Binsize harness: recompute MinimalMemorySizeNeeded for a71 FD10.

Stdlib only. Parses PcdMemoryTypeEfi* from live SiliciumPkg.dsc.inc
(FD10 copy first, pristine /home/signalss/a71/uefi second, embedded
snapshot last). Optional argv[1] = path to a dsc.inc copy to parse
instead (used for seed-failure check).

Algorithm (see acpi/BINSIZE-AUDIT.md):
  PopulateMemoryTypeInformation aligns each nonzero NumberOfPages up
  to its allocation granularity; CalculateTotalMemoryBinSizeNeeded
  (BinTop=NULL) then sums EFI_PAGES_TO_SIZE(NumberOfPages).
  Minimal = 0x10000 + that sum.
Only the 5 types hardcoded in BuildMemoryTypeInformationHob count.
"""
import re
import sys
from pathlib import Path

EXPECTED_MINIMAL = 0x1D2000
PAGE = 0x1000
MINIMUM_INITIAL = 0x10000
# Types emitted by BuildMemoryTypeInformationHob (PrePiHobLib/Hob.c:926-938)
BUILDER_TYPES = [
    "EfiACPIReclaimMemory",
    "EfiACPIMemoryNVS",
    "EfiReservedMemoryType",
    "EfiRuntimeServicesData",
    "EfiRuntimeServicesCode",
]
RUNTIME_GRAN_TYPES = {
    "EfiReservedMemoryType",
    "EfiACPIMemoryNVS",
    "EfiRuntimeServicesCode",
    "EfiRuntimeServicesData",
}
# Embedded snapshot fallback (SiliciumPkg.dsc.inc:45-49, FD10 == pristine)
SNAPSHOT = {
    "EfiACPIReclaimMemory": 0,
    "EfiACPIMemoryNVS": 0,
    "EfiReservedMemoryType": 0,
    "EfiRuntimeServicesData": 300,
    "EfiRuntimeServicesCode": 150,
}
SNAPSHOT_DEPRECATED_4K = True


def align_up(value, gran):
    return ((value + gran - 1) // gran) * gran


def parse_dsc_inc(path):
    text = Path(path).read_text(errors="replace")
    pages = {}
    for name, val in re.findall(
        r"PcdMemoryType(Efi\w+)\s*\|\s*(0x[0-9A-Fa-f]+|\d+)", text
    ):
        pages[name] = int(val, 0)
    deprecated_4k = "__DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY" in text
    return pages, deprecated_4k


def main():
    root = Path(__file__).resolve().parent.parent
    if len(sys.argv) > 1:
        candidates = [Path(sys.argv[1])]
        source = f"arg:{sys.argv[1]}"
    else:
        candidates = [
            root / "tmp/phase-fd10/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc",
            Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"),
        ]
        source = "embedded-snapshot"
    pages = None
    deprecated_4k = SNAPSHOT_DEPRECATED_4K
    for cand in candidates:
        if cand.is_file():
            pages, deprecated_4k = parse_dsc_inc(cand)
            source = str(cand)
            break
    if pages is None:
        pages = dict(SNAPSHOT)

    runtime_gran = PAGE if deprecated_4k else 0x10000
    default_gran = PAGE
    print(f"source={source}")
    print(f"runtime_granularity=0x{runtime_gran:x} deprecated_4k={deprecated_4k}")
    total = 0
    for typ in BUILDER_TYPES:
        raw = pages.get(typ, 0)
        gran = runtime_gran if typ in RUNTIME_GRAN_TYPES else default_gran
        aligned_pages = align_up(raw * PAGE, gran) // PAGE if raw else 0
        size = aligned_pages * PAGE
        total += size
        print(f"{typ:32s} raw_pages={raw:<5d} aligned_pages={aligned_pages:<5d} bytes=0x{size:x}")
    minimal = MINIMUM_INITIAL + total
    print(f"CalculateTotalMemoryBinSizeNeeded(NULL) = 0x{total:x}")
    print(f"MinimalMemorySizeNeeded = 0x{MINIMUM_INITIAL:x} + 0x{total:x} = 0x{minimal:x}")
    print(f"expected = 0x{EXPECTED_MINIMAL:x}")
    assert minimal == EXPECTED_MINIMAL, (
        f"FAIL: Minimal 0x{minimal:x} != expected 0x{EXPECTED_MINIMAL:x}"
    )
    avail = 0x9F5000 - 0x2F8D0
    print(f"available(0x9F5000-0x2F8D0) = 0x{avail:x}; Minimal < available: {minimal < avail}")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
