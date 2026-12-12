#!/usr/bin/env python3
"""test-hangsynth137.py — stdlib harness for acpi/HANGSYNTH137-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth137.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH137_AUDIT", ROOT/"acpi/HANGSYNTH137-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH136-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth137"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "PITGATE29-CARRIED-V137-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE29-carried-v137-no-new-fold","PITGATE29-FOLDED-V134-CLOSURE-WORDS-FLASH-STOP-UNCHANGED-CARRIED",
 "PITGATE29-AUDIT.md","test-pitgate29.py","8704 B","176 lines","7672 B","Flash STOP unchanged:",
 "size=389","mtime_ns=1797012606081462440","389B","SPEC-CURRENT","a3078cf82f89862211c657b8a780f5773d711774","a3078cf","67108864","1517568",
 "count 0 `STALE`","count 0 `stale`","nothing to quote verbatim as stale",
 "PITGATE30-AUDIT.md","test-pitgate30.py","PITGATE30 ABSENT","PITGATE29-carried if PITGATE30 absent","version folded PITGATE29 at v137","PITGATE29-carried","no D137-01 row","D134-01","PITGATE28",
 "STOCKSESS32-AUDIT.md","test-stocksess32.py","15777 B","209 lines","11572 B",
 "STALE: 0","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "count 9 `STALE`","count 1 `stale`","No STALE token found",
 "50958440","5853721210","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
 "STOCKSESS32-FOLDED-V136-CLOSURE-WORDS-FLASH-STOP-UNCHANGED-CARRIED","STOCKSESS33 ABSENT","STOCKSESS32-carried",
 "DEVSESS32-AUDIT.md","test-devsess32.py","19237 B","155 lines","6757 B","7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","7d53cd4",
 "0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","DEVSESS32-FOLDED-V135-CLOSURE-WORDS-FLASH-STOP-UNCHANGED-CARRIED","D135-01","DEVSESS32-carried",
 "RELEASE161-AUDIT.md","test-release161.py","30462 B","161 lines","15980 B","RELEASE161 effect","tmp/phase-release161",
 "RELEASE160-AUDIT.md","test-release160.py","28028 B","154 lines","15318 B","RELEASE160 effect","tmp/phase-release160",
 "45213 B","327 lines","12140 B","HANGSYNTH136-AUDIT.md","HANGSYNTH137-AUDIT.md","test-hangsynth136.py","test-hangsynth137.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 0","LIVE-RESIDUALS-V137: 4","LIVE-RESIDUALS-V136: 4","TREE-LEAVES: 14",
 "D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","1488896","1533952","1542144","1564672",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown → STOP all",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth137","logs/phase-hangsynth137-*.log","logs/phase-hangsynth137-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","≤ BOOT",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "PITGATE30-FOLDED" in t: errs.append("BAD pitgate30 folded token at v137 (absent)")
    if "PITGATE29-FOLDED-V137" in t: errs.append("BAD pitgate29 folded-v137 token (carried-no-new-fold)")
    if "STOCKSESS32-FOLDED-V137" in t: errs.append("BAD stocksess32 folded-v137 token (carried)")
    if "RELEASE161-FOLDED" in t: errs.append("BAD release161 folded token at v137 (snapshot only)")
    if "RELEASE160-FOLDED" in t: errs.append("BAD release160 folded token at v137 (snapshot only)")
    if "PITGATE29-CARRIED-V137" not in t: errs.append("BAD pitgate29 carried token missing at v137")
    if "| D137-01 |" in t: errs.append("BAD D137-01 row (v137 DELTA-ROWS 0, PITGATE29-carried)")
    for row in ("D136-01","D135-01"):
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "0": errs.append("DELTA-ROWS != 0")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "SPEC-CURRENT" not in t or "a3078cf82f89862211c657b8a780f5773d711774" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v136 §5 verbatim")
    seg = t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN") < 4: errs.append("obsolete rows <4")
    def live(name, toks, required=True):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT")
            if required: errs.append(f"live absent: {name}")
            return None
        s = p.read_text(encoding="utf-8", errors="replace"); print(f"present: {name} {p.stat().st_size} B")
        for tok in toks:
            if tok not in s: errs.append(f"live {name} missing: {tok}")
        return s
    s29 = live("PITGATE29-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","389B","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash.","SPEC-CURRENT","a3078cf82f89862211c657b8a780f5773d711774","a3078cf","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int × F"])
    if s29 is not None:
        if s29.count("STALE") != 0: errs.append(f"live PITGATE29 STALE count={s29.count('STALE')} want 0")
        if s29.count("stale") != 0: errs.append(f"live PITGATE29 stale count={s29.count('stale')} want 0")
    print(f"snapshot-or-absent: PITGATE30-AUDIT.md {'PRESENT '+str((ROOT/'PITGATE30-AUDIT.md').stat().st_size)+' B' if (ROOT/'PITGATE30-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/PITGATE30-AUDIT.md {'PRESENT' if (ROOT/'acpi/PITGATE30-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PITGATE30 logs count={len(list((ROOT/'logs').glob('phase-pitgate30-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate30').exists() else 'ABSENT'}")
    s32 = live("STOCKSESS32-AUDIT.md", ["SPEC-CURRENT","STALE: 0","a3078cf82f89862211c657b8a780f5773d711774","a3078cf","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","≤ BOOT","1517568","50958440","5853721210","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","No STALE token found","nothing to quote verbatim as stale"])
    if s32 is not None:
        if s32.count("STALE") != 9: errs.append(f"live STOCKSESS32 STALE count={s32.count('STALE')} want 9")
        if s32.count("stale") != 1: errs.append(f"live STOCKSESS32 stale count={s32.count('stale')} want 1")
    live("DEVSESS32-AUDIT.md", ["SPEC-CURRENT","7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","7d53cd4","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","size=389","mtime_ns=1797012606081462440","389B","BOOT-SIZE-NOT-FOUND","67108864","1517568","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int × F"])
    print(f"snapshot-or-absent: RELEASE161-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE161-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE161-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE161-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE161-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE161 logs count={len(list((ROOT/'logs').glob('phase-release161-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release161').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE160-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE160-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE160-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE160-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE160-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE160 logs count={len(list((ROOT/'logs').glob('phase-release160-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release160').exists() else 'ABSENT'}")
    for s in ["test-pitgate29.py","test-stocksess32.py","test-devsess32.py","test-hangsynth136.py","test-release161.py","test-release160.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    p = ROOT/"scripts/test-pitgate30.py"
    print(f"harness test-pitgate30.py: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent)")
    dump = ROOT/"tmp/phase-flash-pit.txt"
    if dump.exists() and dump.stat().st_size <= 10000000:
        ds = dump.read_text(encoding="utf-8", errors="replace")
        print(f"dump: {dump.stat().st_size} B Entry#={ds.count('Entry #')}")
        if dump.stat().st_size != 389: errs.append(f"dump size={dump.stat().st_size} want 389")
        if ds.count("Entry #") != 0: errs.append("dump Entry # nonzero")
    return errs

def main():
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        copy = SCRATCH/"HANGSYNTH137-AUDIT.md"
        copy.write_text(AUDIT.read_text(encoding="utf-8").replace("PASS-L5","PASS-L9"), encoding="utf-8")
        errs = validate(copy)
        after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        shutil.rmtree(SCRATCH, ignore_errors=True)
        if before != after: print("FAIL production audit mutated"); return 1
        if errs:
            print(f"SEED FAIL rc1 as expected: seeded copy FAIL ({len(errs)} errs); first: {errs[0]}"); return 1
        print("SEED BAD: seeded copy unexpectedly passed"); return 1
    errs = validate(AUDIT)
    if errs:
        print("FAIL"); [print(" -", e) for e in errs]; return 1
    print("PASS hangsynth137: chain PASS-L5, PITGATE29-carried no-new-fold (PITGATE30 ABSENT, DELTA-ROWS 0) closure/gate words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
