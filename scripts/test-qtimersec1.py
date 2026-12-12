#!/usr/bin/env python3
"""QTIMERSEC1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read: PlatformSec.c lines 1-40 (:20/:26 QTIMER consumer in
DisableWatchDogTimer via QTimerRegion.Address + APSS_WDT_* offsets),
PlatformRegisters.h defines, hakios mpss.c:670/680 apcs bare literal,
QTNEIGH1 idx83/84/85 audit tokens. Hash spot before/after in-run.
--seed: scratch copy of PlatformSec.c in tmp/phase-qtimersec1/,
QTIMER->QTIMEx flip, must FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-qtimersec1"
SEC = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c")
SECREG = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h")
MPSS = Path("/home/signalss/a71/hakios/drivers/board/mpss.c")
QTNEIGH = ROOT / "QTNEIGH1-AUDIT.md"
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok

def lines_of(p):
    return Path(p).read_text(errors="ignore").splitlines()

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (SEC, SECREG, MPSS):
        if not p.exists():
            print(f"BLOCKED  absent {p}")
            return 2
    h0 = {p: sha(p) for p in (SEC, SECREG, MPSS)}
    for p in (SEC, SECREG, MPSS):
        print(f"HASH  {p.name} {h0[p]}")
    target = SEC
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-PlatformSec.c"
        seed.write_text(SEC.read_text(errors="ignore").replace("QTIMER", "QTIMEx"))
        target = seed
        print(f"SEED  scratch copy {seed} QTIMER->QTIMEx")
    sl = lines_of(target)
    # Task 1: PlatformSec.c 1-60 (EOF 40), QTIMER :20/:26 +-10 MATCH
    check("SEC EOF ==40 lines (no :41-60)", len(sl) == 40, str(len(sl)))
    check("SEC :7 PlatformSecLib include / :11 PlatformRegisters.h",
          "#include <Library/PlatformSecLib.h>" in sl[6] and '#include "PlatformRegisters.h"' in sl[10])
    check("SEC :13-14 DisableWatchDogTimer() definition",
          sl[12].strip() == "VOID" and sl[13].strip() == "DisableWatchDogTimer ()")
    check("SEC :17 EFI_MEMORY_REGION_DESCRIPTOR QTimerRegion",
          sl[16].strip() == "EFI_MEMORY_REGION_DESCRIPTOR QTimerRegion;", sl[16].strip())
    check("SEC :19 comment Locate QTIMER",
          sl[18].strip() == '// Locate "QTIMER" Memory Region', sl[18].strip())
    check("SEC :20 LocateMemoryRegionByName QTIMER &QTimerRegion",
          sl[19].strip() == 'Status = LocateMemoryRegionByName ("QTIMER", &QTimerRegion);', sl[19].strip())
    check("SEC QTIMER occ==2 (:19+:20 only)", sum("QTIMER" in l for l in sl) == 2)
    check("SEC :30-33 PlatformInitialize calls DisableWatchDogTimer()",
          sl[29].strip() == "PlatformInitialize ()" and "DisableWatchDogTimer ();" in sl[32])
    # Task 2: consuming function span :13-27, register tokens only APSS_WDT_*
    check("SEC :26 MmioWrite32 QTimerRegion.Address+APSS_WDT offsets 0x0",
          sl[25].strip() == "MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);", sl[25].strip())
    check("SEC :27 func end / span :13-27", sl[26].strip() == "}")
    sec_text = "\n".join(sl)
    check("SEC no frame/syscnt/CNT tokens (no frame-class names)",
          all(t not in sec_text.lower() for t in ("syscnt", "frame")) and "CNT" not in sec_text)
    check("SEC no bare 0x17C00000 literal (base via descriptor .Address only)",
          "0x17" not in sec_text and "17C00000" not in sec_text and "QTimerRegion.Address" in sec_text)
    rl = lines_of(SECREG)
    check("SECREG :7 APSS_WDT_OFFSET 0x10000",
          rl[6].strip() == "#define APSS_WDT_OFFSET                  0x10000", rl[6].strip())
    check("SECREG :12 APSS_WDT_ENABLE_OFFSET 0x8",
          rl[11].strip() == "#define APSS_WDT_ENABLE_OFFSET           0x8", rl[11].strip())
    check("arith QTIMER base+0x10000+0x8 == 0x17c10008 (idx85 WDT+8)",
          0x17C00000 + 0x10000 + 0x8 == 0x17C10008 and 0x17C10000 <= 0x17C10008 < 0x17C10000 + 0x1000)
    # Task 3: mpss.c :670/:680 bare literal, apcs token, no QTIMER token
    ml = lines_of(MPSS)
    check("MPSS :670 apcs bare literal 0x17c00000+0x1000",
          ml[669].strip() == 'static struct block apcs = { "apcs", 0x17c00000, 0x1000 };', ml[669].strip())
    check("MPSS :675-676 doorbell_ring defn",
          ml[674].strip() == "static void" and ml[675].strip() == "doorbell_ring(uint32_t signal)")
    check("MPSS :680 wr(apcs.base + 0xc, 1u<<...)",
          ml[679].strip() == "wr(apcs.base + 0xc, 1u << (signal == IPCC_GLINK ? 12 : 14));", ml[679].strip())
    mpss_text = "\n".join(ml)
    check("MPSS no QTIMER/QTimerRegion token (bare literal, apcs class)",
          "QTIMER" not in mpss_text and "QTimerRegion" not in mpss_text and '"apcs", 0x17c00000' in ml[669])
    # QTNEIGH1 context tokens (idx83/84/85, fields)
    qa = QTNEIGH.read_text(errors="ignore")
    check("QTNEIGH idx83 APSS_GIC500_GICR / idx84 QTIMER / idx85 APSS_WDT_TMR1 rows",
          "| idx83 | `APSS_GIC500_GICR`" in qa and "| idx84 | `QTIMER`" in qa and "| idx85 | `APSS_WDT_TMR1`" in qa)
    check("QTNEIGH fields (2, 1, 0x400, 11, 6) / idx84 0x17c00000",
          "(2, 1, 0x400, 11, 6)" in qa and "`0x17c00000`" in qa)
    # read-only hash spot: stable in-run, print after
    h1 = {p: sha(p) for p in (SEC, SECREG, MPSS)}
    for p in (SEC, SECREG, MPSS):
        print(f"HASH-AFTER  {p.name} {h1[p]}")
    check("hash spot stable in-run (read-only trees)", h0 == h1)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
