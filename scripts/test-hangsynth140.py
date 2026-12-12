#!/usr/bin/env python3
"""test-hangsynth140.py — stdlib harness for acpi/HANGSYNTH140-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth140.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH140_AUDIT", ROOT/"acpi/HANGSYNTH140-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH139-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth140"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (PHONEREADY33 / STOCKREADY36 as present; flash STOP unchanged","fold newest phoneready/stockready closure words",
 "PHONEREADY33-FOLDED-V140-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded PHONEREADY33 at v140","version folded PHONEREADY33-at-v140",
 "PHONEREADY33-AUDIT.md","test-phoneready33.py","10698 B","130 lines","9536 B",
 "43511cb63f493157bea60e95539d6c957073e8ad","43511cb","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","4724 B","lines <=52 (got 52)",
 "SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","size=389","mtime_ns=1797012606081462440","389B","67108864","1517568",
 "D140-01","PHONEREADY32-carried","count 10 `STALE`","count 3 `stale`","No STALE verbatim token to list","STALE list: empty",
 "STOCKREADY36-AUDIT.md","test-stockready36.py","11127 B","153 lines","9582 B","STOCKREADY36-FOLDED-V140-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded STOCKREADY36 at v140","version folded STOCKREADY36-at-v140","D140-02","STOCKREADY35-carried",
 "STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","DL_CP_CSC_DXB1_COUNT=0","\u2264 BOOT",
 "count 11 `STALE`","count 1 `stale`","No STALE token found","No STALE verbatim token to quote",
 "PHONEREADY32-AUDIT.md","test-phoneready32.py","10471 B","127 lines","9602 B","922e45fc4ac9995de5bff6fe60388457b6404590","922e45f",
 "STOCKREADY35-AUDIT.md","test-stockready35.py","9360 B","124 lines","9411 B","d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","d9d4d04",
 "DEVSESS33-AUDIT.md","test-devsess33.py","19296 B","155 lines","6757 B","d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae82","D139-01","0 stale DEVSESS1 core tokens",
 "PITGATE30-AUDIT.md","test-pitgate30.py","8782 B","177 lines","7672 B","Flash STOP unchanged:","D139-02",
 "STOCKSESS33-AUDIT.md","test-stocksess33.py","14610 B","188 lines","11186 B","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04","D139-03",
 "RELEASE165-AUDIT.md","test-release165.py","29475 B","157 lines","16162 B","RELEASE165 effect","tmp/phase-release165",
 "RELEASE164-AUDIT.md","test-release164.py","29170 B","15692 B","RELEASE164 effect","tmp/phase-release164",
 "53152 B","365 lines","15370 B","HANGSYNTH139-AUDIT.md","HANGSYNTH140-AUDIT.md","test-hangsynth139.py","test-hangsynth140.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V140: 4","LIVE-RESIDUALS-V139: 4","TREE-LEAVES: 14",
 "D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "measured-dump-governs","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","1488896","1533952","1542144","1564672",
 "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.","BOOT_bytes = parsed_int \u00d7 F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown \u2192 STOP all",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone \u2260 PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth140","logs/phase-hangsynth140-*.log","logs/phase-hangsynth140-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "RELEASE165-FOLDED" in t: errs.append("BAD release165 folded token at v140 (snapshot only)")
    if "RELEASE164-FOLDED" in t: errs.append("BAD release164 folded token at v140 (snapshot only)")
    if "PHONEREADY33-ABSENT-at-v140" in t or "STOCKREADY36-ABSENT-at-v140" in t: errs.append("BAD absent token at v140")
    for row in ("D140-01","D140-02"):
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v139 §5 verbatim")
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
    print(f"snapshot-or-absent: acpi/PHONEREADY33-AUDIT.md {'PRESENT' if (ROOT/'acpi/PHONEREADY33-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PHONEREADY33 logs count={len(list((ROOT/'logs').glob('phase-phoneready33-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-phoneready33').exists() else 'ABSENT'}")
    p33 = live("PHONEREADY33-AUDIT.md", ["RUNBOOK-CURRENT","43511cb63f493157bea60e95539d6c957073e8ad","43511cb","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","4724 B","lines <=52 (got 52)","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","1517568","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","No STALE verbatim token to list","STALE list: empty","922e45fc4ac9995de5bff6fe60388457b6404590","d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","d7cae828732e1e0595b637fa171eeadd80a7375a","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","slot readiness 2/4","CP-PRESENT: NO"])
    if p33 is not None:
        if p33.count("STALE") != 10: errs.append(f"live PHONEREADY33 STALE count={p33.count('STALE')} want 10")
        if p33.count("stale") != 3: errs.append(f"live PHONEREADY33 stale count={p33.count('stale')} want 3")
    print(f"snapshot-or-absent: acpi/STOCKREADY36-AUDIT.md {'PRESENT' if (ROOT/'acpi/STOCKREADY36-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: STOCKREADY36 logs count={len(list((ROOT/'logs').glob('phase-stockready36-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stockready36').exists() else 'ABSENT'}")
    s36 = live("STOCKREADY36-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","43511cb63f493157bea60e95539d6c957073e8ad","43511cb","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","\u2264 BOOT","1517568","50958440","5853721210","DL_CP_CSC_DXB1_COUNT=0","No STALE token found","No STALE verbatim token to quote","d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","922e45fc4ac9995de5bff6fe60388457b6404590"])
    if s36 is not None:
        if s36.count("STALE") != 11: errs.append(f"live STOCKREADY36 STALE count={s36.count('STALE')} want 11")
        if s36.count("stale") != 1: errs.append(f"live STOCKREADY36 stale count={s36.count('stale')} want 1")
    p32 = live("PHONEREADY32-AUDIT.md", ["RUNBOOK-CURRENT","922e45fc4ac9995de5bff6fe60388457b6404590","922e45f","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND"])
    if p32 is not None:
        if p32.count("STALE") != 10: errs.append(f"live PHONEREADY32 STALE count={p32.count('STALE')} want 10")
        if p32.count("stale") != 3: errs.append(f"live PHONEREADY32 stale count={p32.count('stale')} want 3")
    s35 = live("STOCKREADY35-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","d9d4d04","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND"])
    if s35 is not None:
        if s35.count("STALE") != 11: errs.append(f"live STOCKREADY35 STALE count={s35.count('STALE')} want 11")
        if s35.count("stale") != 1: errs.append(f"live STOCKREADY35 stale count={s35.count('stale')} want 1")
    live("DEVSESS33-AUDIT.md", ["SPEC-CURRENT","d7cae828732e1e0595b637fa171eeadd80a7375a","Stale count: 0 DEVSESS1 core tokens","size=389","BOOT-SIZE-NOT-FOUND","67108864"])
    live("PITGATE30-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389"])
    live("STOCKSESS33-AUDIT.md", ["SPEC-CURRENT","STALE: 0","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND"])
    print(f"snapshot-or-absent: RELEASE165-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE165-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE165-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE165-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE165-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE165 logs count={len(list((ROOT/'logs').glob('phase-release165-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release165').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE164-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE164-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE164-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE164 logs count={len(list((ROOT/'logs').glob('phase-release164-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release164').exists() else 'ABSENT'}")
    for s in ["test-phoneready33.py","test-stockready36.py","test-phoneready32.py","test-stockready35.py","test-devsess33.py","test-pitgate30.py","test-stocksess33.py","test-hangsynth139.py","test-release165.py","test-release164.py"]:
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
        copy = SCRATCH/"HANGSYNTH140-AUDIT.md"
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
    print("PASS hangsynth140: chain PASS-L5, PHONEREADY33+STOCKREADY36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
