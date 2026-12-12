#!/usr/bin/env python3
"""test-hangsynth139.py — stdlib harness for acpi/HANGSYNTH139-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth139.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH139_AUDIT", ROOT/"acpi/HANGSYNTH139-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH138-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth139"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (DEVSESS33 / PITGATE30 / STOCKSESS33 as present; flash STOP unchanged","fold newest devsess/pitgate closure words","DEVSESS33 + PITGATE30 now present landed post-v138 snapshot",
 "DEVSESS33-FOLDED-V139-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded DEVSESS33 at v139","version folded DEVSESS33-at-v139",
 "DEVSESS33-AUDIT.md","test-devsess33.py","19296 B","155 lines","6757 B",
 "d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae82","size=389","mtime_ns=1797012606081462440","389B","67108864","1517568",
 "0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","DEVSESS33-FOLDED-V139-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","D139-01","DEVSESS32-carried",
 "count 4 `STALE`","count 5 `stale`","No `STALE` DEVSESS1 token to list",
 "PITGATE30-AUDIT.md","test-pitgate30.py","8782 B","177 lines","7672 B","Flash STOP unchanged:","PITGATE30-FOLDED-V139-CLOSURE-GATE-WORDS-FLASH-STOP-UNCHANGED","version folded PITGATE30 at v139","version folded PITGATE30-at-v139","D139-02","PITGATE30 now present landed post-v138 snapshot",
 "count 0 `STALE`","count 0 `stale`","nothing to quote verbatim as stale",
 "PITGATE29-AUDIT.md","test-pitgate29.py","8704 B","176 lines","PITGATE29-CARRIED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE29-carried","D134-01","a3078cf82f89862211c657b8a780f5773d711774","a3078cf",
 "STOCKSESS33-AUDIT.md","test-stocksess33.py","14610 B","188 lines","11186 B","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04","STOCKSESS33-FOLDED-V139-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded STOCKSESS33 at v139","version folded STOCKSESS33-at-v139","D139-03",
 "count 7 `STALE`","count 1 `stale`","No STALE token found",
 "STOCKSESS32-AUDIT.md","test-stocksess32.py","15777 B","209 lines","11572 B",
 "STALE: 0","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "count 9 `STALE`","50958440","5853721210","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
 "STOCKSESS32-carried","D136-01","D135-01",
 "DEVSESS32-AUDIT.md","test-devsess32.py","19237 B","7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","7d53cd4",
 "RELEASE164-AUDIT.md","test-release164.py","29170 B","15692 B","RELEASE164 effect","tmp/phase-release164",
 "RELEASE163-AUDIT.md","test-release163.py","27744 B","151 lines","15315 B","RELEASE163 effect","tmp/phase-release163",
 "50690 B","346 lines","14154 B","HANGSYNTH138-AUDIT.md","HANGSYNTH139-AUDIT.md","test-hangsynth138.py","test-hangsynth139.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 3","LIVE-RESIDUALS-V139: 4","LIVE-RESIDUALS-V138: 4","TREE-LEAVES: 14","no D138-01 row",
 "D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "measured-dump-governs","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","1488896","1533952","1542144","1564672",
 "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.","BOOT_bytes = parsed_int \u00d7 F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown \u2192 STOP all",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone \u2260 PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth139","logs/phase-hangsynth139-*.log","logs/phase-hangsynth139-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","\u2264 BOOT",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "| D138-01 |" in t: errs.append("BAD D138-01 row (v138 DELTA-ROWS 0 there)")
    if "DEVSESS33-ABSENT-at-v139" in t or "PITGATE30-present-§0-not-folded-v139" in t: errs.append("BAD stale absent/not-folded token at v139")
    if "RELEASE164-FOLDED" in t: errs.append("BAD release164 folded token at v139 (snapshot only)")
    if "RELEASE163-FOLDED" in t: errs.append("BAD release163 folded token at v139 (snapshot only)")
    for row in ("D139-01","D139-02","D139-03"):
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "3": errs.append("DELTA-ROWS != 3")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "SPEC-CURRENT" not in t or "d7cae828732e1e0595b637fa171eeadd80a7375a" not in t or "d7cae82" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v138 §5 verbatim")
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
    print(f"snapshot-or-absent: acpi/DEVSESS33-AUDIT.md {'PRESENT' if (ROOT/'acpi/DEVSESS33-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: DEVSESS33 logs count={len(list((ROOT/'logs').glob('phase-devsess33-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-devsess33').exists() else 'ABSENT'}")
    s33 = live("DEVSESS33-AUDIT.md", ["SPEC-CURRENT","d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae82","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","size=389","mtime_ns=1797012606081462440","389B","BOOT-SIZE-NOT-FOUND","67108864","1517568","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int \u00d7 F"])
    if s33 is not None:
        if s33.count("STALE") != 4: errs.append(f"live DEVSESS33 STALE count={s33.count('STALE')} want 4")
        if s33.count("stale") != 5: errs.append(f"live DEVSESS33 stale count={s33.count('stale')} want 5")
    s30 = live("PITGATE30-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","389B","measured-dump-governs","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","SPEC-CURRENT","7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int \u00d7 F"])
    if s30 is not None:
        if s30.count("STALE") != 0: errs.append(f"live PITGATE30 STALE count={s30.count('STALE')} want 0")
        if s30.count("stale") != 0: errs.append(f"live PITGATE30 stale count={s30.count('stale')} want 0")
    print(f"snapshot-or-absent: acpi/PITGATE30-AUDIT.md {'PRESENT' if (ROOT/'acpi/PITGATE30-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PITGATE30 logs count={len(list((ROOT/'logs').glob('phase-pitgate30-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate30').exists() else 'ABSENT'}")
    s33s = live("STOCKSESS33-AUDIT.md", ["SPEC-CURRENT","STALE: 0","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","\u2264 BOOT","1517568","50958440","5853721210","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","No STALE token found","nothing to quote verbatim as stale"])
    if s33s is not None:
        if s33s.count("STALE") != 7: errs.append(f"live STOCKSESS33 STALE count={s33s.count('STALE')} want 7")
        if s33s.count("stale") != 1: errs.append(f"live STOCKSESS33 stale count={s33s.count('stale')} want 1")
    print(f"snapshot-or-absent: acpi/STOCKSESS33-AUDIT.md {'PRESENT' if (ROOT/'acpi/STOCKSESS33-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: STOCKSESS33 logs count={len(list((ROOT/'logs').glob('phase-stocksess33-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stocksess33').exists() else 'ABSENT'}")
    s32d = live("DEVSESS32-AUDIT.md", ["SPEC-CURRENT","7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","7d53cd4","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","size=389","mtime_ns=1797012606081462440","389B","BOOT-SIZE-NOT-FOUND","67108864","1517568","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int \u00d7 F"])
    if s32d is not None:
        if s32d.count("STALE") != 4: errs.append(f"live DEVSESS32 STALE count={s32d.count('STALE')} want 4")
        if s32d.count("stale") != 5: errs.append(f"live DEVSESS32 stale count={s32d.count('stale')} want 5")
    s29 = live("PITGATE29-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","389B","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.","SPEC-CURRENT","a3078cf82f89862211c657b8a780f5773d711774","a3078cf","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int \u00d7 F"])
    if s29 is not None:
        if s29.count("STALE") != 0: errs.append(f"live PITGATE29 STALE count={s29.count('STALE')} want 0")
        if s29.count("stale") != 0: errs.append(f"live PITGATE29 stale count={s29.count('stale')} want 0")
    s32 = live("STOCKSESS32-AUDIT.md", ["SPEC-CURRENT","STALE: 0","a3078cf82f89862211c657b8a780f5773d711774","a3078cf","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","\u2264 BOOT","1517568","50958440","5853721210","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","No STALE token found","nothing to quote verbatim as stale"])
    if s32 is not None:
        if s32.count("STALE") != 9: errs.append(f"live STOCKSESS32 STALE count={s32.count('STALE')} want 9")
        if s32.count("stale") != 1: errs.append(f"live STOCKSESS32 stale count={s32.count('stale')} want 1")
    print(f"snapshot-or-absent: RELEASE164-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE164-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE164-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE164-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE164-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE164 logs count={len(list((ROOT/'logs').glob('phase-release164-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release164').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE163-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE163-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE163-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE163-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE163-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE163 logs count={len(list((ROOT/'logs').glob('phase-release163-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release163').exists() else 'ABSENT'}")
    for s in ["test-devsess33.py","test-pitgate30.py","test-stocksess33.py","test-devsess32.py","test-pitgate29.py","test-stocksess32.py","test-hangsynth138.py","test-release164.py","test-release163.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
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
        copy = SCRATCH/"HANGSYNTH139-AUDIT.md"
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
    print("PASS hangsynth139: chain PASS-L5, DEVSESS33+PITGATE30+STOCKSESS33 folded (DELTA-ROWS 3) closure words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
