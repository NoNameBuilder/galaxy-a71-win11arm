#!/usr/bin/env python3
"""test-hangsynth128.py — stdlib harness for acpi/HANGSYNTH128-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth128.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH128_AUDIT", ROOT/"acpi/HANGSYNTH128-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH127-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth128"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V128: 4","LIVE-RESIDUALS-V127: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "STOCKSESS30-FOLDED-V127-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS30-AUDIT.md","test-stocksess30.py","67187280a58b5349dda8b4e67b6e7c73b024ab10","6718728","STALE: 0","No STALE token found","nothing to quote verbatim as stale","no live-stale STOCKSESS1 token","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","version folded PITGATE27","version folded PITGATE27 at v128","prior version folded STOCKSESS30 at v127","STOCKSESS30-carried if STOCKSESS31 absent","PITGATE27-carried if PITGATE28 absent","PITGATE27-folded-v128","PITGATE27-FOLDED-V128-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE28-AUDIT.md","test-pitgate28.py","8489 B","STOCKSESS31-AUDIT.md","test-stocksess31.py","STOCKSESS30-AUDIT.md` PRESENT","concurrent-landing this lane: ABSENT at first probe, PRESENT at snapshot recheck","9a483df","178e774",
 "STOCKSESS29-AUDIT.md","test-stocksess29.py","14054 B","182 lines","10198 B","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","ec580bf","STOCKSESS29-carried","D124-01","not folded anew at v128",
 "DEVSESS29-AUDIT.md","test-devsess29.py","74dc6b17baab25dfb168ef098eaaa00c2b8c5807","74dc6b1","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","no live-stale DEVSESS1 token","DEVSESS29-carried","D126-01",
 "PITGATE26-AUDIT.md","test-pitgate26.py","8526 B","173 lines","7511 B","version folded PITGATE26","count 0 `STALE`","count 0 `stale`","nothing live-stale to quote verbatim","D125-01","PITGATE26-carried","PITGATE27-carried","PITGATE27-folded effect","concurrent-landing this lane: ABSENT at first probe, PRESENT at snapshot recheck",
 "RELEASE147-AUDIT.md","test-release147.py","27835 B","14974 B","RELEASE147-AUDIT.md` PRESENT","acpi/RELEASE147-AUDIT.md","RELEASE147 effect",
 "RELEASE146-AUDIT.md","test-release146.py","26897 B","147 lines","14700 B","RELEASE146 effect","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "49299 B","340 lines","11994 B","HANGSYNTH127-AUDIT.md","HANGSYNTH128-AUDIT.md","test-hangsynth127.py",
 "user download same-package needed","Odin on Windows","NO-EVIDENCE",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
 "D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D118-01","D117-01","D116-01","D115-01","D114-01","D113-01","D112-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "tmp/phase-hangsynth128","logs/phase-hangsynth128-*.log","logs/phase-hangsynth128-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "STOCKSESS29-FOLDED-V128" in t: errs.append("BAD stocksess29 folded token at v128 (carried)")
    if "PITGATE28-FOLDED" in t: errs.append("BAD pitgate28 folded token at v128 (absent)")
    if "PITGATE26-FOLDED-V128" in t: errs.append("BAD pitgate26 folded-v128 token (carried predecessor)")
    if "RELEASE147-FOLDED" in t: errs.append("BAD release147 folded token at v128 (snapshot only)")
    if "RELEASE146-FOLDED" in t: errs.append("BAD release146 folded token at v128 (snapshot only)")
    if "PITGATE27-FOLDED-V128" not in t: errs.append("BAD pitgate27 folded token missing at v128")
    if "STOCKSESS30-FOLDED-V127" not in t: errs.append("BAD stocksess30 folded token missing (carried v127)")
    if "PITGATE27-carried if PITGATE28 absent" not in t: errs.append("BAD pitgate27-carried statement missing")
    if "| D120-01 |" in t: errs.append("BAD D120-01 row (v120 DELTA-ROWS 0)")
    if "| D128-01 |" in t and t.count("| D128-01 |") != 1: errs.append(f"D128-01 rows={t.count('| D128-01 |')} want 1")
    if "| D127-01 |" in t and t.count("| D127-01 |") != 1: errs.append(f"D127-01 rows={t.count('| D127-01 |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT missing")
    if "6718728" not in t: errs.append("SPEC-CURRENT @6718728 missing")
    if "67187280a58b5349dda8b4e67b6e7c73b024ab10" not in t: errs.append("SPEC-CURRENT @67187280... missing")
    if "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8" not in t: errs.append("SPEC-CURRENT @ec580bf31... missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v127 §5 verbatim")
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
    live("STOCKSESS30-AUDIT.md", ["SPEC-CURRENT","67187280a58b5349dda8b4e67b6e7c73b024ab10","6718728","STALE: 0","No STALE token found","nothing to quote verbatim as stale","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","ec580bf","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"])
    print(f"snapshot-or-absent: STOCKSESS31-AUDIT.md {'PRESENT '+str((ROOT/'STOCKSESS31-AUDIT.md').stat().st_size)+' B' if (ROOT/'STOCKSESS31-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/STOCKSESS31-AUDIT.md {'PRESENT' if (ROOT/'acpi/STOCKSESS31-AUDIT.md').exists() else 'ABSENT'}")
    live("PITGATE27-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    print(f"snapshot-or-absent: PITGATE28-AUDIT.md {'PRESENT '+str((ROOT/'PITGATE28-AUDIT.md').stat().st_size)+' B' if (ROOT/'PITGATE28-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/PITGATE28-AUDIT.md {'PRESENT' if (ROOT/'acpi/PITGATE28-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PITGATE28 logs count={len(list((ROOT/'logs').glob('phase-pitgate28-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate28').exists() else 'ABSENT'}")
    live("STOCKSESS29-AUDIT.md", ["SPEC-CURRENT","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","ec580bf","STALE: 0","No STALE token found","nothing to quote verbatim as stale","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","1517568","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
    live("DEVSESS29-AUDIT.md", ["SPEC-CURRENT","74dc6b17baab25dfb168ef098eaaa00c2b8c5807","74dc6b1","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","size=389","mtime_ns=1797012606081462440","67108864","1517568","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","Execution stays gated","BOOT-SIZE-NOT-FOUND"])
    live("DEVSESS28-AUDIT.md", ["SPEC-CURRENT","e4a84422b318396791844ca5145c050a64f6d06d","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND"], required=False)
    live("PITGATE26-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    print(f"snapshot-or-absent: RELEASE147-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE147-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE147-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE147-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE147-AUDIT.md').exists() else 'ABSENT'}")
    live("RELEASE147-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE146-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    print(f"snapshot-or-absent: RELEASE147 logs count={(len(list((ROOT/'logs').glob('phase-release147-*.log'))))}")
    print(f"snapshot-or-absent: STOCKSESS30 logs count={(len(list((ROOT/'logs').glob('phase-stocksess30-*.log'))))}")
    for s in ["test-stocksess30.py","test-stocksess29.py","test-devsess29.py","test-pitgate26.py","test-pitgate27.py","test-hangsynth127.py","test-release146.py","test-release147.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-stocksess31.py","test-pitgate28.py"]:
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
        copy = SCRATCH/"HANGSYNTH128-AUDIT.md"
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
    print("PASS hangsynth128: chain PASS-L5, PITGATE27-folded D128-01 (PITGATE28 absent, DELTA-ROWS 1) gate words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
