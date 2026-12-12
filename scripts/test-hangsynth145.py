#!/usr/bin/env python3
"""test-hangsynth145.py — stdlib harness for acpi/HANGSYNTH145-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth145.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH145_AUDIT", ROOT/"acpi/HANGSYNTH145-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH144-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth145"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (PITGATE32 Flash STOP unchanged + DEVSESS35 SPEC-CURRENT; flash STOP unchanged; stale quoted if any)","fold newest pitgate/devsess closure words",
 "PITGATE32-FOLDED-V145-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS35-FOLDED-V145-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE32 at v145","version folded DEVSESS35 at v145","versions folded PITGATE32-at-v145 + DEVSESS35-at-v145","version folded PITGATE32-at-v145","version folded DEVSESS35-at-v145","version folded STOCKREADY37-at-v144","version folded STOCKSESS35-at-v144","PITGATE31 folded v141 D141-02","DEVSESS34 folded v142 D142-01",
 "PITGATE32-AUDIT.md","test-pitgate32.py","8760 B","177 lines","7735 B","D145-01","PITGATE31-carried","Flash STOP unchanged:","rc=2","size=389","mtime_ns=1797012606081462440","389B","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1488896","1517568","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","count 0 `STALE`","count 0 `stale`","no stale token there to quote","PITGATE32 effect","PITGATE32-folded effect",
 "DEVSESS35-AUDIT.md","test-devsess35.py","19463 B","155 lines","6769 B","D145-02","DEVSESS34-carried","SPEC-CURRENT","0 stale DEVSESS1 core tokens","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d3","36925baae5644921d928475fb7de253ab37776fd","36925ba","80fde4b4462bc844b062c417a60634980ff70c55","80fde4b","d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae82","3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f","6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585","count 4 `STALE`","count 5 `stale`","No `STALE` DEVSESS1 token to list","DEVSESS35 effect","DEVSESS35-folded effect",
 "RELEASE174-AUDIT.md","test-release174.py","32132 B","170 lines","16662 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","RELEASE174 effect","snapshot-or-absent PRESENT",
 "STOCKREADY37-AUDIT.md","test-stockready37.py","11402 B","158 lines","9759 B","D144-01","STOCKSESS35-AUDIT.md","test-stocksess35.py","13435 B","168 lines","11557 B","D144-02","STALE: 0","count 11 `STALE`","count 7 `STALE`","No STALE token found",
 "PITGATE31-AUDIT.md","test-pitgate31.py","8761 B","D141-02","nothing to quote verbatim as stale",
 "DEVSESS34-AUDIT.md","test-devsess34.py","19588 B","160 lines","6959 B","D142-01",
 "68169 B","411 lines","18323 B","HANGSYNTH144-AUDIT.md","HANGSYNTH145-AUDIT.md","test-hangsynth144.py","test-hangsynth145.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V145: 4","LIVE-RESIDUALS-V144: 4","TREE-LEAVES: 14",
 "D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.","BOOT_bytes = parsed_int \u00d7 F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown \u2192 STOP all",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone \u2260 PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth145","logs/phase-hangsynth145-*.log","logs/phase-hangsynth145-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "RELEASE174-FOLDED" in t: errs.append("BAD release174 folded token at v145 (snapshot only)")
    if "PITGATE32-ABSENT-at-v145" in t or "DEVSESS35-ABSENT-at-v145" in t: errs.append("BAD absent token at v145")
    if t.count("| D145-01 |") != 1: errs.append(f"D145-01 rows={t.count('| D145-01 |')} want 1")
    if t.count("| D145-02 |") != 1: errs.append(f"D145-02 rows={t.count('| D145-02 |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v144 \u00a75 verbatim")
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
    print(f"snapshot-or-absent: PITGATE32 logs count={len(list((ROOT/'logs').glob('phase-pitgate32-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate32').exists() else 'ABSENT'}")
    pg = live("PITGATE32-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","size=389","mtime_ns=1797012606081462440","389B","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1488896","1517568","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","36925baae5644921d928475fb7de253ab37776fd","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4"])
    if pg is not None:
        if pg.count("STALE") != 0: errs.append(f"live PITGATE32 STALE count={pg.count('STALE')} want 0")
        if pg.count("stale") != 0: errs.append(f"live PITGATE32 stale count={pg.count('stale')} want 0")
    print(f"snapshot-or-absent: DEVSESS35 logs count={len(list((ROOT/'logs').glob('phase-devsess35-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-devsess35').exists() else 'ABSENT'}")
    ds = live("DEVSESS35-AUDIT.md", ["SPEC-CURRENT","0 stale DEVSESS1 core tokens","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","36925baae5644921d928475fb7de253ab37776fd","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","67108864","1517568","1488896","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","No `STALE` DEVSESS1 token to list","APPLICABLE-4096","c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"])
    if ds is not None:
        if ds.count("STALE") != 4: errs.append(f"live DEVSESS35 STALE count={ds.count('STALE')} want 4")
        if ds.count("stale") != 5: errs.append(f"live DEVSESS35 stale count={ds.count('stale')} want 5")
    print(f"snapshot-or-absent: RELEASE174-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE174-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE174-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE174 logs count={len(list((ROOT/'logs').glob('phase-release174-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release174').exists() else 'ABSENT'}")
    live("RELEASE174-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT"], required=False)
    live("PITGATE31-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","size=389"])
    d34 = live("DEVSESS34-AUDIT.md", ["SPEC-CURRENT","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","0 stale DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","size=389"])
    if d34 is not None:
        if d34.count("STALE") != 4: errs.append(f"live DEVSESS34 STALE count={d34.count('STALE')} want 4")
        if d34.count("stale") != 5: errs.append(f"live DEVSESS34 stale count={d34.count('stale')} want 5")
    live("STOCKREADY37-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
    live("STOCKSESS35-AUDIT.md", ["SPEC-CURRENT","STALE: 0","36925baae5644921d928475fb7de253ab37776fd"])
    for s in ["test-pitgate32.py","test-devsess35.py","test-pitgate31.py","test-devsess34.py","test-stockready37.py","test-stocksess35.py","test-hangsynth144.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    p = ROOT/"scripts/test-release174.py"
    print(f"harness test-release174.py: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent, not required)")
    dump = ROOT/"tmp/phase-flash-pit.txt"
    if dump.exists() and dump.stat().st_size <= 10000000:
        dsx = dump.read_text(encoding="utf-8", errors="replace")
        print(f"dump: {dump.stat().st_size} B Entry#={dsx.count('Entry #')}")
        if dump.stat().st_size != 389: errs.append(f"dump size={dump.stat().st_size} want 389")
        if dsx.count("Entry #") != 0: errs.append("dump Entry # nonzero")
    return errs

def main():
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        copy = SCRATCH/"HANGSYNTH145-AUDIT.md"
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
    print("PASS hangsynth145: chain PASS-L5, PITGATE32+DEVSESS35 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
