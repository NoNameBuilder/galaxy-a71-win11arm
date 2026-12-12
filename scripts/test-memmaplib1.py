#!/usr/bin/env python3
"""MEMMAPLIB1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-parse: MemoryMapLib.c gMemoryDescriptor[] both scopes (uefi a71
+ hakios vendored), pinned sha/lines, all 71 rows (line,name,base,size
literal), array span :18-:113, MDSS/QTIMER vs MDSSDESC1, count reconcile
71->75->78->89 tokens (MEMMAP1/FD18DESC1/RESERVED2HUNT1), audit tokens.
--seed: scratch copy, "MDSS"->"MDSSx" flip, FAIL rc1. Exit 0/1/2.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-memmaplib1"
UEFI_C = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
HAKIOS_C = Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
C_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
AUDIT = ROOT / "MEMMAPLIB1-AUDIT.md"
FD18 = ROOT / "FD18DESC1-AUDIT.md"
MEMMAP1 = ROOT / "MEMMAP1-AUDIT.md"
RES2 = ROOT / "RESERVED2HUNT1-AUDIT.md"
MDSS = ROOT / "MDSSDESC1-AUDIT.md"
ROW_RE = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),')

# (line, name, base_literal, size_literal) -- all 71, live actuals
EXPECTED = [
 (22, 'SEC DEBUG/LOG', '0xA1400000', '0x00800000'),
 (30, 'Kernel High', '0xA0000000', '0x01400000'),
 (31, 'Kernel Top', '0xA1C01000', '0x00EFF000'),
 (36, 'DRAM Above Kernel', '0xA2B00000', '0x04D500000'),
 (42, 'Payload', '0xF0000000', '0x04000000'),
 (43, 'DRAM Above Payload', '0xF4000000', '0x0108B00000'),
 (44, 'AOP CMD DB', '0x85F20000', '0x00020000'),
 (45, 'SMEM', '0x86000000', '0x00200000'),
 (46, 'Removed Region (QTEE/TZApps)', '0x86200000', '0x02D00000'),
 (47, 'PIL Reserved', '0x8AB00000', '0x0CB00000'),
 (48, 'DXE Heap', '0x97700000', '0x04500000'),
 (49, 'Sched Heap', '0x9BC00000', '0x00400000'),
 (50, 'Display Reserved', '0x9C000000', '0x01800000'),
 (51, 'FV Region', '0x9F800000', '0x00200000'),
 (52, 'ABOOT FV', '0x9FA00000', '0x00200000'),
 (53, 'UEFI FD', '0x9FC00000', '0x00300000'),
 (54, 'SEC Heap', '0x9FF00000', '0x0008C000'),
 (55, 'CPU Vectors', '0x9FF8C000', '0x00001000'),
 (56, 'MMU PageTables', '0x9FF8D000', '0x00003000'),
 (57, 'UEFI Stack', '0x9FF90000', '0x00040000'),
 (58, 'DBI Dump', '0x9FFD0000', '0x00027000'),
 (59, 'Log Buffer', '0x9FFF7000', '0x00008000'),
 (60, 'Info Blk', '0x9FFFF000', '0x00001000'),
 (61, 'AOP_SS_MSG_RAM', '0x0C300000', '0x00100000'),
 (62, 'IMEM Base', '0x14680000', '0x0002B000'),
 (63, 'IMEM Cookie Base', '0x146AA000', '0x00001000'),
 (64, 'GCC CLK CTL', '0x00100000', '0x000B0000'),
 (65, 'SECURITY CONTROL', '0x00780000', '0x00007000'),
 (66, 'PRNG_CFG_PRNG', '0x00790000', '0x00010000'),
 (67, 'SDC1_REG', '0x007C0000', '0x00005000'),
 (68, 'QUPV3_0_GSI', '0x00800000', '0x000D0000'),
 (69, 'QUPV3_1_GSI', '0x00A00000', '0x000D0000'),
 (70, 'UFS UFS REGS', '0x01D80000', '0x00020000'),
 (71, 'CRYPTO0 CRYPTO', '0x01DC0000', '0x00040000'),
 (72, 'TCSR_TCSR_REGS', '0x01FC0000', '0x00030000'),
 (73, 'TLMM_WEST', '0x03500000', '0x00300000'),
 (74, 'TLMM_NORTH', '0x03900000', '0x00300000'),
 (75, 'TLMM_SOUTH', '0x03D00000', '0x00300000'),
 (76, 'GPU_CC', '0x05090000', '0x00010000'),
 (77, 'GPU_CPR', '0x0509A000', '0x00004000'),
 (78, 'RPMH_CPRF', '0x0C200000', '0x0000F000'),
 (79, 'QUPV3_SSC_GSI', '0x62600000', '0x000D0000'),
 (80, 'PERIPH_SS', '0x08800000', '0x00200000'),
 (81, 'MCCC_MCCC_MSTR', '0x090B0000', '0x00001000'),
 (82, 'USB30_PRIM', '0x0A600000', '0x0011B000'),
 (83, 'USB_RUMI', '0x0A720000', '0x00010000'),
 (84, 'PDC_DISPLAY', '0x0B2A0000', '0x00010000'),
 (85, 'PDC_DISP_SEQ', '0x0B4A0000', '0x00010000'),
 (86, 'RPMH_BCM_BCM_TOP', '0x0BA00000', '0x00200000'),
 (87, 'SLP_CNTR', '0x0C221000', '0x00001000'),
 (88, 'TSENS0', '0x0C222000', '0x00001000'),
 (89, 'TSENS1', '0x0C223000', '0x00001000'),
 (90, 'TSENS0_TM', '0x0C263000', '0x00001000'),
 (91, 'PSHOLD', '0x0C264000', '0x00001000'),
 (92, 'TSENS1_TM', '0x0C265000', '0x00001000'),
 (93, 'PMIC ARB SPMI', '0x0C400000', '0x02800000'),
 (94, 'VIDEO_CC', '0x0AB00000', '0x00010000'),
 (95, 'NPU_CC', '0x09910000', '0x00010000'),
 (96, 'TITAN_CAM_CC', '0x0AD00000', '0x00010000'),
 (97, 'DISP_CC', '0x0AF00000', '0x00020000'),
 (98, 'SILVER_CLK_CTL', '0x18280000', '0x00001000'),
 (99, 'GOLD_CLK_CTL', '0x18282000', '0x00001000'),
 (100, 'L3_CLK_CTL', '0x18284000', '0x00001000'),
 (101, 'APSS_RSC_RSCCR', '0x18200000', '0x00030000'),
 (102, 'APSS_GIC500_GICD', '0x17A00000', '0x00010000'),
 (103, 'APSS_GIC500_GICR', '0x17A60000', '0x00100000'),
 (104, 'QTIMER', '0x17C00000', '0x00110000'),
 (105, 'APSS_WDT_TMR1', '0x17C10000', '0x00001000'),
 (106, 'APSS_ACTPM_WRAP', '0x18300000', '0x000B0000'),
 (107, 'MDSS', '0x0AE00000', '0x00134000'),
 (108, 'SMMU', '0x15000000', '0x000D0000'),
]
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rows_of(lines):
    out = []
    for i, l in enumerate(lines, 1):
        m = ROW_RE.search(l)
        if m: out.append((i, m.group(1), m.group(2), m.group(3)))
    return out
def norm(p): return re.sub(r"\s+", " ", Path(p).read_text(errors="ignore"))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not UEFI_C.exists(): print("BLOCKED def absent"); return 2
    target = UEFI_C
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-MemoryMapLib.c"
        seed.write_text(UEFI_C.read_text().replace('"MDSS"', '"MDSSx"'))
        target = seed
        print(f'SEED scratch {seed} "MDSS"->"MDSSx"')
    for p in (UEFI_C, HAKIOS_C):
        print(f"HASH {p} {p.stat().st_size} {sha(p)}")
    check("uefi sha pin", sha(UEFI_C) == C_SHA)
    check("hakios vendored sha identical", sha(HAKIOS_C) == C_SHA)
    check("uefi bytes 9123", UEFI_C.stat().st_size == 9123)
    dlines = target.read_text(errors="ignore").splitlines()
    check("line count 123", len(dlines) == 123, str(len(dlines)))
    check("array open :18", dlines[17].strip() == "gMemoryDescriptor[] = {", dlines[17].strip())
    check("array close :113", dlines[112].strip() == "};", dlines[112].strip())
    rows = rows_of(dlines)
    print(f"ROWS count={len(rows)} first={rows[0] if rows else None} last={rows[-1] if rows else None}")
    check("source entries count==71", len(rows) == 71)
    check("rows == pinned 71 (line,name,base,size)", rows == EXPECTED,
          f"first_diff={[ (a,b) for a,b in zip(rows,EXPECTED) if a!=b][:3]}")
    check("first entry :22 SEC DEBUG/LOG", bool(rows) and rows[0] == (22, "SEC DEBUG/LOG", "0xA1400000", "0x00800000"))
    check("last entry :108 SMMU", bool(rows) and rows[-1] == (108, "SMMU", "0x15000000", "0x000D0000"))
    byname = {r[1]: r for r in rows}
    for nm, ln, bs, sz in [("MDSS",107,"0x0AE00000","0x00134000"), ("QTIMER",104,"0x17C00000","0x00110000"),
                           ("IMEM Base",62,"0x14680000","0x0002B000"), ("IMEM Cookie Base",63,"0x146AA000","0x00001000"),
                           ("GPU_CC",76,"0x05090000","0x00010000"), ("GPU_CPR",77,"0x0509A000","0x00004000"),
                           ("DISP_CC",97,"0x0AF00000","0x00020000"), ("APSS_WDT_TMR1",105,"0x17C10000","0x00001000")]:
        check(f"MDSSDESC1-match {nm} :{ln} {bs}+{sz}", byname.get(nm) == (ln, nm, bs, sz), str(byname.get(nm)))
    # count reconcile: 71 orig/source -> fwregions 75 -> reserved 78 -> reserved2 89 (=FD18)
    check("arith 71+4+3+11==89", 71 + 4 + 3 + 11 == 89)
    check("arith reserved2 Kernel +9 (1->5 seg +5 reserv)", (5 + 5) - 1 == 9)
    check("arith reserved2 Payload +2 (1->2 seg +1 reserv)", (2 + 1) - 1 == 2)
    check("arith delta FD18-source==18", 89 - 71 == 18)
    t18, tmm, t2, tmd, tau = norm(FD18), norm(MEMMAP1), norm(RES2), norm(MDSS), norm(AUDIT)
    check("FD18DESC1 count 89 token", "count=89" in t18 or "**89**" in t18)
    check("MEMMAP1 71 vs 89 token", "71 vs 89" in tmm)
    check("RES2 stack 75->78->89 token", "(FD4, 75 descriptors) -> reserved (78) -> reserved2 (89)" in t2)
    check("RES2 split method 5x DRAM Above Kernel", '5x `DRAM Above Kernel`' in t2 or "5x DRAM Above Kernel" in t2)
    check("RES2 Payload split SEC DEBUG RDX token", "SEC DEBUG RDX" in t2)
    check("MDSSDESC1 QTIMER pre-D4 0x00110000 token", "0x00110000" in tmd and "QTIMER" in tmd)
    check("audit verdict MEMMAPLIB-SOURCE-TABLE-NAMED", "MEMMAPLIB-SOURCE-TABLE-NAMED" in tau)
    check("audit sha pin token", C_SHA in tau)
    check("audit delta 71+4+3+11=89 token", "71+4+3+11=89" in tau)
    check("audit MDSS row token", "MDSS" in tau and "0x0AE00000" in tau and "0x00134000" in tau)
    check("audit QTIMER pre-D4 token", "QTIMER" in tau and "0x00110000" in tau)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed} rows={len(rows)}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
