#!/usr/bin/env python3
"""test-hangsynth135.py — stdlib harness for acpi/HANGSYNTH135-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth135.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH135_AUDIT", ROOT/"acpi/HANGSYNTH135-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH134-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth135"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "DEVSESS32-FOLDED-V135-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","SPEC-CURRENT","7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","7d53cd4",
 "DEVSESS32-AUDIT.md","test-devsess32.py","19237 B","155 lines","6757 B",
 "0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens",
 "count 4 `STALE`","count 5 `stale`","No STALE DEVSESS1 token to list; verdict is SPEC-CURRENT, not SPEC-STALE.",
 "DEVSESS33-AUDIT.md","test-devsess33.py","DEVSESS33 ABSENT","DEVSESS32-carried if DEVSESS33 absent","version folded DEVSESS32 at v135","DEVSESS32-folded effect","DEVSESS32-carried",
 "PITGATE29-AUDIT.md","test-pitgate29.py","8704 B","176 lines","7672 B","Flash STOP unchanged:",
 "a3078cf82f89862211c657b8a780f5773d711774","a3078cf","PITGATE29-FOLDED-V134-CLOSURE-WORDS-FLASH-STOP-UNCHANGED-CARRIED","D134-01","PITGATE29-carried",
 "count 0 `STALE`","count 0 `stale`","nothing to quote verbatim as stale",
 "DEVSESS31-AUDIT.md","test-devsess31.py","19202 B","154 lines","6808 B","106f87e2628c54c5cf884cc8444c5c431adb8d8d","106f87e","D132-01","DEVSESS31-carried",
 "RELEASE159-AUDIT.md","test-release159.py","29285 B","158 lines","15545 B","RELEASE159 effect",
 "RELEASE158-AUDIT.md","test-release158.py","29112 B","157 lines","15430 B","RELEASE158 effect",
 "50304 B","336 lines","12535 B","HANGSYNTH134-AUDIT.md","HANGSYNTH135-AUDIT.md","test-hangsynth134.py","test-hangsynth135.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V135: 4","LIVE-RESIDUALS-V134: 4","TREE-LEAVES: 14",
 "D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "size=389","mtime_ns=1797012606081462440","389B","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","67108864","1517568","1488896","1533952","1542144","1564672",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown → STOP all",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth135","logs/phase-hangsynth135-*.log","logs/phase-hangsynth135-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
 "CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "DEVSESS33-FOLDED" in t: errs.append("BAD devsess33 folded token at v135 (absent)")
    if "DEVSESS32-FOLDED-V134" in t: errs.append("BAD devsess32 folded-v134 token (carried-not)")
    if "PITGATE29-FOLDED-V135" in t: errs.append("BAD pitgate29 folded-v135 token (carried)")
    if "RELEASE159-FOLDED" in t: errs.append("BAD release159 folded token at v135 (snapshot only)")
    if "RELEASE158-FOLDED" in t: errs.append("BAD release158 folded token at v135 (snapshot only)")
    if "DEVSESS32-FOLDED-V135" not in t: errs.append("BAD devsess32 folded token missing at v135")
    if "| D120-01 |" in t: errs.append("BAD D120-01 row (v120 DELTA-ROWS 0)")
    for row in ("D135-01","D134-01"):
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "SPEC-CURRENT" not in t or "7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v134 §5 verbatim")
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
    s32 = live("DEVSESS32-AUDIT.md", ["SPEC-CURRENT","7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","7d53cd4","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","size=389","mtime_ns=1797012606081462440","389B","BOOT-SIZE-NOT-FOUND","67108864","1517568","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int × F"])
    if s32 is not None:
        if s32.count("STALE") != 4: errs.append(f"live DEVSESS32 STALE count={s32.count('STALE')} want 4")
        if s32.count("stale") != 5: errs.append(f"live DEVSESS32 stale count={s32.count('stale')} want 5")
    print(f"snapshot-or-absent: DEVSESS33-AUDIT.md {'PRESENT '+str((ROOT/'DEVSESS33-AUDIT.md').stat().st_size)+' B' if (ROOT/'DEVSESS33-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/DEVSESS33-AUDIT.md {'PRESENT' if (ROOT/'acpi/DEVSESS33-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: DEVSESS33 logs count={len(list((ROOT/'logs').glob('phase-devsess33-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-devsess33').exists() else 'ABSENT'}")
    s29 = live("PITGATE29-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","389B","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash.","SPEC-CURRENT","a3078cf82f89862211c657b8a780f5773d711774","a3078cf","PIT-BOOT-OVERSIZE","BOOT_bytes = parsed_int × F"])
    if s29 is not None:
        if s29.count("STALE") != 0: errs.append(f"live PITGATE29 STALE count={s29.count('STALE')} want 0")
        if s29.count("stale") != 0: errs.append(f"live PITGATE29 stale count={s29.count('stale')} want 0")
    live("DEVSESS31-AUDIT.md", ["SPEC-CURRENT","106f87e2628c54c5cf884cc8444c5c431adb8d8d","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND"])
    print(f"snapshot-or-absent: RELEASE159-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE159-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE159-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE159-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE159-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE159 logs count={len(list((ROOT/'logs').glob('phase-release159-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release159').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE158-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE158-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE158-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE158-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE158-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE158 logs count={len(list((ROOT/'logs').glob('phase-release158-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release158').exists() else 'ABSENT'}")
    for s in ["test-devsess32.py","test-devsess31.py","test-pitgate29.py","test-hangsynth134.py","test-release159.py","test-release158.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    p = ROOT/"scripts/test-devsess33.py"
    print(f"harness test-devsess33.py: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent)")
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
        copy = SCRATCH/"HANGSYNTH135-AUDIT.md"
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
    print("PASS hangsynth135: chain PASS-L5, DEVSESS32-folded D135-01 (DEVSESS33 ABSENT, DELTA-ROWS 1) closure words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
