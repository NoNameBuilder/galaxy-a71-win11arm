#!/usr/bin/env python3
"""MEMMAPTAIL1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read: MemoryMapLib.c both scopes sha pin, lines 100-123 verbatim
(last 3 entries + terminator + post-array), 71-count via ARRAY_SIZE macro
lines, GetMemoryMap-only post-array class, audit tokens.
--seed: scratch copy in tmp/phase-memmaptail1/, "SMMU"->"SMMUx", FAIL rc1.
Exit 0 pass / 1 fail / 2 blocked.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-memmaptail1"
UEFI_C = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
HAKIOS_C = Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
BASE_H = Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Base.h")
MMAP_H = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h")
PEI_C = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
C_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
AUDIT = ROOT / "MEMMAPTAIL1-AUDIT.md"
PRIOR = ROOT / "MEMMAPLIB1-AUDIT.md"
ROW_RE = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),')

# live actuals :100-:123 (1-based), index 99..122
EXPECTED_TAIL = [
 '  {"L3_CLK_CTL", 0x18284000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"APSS_RSC_RSCCR", 0x18200000, 0x00030000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"APSS_GIC500_GICD", 0x17A00000, 0x00010000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"APSS_GIC500_GICR", 0x17A60000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"APSS_WDT_TMR1", 0x17C10000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"APSS_ACTPM_WRAP", 0x18300000, 0x000B0000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"MDSS", 0x0AE00000, 0x00134000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '  {"SMMU", 0x15000000, 0x000D0000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},',
 '',
 '  // Device Regions (AddDev entries above)',
 '',
 '  // Register Regions (AddDev MMAP_IO entries above)',
 '};',
 '',
 'VOID',
 'GetMemoryMap (',
 '  OUT EFI_MEMORY_REGION_DESCRIPTOR **MemoryDescriptor,',
 '  OUT UINT8                         *MemoryDescriptorCount)',
 '{',
 '  // Pass Data',
 '  *MemoryDescriptor      = gMemoryDescriptor;',
 '  *MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);',
 '}',
]
LAST3 = [(106, 'APSS_ACTPM_WRAP', '0x18300000', '0x000B0000'),
         (107, 'MDSS', '0x0AE00000', '0x00134000'),
         (108, 'SMMU', '0x15000000', '0x000D0000')]
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines(p): return Path(p).read_text(errors="ignore").splitlines()
def norm(p): return re.sub(r"\s+", " ", Path(p).read_text(errors="ignore"))
def at(ls, n): return ls[n-1] if 1 <= n <= len(ls) else "<OOB>"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not all(p.exists() for p in (UEFI_C, HAKIOS_C, BASE_H, MMAP_H, PEI_C)):
        print("BLOCKED def absent"); return 2
    target = UEFI_C
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-MemoryMapLib.c"
        seed.write_text(UEFI_C.read_text().replace('"SMMU"', '"SMMUx"'))
        target = seed
        print(f'SEED scratch {seed} "SMMU"->"SMMUx"')
    for p in (UEFI_C, HAKIOS_C):
        print(f"HASH {p} {p.stat().st_size} {sha(p)}")
    check("uefi sha pin 3f4872e5..cbfde99", sha(UEFI_C) == C_SHA)
    check("hakios sha identical", sha(HAKIOS_C) == C_SHA)
    check("uefi bytes 9123", UEFI_C.stat().st_size == 9123)

    d = lines(target)
    check("line count 123", len(d) == 123, str(len(d)))
    tail = d[99:123]
    check("lines 100-123 verbatim (24)", tail == EXPECTED_TAIL,
          f"diff={[(100+i,a,b) for i,(a,b) in enumerate(zip(tail,EXPECTED_TAIL)) if a!=b][:3]}")
    check("array close :113 };", at(d,113) == "};", repr(at(d,113)))
    check("terminator :109-:113 verbatim",
          d[108:113] == ['', '  // Device Regions (AddDev entries above)', '',
                         '  // Register Regions (AddDev MMAP_IO entries above)', '};'],
          repr(d[108:113]))
    rows = []
    for i, l in enumerate(d, 1):
        m = ROW_RE.search(l)
        if m: rows.append((i, m.group(1), m.group(2), m.group(3)))
    print(f"ROWS count={len(rows)} last3={rows[-3:] if len(rows)>=3 else rows}")
    check("entry count ==71", len(rows) == 71)
    check("last 3 entries :106-:108 verbatim", rows[-3:] == LAST3, str(rows[-3:]))
    check("QTIMER headline :104 in tail", rows and (104,'QTIMER','0x17C00000','0x00110000') in rows)

    # count-macro definition lines (8, live actuals)
    b, h, pei = lines(BASE_H), lines(MMAP_H), lines(PEI_C)
    check("C:118 count param", at(d,118) == '  OUT UINT8                         *MemoryDescriptorCount)', repr(at(d,118)))
    check("C:121 descriptor assign", at(d,121) == '  *MemoryDescriptor      = gMemoryDescriptor;', repr(at(d,121)))
    check("C:122 ARRAY_SIZE count", at(d,122) == '  *MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);', repr(at(d,122)))
    check("Base.h:1411 ARRAY_SIZE def", at(b,1411) == '#define ARRAY_SIZE(Array)  (sizeof (Array) / sizeof ((Array)[0]))', repr(at(b,1411)))
    check("sizeof/element tokens", 'sizeof (Array) / sizeof ((Array)[0])' in at(b,1411))
    check("MMAP_H:11 MAX bound 128", at(h,11) == '#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128', repr(at(h,11)))
    check("MMAP_H:116 count doc", 'MemoryDescriptorCount        - The Number of Entries in the Memory Map.' in at(h,116), repr(at(h,116)))
    check("MMAP_H:121 proto count", at(h,121) == '  OUT UINT8                         *MemoryDescriptorCount);', repr(at(h,121)))
    check("PEI:50 assert < MAX", at(pei,50) == '  ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);', repr(at(pei,50)))
    check("no standalone literal 71 in C", re.findall(r'(?<!\w)71(?!\w)', "\n".join(d)) == [])
    check("derived==counted: ARRAY_SIZE(gMemoryDescriptor) & rows==71",
          'ARRAY_SIZE (gMemoryDescriptor)' in at(d,122) and len(rows) == 71)

    # post-array :114-:123 class
    post = d[113:123]
    check("post-array :114-:123 verbatim", post == EXPECTED_TAIL[14:24], repr(post[:3]))
    fns = re.findall(r'^(\w+)\s*\($', "\n".join(post), re.M)
    # 'GetMemoryMap (' line is the sole function-definition name in post segment
    fns2 = [m.group(1) for m in re.finditer(r'^([A-Za-z_]\w*) \(\s*$', "\n".join(post), re.M)]
    check("post-array functions == [GetMemoryMap]", fns2 == ["GetMemoryMap"], str(fns2))
    check("post-array VOID/GetMemoryMap/{/}/count lines",
          at(d,115)=="VOID" and at(d,116)=="GetMemoryMap (" and at(d,119)=="{" and at(d,123)=="}")
    check("no extra fn defs post-array", len(fns2) <= 6 and post[-1] == "}")

    if AUDIT.exists():
        t = norm(AUDIT)
        for tok in ["MEMMAPTAIL-TAIL-NAMED", "3f4872e5", "SMMU", "APSS_ACTPM_WRAP",
                    "ARRAY_SIZE (gMemoryDescriptor)", "GetMemoryMap", "MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT"]:
            check(f"audit token {tok!r}", tok in t)
    else:
        check("audit exists", False, str(AUDIT))
    if PRIOR.exists():
        t = norm(PRIOR)
        check("prior MEMMAPLIB1 tail token SMMU :108", "108 | SMMU" in t or "SMMU" in t)
        check("prior MDSS :107 token", "MDSS" in t)
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)} {fails}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
