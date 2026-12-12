#!/usr/bin/env python3
"""test-hangsynth115.py — stdlib harness for acpi/HANGSYNTH115-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth115.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH115_AUDIT", ROOT/"acpi/HANGSYNTH115-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH114-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth115"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V115: 4","LIVE-RESIDUALS-V114: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "PITGATE23-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE23-AUDIT.md","test-pitgate23.py","8625 B","175 lines","7574 B","version folded PITGATE23","PITGATE24-AUDIT.md","test-pitgate24.py","PITGATE24-AUDIT.md` ABSENT","PITGATE23-carried if PITGATE24 absent","RELEASE129-AUDIT.md","test-release129.py","30601 B","164 lines","17387 B","RELEASE129 effect",
 "STOCKSESS26-CARRIED-V114-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS26-AUDIT.md","test-stocksess26.py","12145 B","148 lines","9574 B","version folded STOCKSESS26","9f1a63bbc616fb0cc4f5dc882052480826226c56","9f1a63b","STALE: 0","No STALE token found — nothing to quote verbatim as stale","no live-stale STOCKSESS1 token",
 "STOCKSESS27-AUDIT.md","test-stocksess27.py","STOCKSESS27-AUDIT.md` ABSENT","snapshot-or-absent",
 "DEVSESS25-CARRIED-V113-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS25-AUDIT.md","test-devsess25.py","18638 B","145 lines","4025 B","009c477a449a1fbaadc9e71482cc885f16ab98ff","009c477","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","no live-stale DEVSESS1 token",
 "PITGATE22-CARRIED-V112-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE22-AUDIT.md","test-pitgate22.py","8601 B","175 lines","7574 B",
 "STOCKSESS25-CARRIED-V111-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS25-AUDIT.md","test-stocksess25.py","11644 B","138 lines","9440 B","9b82943028066302ccad63b343d586807c9932da","9b82943",
 "DEVSESS24-CARRIED-V110-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS24-AUDIT.md","test-devsess24.py","18622 B","144 lines","3915 B","a978ebad7b1bcfffa6ca84c35cf84f5949951e99","a978eba",
 "RELEASE127-AUDIT.md","test-release127.py","29125 B","154 lines","RELEASE127 effect","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "RELEASE126-AUDIT.md","test-release126.py","28794 B","156 lines","15458 B","RELEASE126 effect",
 "RELEASE125-AUDIT.md","test-release125.py","28731 B","149 lines","14730 B","RELEASE125 effect",
 "RELEASE124-AUDIT.md","test-release124.py","28617 B","158 lines","15983 B","RELEASE124 effect",
 "56335 B","387 lines","10852 B","HANGSYNTH114-AUDIT.md",
 "count 0 `STALE`","count 0 `stale`","nothing live-stale to quote verbatim",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO",
 "slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "user download same-package needed","Odin on Windows","NO-EVIDENCE",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "D115-01","D114-01","D113-01","D112-01","D111-01","D110-01","D109-01","D108-01","D107-01","D106-01","D105-01","D104-01","D103-01","D102-01","D101-01","D100-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "tmp/phase-hangsynth115","logs/phase-hangsynth115-*.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "RELEASE127-FOLDED" in t: errs.append("BAD release127 folded token at v114 (snapshot only)")
    if "PITGATE22-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED" in t and "PITGATE23-FOLDED" not in t: errs.append("BAD pitgate22 folded-current token at v115")
    if "RELEASE129-FOLDED" in t: errs.append("BAD release129 folded token at v115 (snapshot only)")
    for row in ["D115-01","D114-01","D113-01"]:
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v114 §5 verbatim")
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
    live("PITGATE23-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
    p24 = ROOT/"PITGATE24-AUDIT.md"
    print(f"snapshot-or-absent: PITGATE24-AUDIT.md {'PRESENT '+str(p24.stat().st_size)+' B' if p24.exists() else 'ABSENT'}")
    live("STOCKSESS26-AUDIT.md", ["SPEC-CURRENT","9f1a63bbc616fb0cc4f5dc882052480826226c56","9f1a63b","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","1517568","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
    p27 = ROOT/"STOCKSESS27-AUDIT.md"
    print(f"snapshot-or-absent: STOCKSESS27-AUDIT.md {'PRESENT '+str(p27.stat().st_size)+' B' if p27.exists() else 'ABSENT'}")
    live("DEVSESS25-AUDIT.md", ["SPEC-CURRENT","009c477a449a1fbaadc9e71482cc885f16ab98ff","009c477","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","1517568","67108864"])
    live("PITGATE22-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash.","1517568"])
    live("RELEASE129-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE127-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE126-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE125-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE124-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("STOCKSESS25-AUDIT.md", ["SPEC-CURRENT","9b82943028066302ccad63b343d586807c9932da","9b82943","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","1517568"])
    live("DEVSESS24-AUDIT.md", ["SPEC-CURRENT","a978ebad7b1bcfffa6ca84c35cf84f5949951e99","a978eba","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","size=389","1517568","67108864"])
    for s in ["test-pitgate23.py","test-stocksess26.py","test-devsess25.py","test-pitgate22.py","test-stocksess25.py","test-devsess24.py","test-hangsynth114.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-pitgate24.py","test-release129.py","test-stocksess27.py","test-release127.py","test-release126.py","test-release125.py","test-release124.py"]:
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
        copy = SCRATCH/"HANGSYNTH115-AUDIT.md"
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
    print("PASS hangsynth115: chain PASS-L5, D115-01 PITGATE23-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
