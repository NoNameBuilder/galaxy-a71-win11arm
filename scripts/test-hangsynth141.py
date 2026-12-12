#!/usr/bin/env python3
"""test-hangsynth141.py — stdlib harness for acpi/HANGSYNTH141-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth141.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH141_AUDIT", ROOT/"acpi/HANGSYNTH141-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH140-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth141"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKSESS34 / PITGATE31 as present; flash STOP unchanged","fold newest stocksess/pitgate closure words",
 "STOCKSESS34-FOLDED-V141-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded STOCKSESS34 at v141","version folded STOCKSESS34-at-v141",
 "STOCKSESS34-AUDIT.md","test-stocksess34.py","14860 B","192 lines","12171 B","D141-01","STOCKSESS33-carried",
 "49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba0","STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines",
 "SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","DL_CP_CSC_DXB1_COUNT=0","\u2264 BOOT","1517568","50958440","5853721210",
 "1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04","count 7 `STALE`","count 1 `stale`","No STALE token found","nothing to quote verbatim as stale",
 "PITGATE31-AUDIT.md","test-pitgate31.py","8761 B","177 lines","7735 B","PITGATE31-FOLDED-V141-CLOSURE-GATE-WORDS-FLASH-STOP-UNCHANGED","version folded PITGATE31 at v141","version folded PITGATE31-at-v141","D141-02","PITGATE30-carried",
 "Flash STOP unchanged:","rc=2","size=389","mtime_ns=1797012606081462440","389B","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs",
 "1488896","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae82","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d3","count 0 `STALE`","count 0 `stale`",
 "STOCKSESS33-AUDIT.md","test-stocksess33.py","14610 B","188 lines","11186 B","D139-03",
 "PITGATE30-AUDIT.md","test-pitgate30.py","8782 B","7672 B","D139-02",
 "PHONEREADY33-AUDIT.md","test-phoneready33.py","10698 B","130 lines","9536 B","43511cb63f493157bea60e95539d6c957073e8ad","43511cb","D140-01","AP-PRESENT: YES","count 10 `STALE`","count 3 `stale`","No STALE verbatim token to list",
 "STOCKREADY36-AUDIT.md","test-stockready36.py","11127 B","153 lines","9582 B","D140-02","count 11 `STALE`",
 "DEVSESS33-AUDIT.md","test-devsess33.py","19296 B","155 lines","6757 B","D139-01","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list",
 "RELEASE168-AUDIT.md","test-release168.py","RELEASE168 effect","tmp/phase-release168","snapshot-or-absent ABSENT at snapshot",
 "RELEASE167-AUDIT.md","test-release167.py","30526 B","162 lines","15962 B","RELEASE167 effect","tmp/phase-release167","logs/phase-release167-*",
 "49275 B","354 lines","13917 B","HANGSYNTH140-AUDIT.md","HANGSYNTH141-AUDIT.md","test-hangsynth140.py","test-hangsynth141.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V141: 4","LIVE-RESIDUALS-V140: 4","TREE-LEAVES: 14",
 "D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.","BOOT_bytes = parsed_int \u00d7 F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown \u2192 STOP all",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone \u2260 PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth141","logs/phase-hangsynth141-*.log","logs/phase-hangsynth141-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "RELEASE168-FOLDED" in t: errs.append("BAD release168 folded token at v141 (snapshot only)")
    if "RELEASE167-FOLDED" in t: errs.append("BAD release167 folded token at v141 (snapshot only)")
    if "STOCKSESS34-ABSENT-at-v141" in t or "PITGATE31-ABSENT-at-v141" in t: errs.append("BAD absent token at v141")
    for row in ("D141-01","D141-02"):
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v140 \u00a75 verbatim")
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
    print(f"snapshot-or-absent: acpi/STOCKSESS34-AUDIT.md {'PRESENT' if (ROOT/'acpi/STOCKSESS34-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: STOCKSESS34 logs count={len(list((ROOT/'logs').glob('phase-stocksess34-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stocksess34').exists() else 'ABSENT'}")
    s34 = live("STOCKSESS34-AUDIT.md", ["SPEC-CURRENT","STALE: 0","49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","\u2264 BOOT","1517568","50958440","5853721210","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","No STALE token found","nothing to quote verbatim as stale"])
    if s34 is not None:
        if s34.count("STALE") != 7: errs.append(f"live STOCKSESS34 STALE count={s34.count('STALE')} want 7")
        if s34.count("stale") != 1: errs.append(f"live STOCKSESS34 stale count={s34.count('stale')} want 1")
    print(f"snapshot-or-absent: acpi/PITGATE31-AUDIT.md {'PRESENT' if (ROOT/'acpi/PITGATE31-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PITGATE31 logs count={len(list((ROOT/'logs').glob('phase-pitgate31-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate31').exists() else 'ABSENT'}")
    p31 = live("PITGATE31-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","size=389","mtime_ns=1797012606081462440","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1517568","1488896","1533952","1542144","1564672","SPEC-CURRENT","49b2ba07352a89f295970abaac9808fe93c69c1d","d7cae828732e1e0595b637fa171eeadd80a7375a","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","parsed_int","PIT-BOOT-OVERSIZE"])
    if p31 is not None:
        if p31.count("STALE") != 0: errs.append(f"live PITGATE31 STALE count={p31.count('STALE')} want 0")
        if p31.count("stale") != 0: errs.append(f"live PITGATE31 stale count={p31.count('stale')} want 0")
    live("STOCKSESS33-AUDIT.md", ["SPEC-CURRENT","STALE: 0","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND"])
    live("PITGATE30-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389"])
    live("PHONEREADY33-AUDIT.md", ["RUNBOOK-CURRENT","43511cb63f493157bea60e95539d6c957073e8ad","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","size=389","BOOT-SIZE-NOT-FOUND"])
    live("STOCKREADY36-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","43511cb63f493157bea60e95539d6c957073e8ad","CP-PRESENT: NO","slot readiness 2/4"])
    live("DEVSESS33-AUDIT.md", ["SPEC-CURRENT","d7cae828732e1e0595b637fa171eeadd80a7375a","size=389","BOOT-SIZE-NOT-FOUND","67108864"])
    print(f"snapshot-or-absent: RELEASE168-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE168-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE168-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE168-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE168-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE168 logs count={len(list((ROOT/'logs').glob('phase-release168-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release168').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE167-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE167-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE167-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE167-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE167-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE167 logs count={len(list((ROOT/'logs').glob('phase-release167-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release167').exists() else 'ABSENT'}")
    for s in ["test-stocksess34.py","test-pitgate31.py","test-stocksess33.py","test-pitgate30.py","test-phoneready33.py","test-stockready36.py","test-devsess33.py","test-hangsynth140.py","test-release167.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    p168 = ROOT/"scripts/test-release168.py"
    print(f"harness test-release168.py: {'PRESENT '+str(p168.stat().st_size)+' B' if p168.exists() else 'ABSENT'} (snapshot-or-absent, not required)")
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
        copy = SCRATCH/"HANGSYNTH141-AUDIT.md"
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
    print("PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
