#!/usr/bin/env python3
"""QTIMERUSE1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-grep: a71 MemoryMapLib.c QTIMER/APSS_WDT lines (pre-D4 pin),
D4 patch -/+ lines, FD18DESC1 idx84/overlap tokens, consumer files
(PlatformSec.c, PlatformRegisters.h, hakios mpss.c), scoped QTIMER
tree counts (hakios/uefi/feed walk, text exts, pruned), arithmetic.
--seed: scratch copy of def file, QTIMER->QTIMEx flip, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-qtimeruse1"
DEF = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
DEF_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
PATCH = ROOT / "patches/silicbug1-d4-qtimer-skipdebug.patch"
FD18AUDIT = ROOT / "FD18DESC1-AUDIT.md"
SILIC3 = ROOT / "SILICBUG3-AUDIT.md"
SEC = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c")
SECREG = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h")
MPSS = Path("/home/signalss/a71/hakios/drivers/board/mpss.c")
SCOPES = [("/home/signalss/a71/hakios", "hakios"),
          ("/home/signalss/a71/uefi", "uefi"),
          ("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c", "feed")]
EXT = {".c", ".h", ".dsc", ".dec", ".inf", ".dts", ".py", ".md", ".txt"}
PRUNE = {".git", "Build", "build", "out", "__pycache__", ".tox"}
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

def walk_qtimer(root):
    files = hits = occ = 0
    hitpaths = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in PRUNE]
        for f in fn:
            if os.path.splitext(f)[1] not in EXT:
                continue
            p = os.path.join(dp, f)
            try:
                if os.path.getsize(p) > 3000000:
                    continue
                data = open(p, errors="ignore").read()
            except OSError:
                continue
            files += 1
            c = data.count("QTIMER")
            if c:
                hits += 1; occ += c; hitpaths.append(p)
    return files, hits, occ, hitpaths

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    target = DEF
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-MemoryMapLib.c"
        seed.write_text(DEF.read_text().replace('"QTIMER"', '"QTIMEx"'))
        target = seed
        print(f"SEED  scratch copy {seed} QTIMER->QTIMEx")
    if not DEF.exists():
        print("BLOCKED  def file absent"); return 2
    print(f"HASH  a71 MemoryMapLib.c {sha(DEF)}")
    print(f"HASH  PlatformSec.c {sha(SEC)}")
    print(f"HASH  mpss.c {sha(MPSS)}")
    dl = lines_of(target)
    check("def sha pristine (live tree, pre-D4)", sha(DEF) == DEF_SHA, sha(DEF)[:16])
    check("def :104 QTIMER 0x17C00000+0x00110000",
          dl[103] == '  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},', dl[103].strip())
    check("def :105 APSS_WDT_TMR1 0x17C10000+0x1000",
          dl[104].strip().startswith('{"APSS_WDT_TMR1", 0x17C10000, 0x00001000,'), dl[104].strip()[:60])
    check("def QTIMER count==1 in a71 file", sum("QTIMER" in l for l in dl) == 1)
    check("def :103 prev APSS_GIC500_GICR 0x17A60000", "APSS_GIC500_GICR" in dl[102] and "0x17A60000" in dl[102])
    # patch
    pl = lines_of(PATCH)
    check("patch :1 D4 QTIMER header", "D4" in pl[0] and "QTIMER" in pl[0])
    check("patch :4 len 0x00110000->0x00100000 + (= 0x17C10000-0x17C00000",
          "0x00110000 -> 0x00100000" in pl[3] and "0x17C10000-0x17C00000" in pl[3])
    check("patch -line QTIMER 0x00110000", pl[23].startswith('-  {"QTIMER", 0x17C00000, 0x00110000,'))
    check("patch +line QTIMER 0x00100000", pl[24].startswith('+  {"QTIMER", 0x17C00000, 0x00100000,'))
    check("SILICBUG3 :104/:105 arithmetic token", "`= 0x17C10000 - 0x17C00000`" in SILIC3.read_text(errors="ignore"))
    # FD18 audit
    fa = FD18AUDIT.read_text(errors="ignore")
    check("FD18DESC idx84 QTIMER 0x17c00000+0x100000 row", "`QTIMER` `0x17c00000+0x100000`" in fa)
    check("FD18DESC overlap APSS_WDT_TMR1 at 0x17c10000 + 0xf0000",
          "APSS_WDT_TMR1 at `0x17c10000`" in fa and "`0xf0000`" in fa)
    print(f"GAPCHECK idx83/idx85 rows in FD18DESC1: {'| 83 |' in fa}/{ '| 85 |' in fa} (absent expected)")
    # arithmetic (live numbers)
    check("arith WDTstart-QTIMERbase == 0x10000", 0x17C10000 - 0x17C00000 == 0x10000, hex(0x17C10000-0x17C00000))
    check("arith claimed 0x100000 != 0x17C10000-0x17C00000 (gap)", 0x100000 != 0x17C10000 - 0x17C00000)
    check("arith FD18 QTIMER end == 0x17d00000", 0x17C00000 + 0x100000 == 0x17D00000)
    check("arith FD18 excess over WDT start == 0xf0000", (0x17C00000+0x100000) - 0x17C10000 == 0xF0000)
    check("arith FD17 excess over WDT start == 0x100000", (0x17C00000+0x110000) - 0x17C10000 == 0x100000)
    check("arith WDT end 0x17c11000 != old QTIMER end 0x17d10000 (gap)", 0x17C10000+0x1000 != 0x17C00000+0x110000)
    # consumers (named files)
    sl = lines_of(SEC)
    check("consumer PlatformSec.c:20 LocateMemoryRegionByName QTIMER",
          'LocateMemoryRegionByName ("QTIMER", &QTimerRegion)' in sl[19], sl[19].strip())
    check("consumer PlatformSec.c:26 MmioWrite32 QTimerRegion.Address+offsets",
          "MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0)" in sl[25], sl[25].strip())
    rl = lines_of(SECREG)
    check("consumer PlatformRegisters.h APSS_WDT_OFFSET 0x10000 / ENABLE 0x8",
          "APSS_WDT_OFFSET                  0x10000" in rl[6] and "APSS_WDT_ENABLE_OFFSET           0x8" in rl[11])
    ml = lines_of(MPSS)
    check("consumer hakios mpss.c:670 apcs 0x17c00000+0x1000",
          'static struct block apcs = { "apcs", 0x17c00000, 0x1000 };' in ml[669], ml[669].strip())
    check("consumer hakios mpss.c:680 wr(apcs.base + 0xc", "wr(apcs.base + 0xc" in ml[679], ml[679].strip())
    # scoped tree counts
    for root, name in SCOPES:
        if not os.path.isdir(root):
            check(f"scope {name} present", False, root); continue
        files, hits, occ, hp = walk_qtimer(root)
        print(f"WALK {name} files={files} hitfiles={hits} QTIMERocc={occ}")
        for h in hp:
            if name != "uefi":
                print(f"  hit {h}")
        if name == "hakios":
            check("walk hakios QTIMER files=1 occ=1 (vendored a71 copy)", hits == 1 and occ == 1, hp[0] if hp else "")
        elif name == "uefi":
            check("walk uefi QTIMER hitfiles=33 occ=34", hits == 33 and occ == 34, f"{hits}/{occ}")
            check("walk uefi a71 def among hits", any("Samsung/a71Pkg" in h for h in hp))
            check("walk uefi PlatformSec.c among hits", any("PlatformSec.c" in h for h in hp))
        elif name == "feed":
            check("walk feed QTIMER 0/0", hits == 0 and occ == 0, f"{hits}/{occ}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
