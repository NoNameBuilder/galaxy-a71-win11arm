#!/usr/bin/env python3
"""test-hangsynth131.py — stdlib harness for acpi/HANGSYNTH131-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth131.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH131_AUDIT", ROOT/"acpi/HANGSYNTH131-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH130-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth131"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "PITGATE28-FOLDED-V131-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE28-AUDIT.md","test-pitgate28.py","8743 B","176 lines","7549 B",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864","1517568","1488896","1533952","1542144","1564672",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE",
 "count 0 `STALE`","count 0 `stale`","nothing live-stale to quote verbatim",
 "PITGATE29-AUDIT.md","test-pitgate29.py","PITGATE29 ABSENT","PITGATE28-carried if PITGATE29 absent","version folded PITGATE28 at v131","PITGATE28-folded effect",
 "PITGATE27-AUDIT.md","test-pitgate27.py","8489 B","173 lines","7511 B","D128-01","PITGATE27-carried",
 "STOCKSESS30-AUDIT.md","test-stocksess30.py","14774 B","SPEC-CURRENT","40d57714f1b59f7132a9eba0db8d054095780421","40d5771","STALE: 0","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","D130-01",
 "DEVSESS30-AUDIT.md","0c07af97866a1133a8acaa23a5c8ae37c56579ac","Stale count: 0 DEVSESS1 core tokens","D129-01",
 "RELEASE154-AUDIT.md","test-release154.py","RELEASE154-AUDIT.md` ABSENT","RELEASE154 effect",
 "RELEASE153-AUDIT.md","test-release153.py","29620 B","153 lines","15254 B","RELEASE153 effect","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "87432 B","411 lines","15368 B","HANGSYNTH130-AUDIT.md","HANGSYNTH131-AUDIT.md","test-hangsynth130.py","test-hangsynth131.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V131: 4","LIVE-RESIDUALS-V130: 4","TREE-LEAVES: 14",
 "D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth131","logs/phase-hangsynth131-*.log","logs/phase-hangsynth131-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "PITGATE29-FOLDED" in t: errs.append("BAD pitgate29 folded token at v131 (absent)")
    if "PITGATE27-FOLDED-V131" in t: errs.append("BAD pitgate27 folded-v131 token (carried)")
    if "RELEASE154-FOLDED" in t: errs.append("BAD release154 folded token at v131 (snapshot only)")
    if "RELEASE153-FOLDED" in t: errs.append("BAD release153 folded token at v131 (snapshot only)")
    if "PITGATE28-FOLDED-V131" not in t: errs.append("BAD pitgate28 folded token missing at v131")
    if "| D120-01 |" in t: errs.append("BAD D120-01 row (v120 DELTA-ROWS 0)")
    for row in ("D131-01","D130-01"):
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v130 §5 verbatim")
    seg = t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN") < 4: errs.append("obsolete rows <4")
    def live(name, toks, required=True):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT")
            if required: errs.append(f"live absent: {name}")
            return
        s = p.read_text(encoding="utf-8", errors="replace"); print(f"present: {name} {p.stat().st_size} B")
        for tok in toks:
            if tok not in s: errs.append(f"live {name} missing: {tok}")
    live("PITGATE28-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
    print(f"snapshot-or-absent: PITGATE29-AUDIT.md {'PRESENT '+str((ROOT/'PITGATE29-AUDIT.md').stat().st_size)+' B' if (ROOT/'PITGATE29-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/PITGATE29-AUDIT.md {'PRESENT' if (ROOT/'acpi/PITGATE29-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PITGATE29 logs count={len(list((ROOT/'logs').glob('phase-pitgate29-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate29').exists() else 'ABSENT'}")
    live("PITGATE27-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs"])
    live("STOCKSESS30-AUDIT.md", ["SPEC-CURRENT","40d57714f1b59f7132a9eba0db8d054095780421","40d5771","STALE: 0","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied"])
    live("DEVSESS30-AUDIT.md", ["SPEC-CURRENT","0c07af97866a1133a8acaa23a5c8ae37c56579ac","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND"])
    print(f"snapshot-or-absent: RELEASE154-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE154-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE154-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE154-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE154-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE154 logs count={len(list((ROOT/'logs').glob('phase-release154-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release154').exists() else 'ABSENT'}")
    live("RELEASE153-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    for s in ["test-pitgate28.py","test-pitgate27.py","test-stocksess30.py","test-devsess30.py","test-hangsynth130.py","test-release153.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-pitgate29.py","test-release154.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent)")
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
        copy = SCRATCH/"HANGSYNTH131-AUDIT.md"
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
    print("PASS hangsynth131: chain PASS-L5, PITGATE28-folded D131-01 (PITGATE29 ABSENT, DELTA-ROWS 1) closure/gate words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
