#!/usr/bin/env python3
"""test-hangsynth203.py — stdlib harness for acpi/HANGSYNTH203-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth203.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH203_AUDIT", ROOT/"acpi/HANGSYNTH203-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH202-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth203"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","PHOTO-STALE","RUNBOOK-CURRENT","RUNBOOK-STALE","SPEC-CURRENT","SPEC-STALE",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest pitgate closure words at v203","fold newest devsess closure words at v203","PHOTOREC52-or-absent","DEVSESS54-or-absent","RELEASE264-or-absent","PHOTOREC51-or-absent","PHONEREADY53-or-absent","STOCKREADY56-or-absent","STOCKSESS55-or-absent","PITGATE51-or-absent","RELEASE262-or-absent","RELEASE260-or-absent","PITGATE50-or-absent","DEVSESS53-or-absent","RELEASE259-or-absent","STOCKREADY55-or-absent","STOCKSESS54-or-absent","PHOTOREC50-or-absent","PHONEREADY52-or-absent","PITGATE49-or-absent","DEVSESS52-or-absent","RELEASE257-or-absent",
 "PITGATE51-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS54-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY56-FOLDED-V202-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS55-FOLDED-V202-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC51-FOLDED-V201-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY53-FOLDED-V201-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE50-FOLDED-V200-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS53-FOLDED-V200-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY55-FOLDED-V199-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS54-FOLDED-V199-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC50-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY52-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE49-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS52-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE51 at v203","version folded DEVSESS54 at v203","versions folded PITGATE51-at-v203+DEVSESS54-at-v203","version folded STOCKREADY56 at v202","version folded STOCKSESS55 at v202","versions folded STOCKREADY56-at-v202+STOCKSESS55-at-v202","version folded PHOTOREC51 at v201","version folded PHONEREADY53 at v201","versions folded PHOTOREC51-at-v201+PHONEREADY53-at-v201","version folded PITGATE50 at v200","version folded DEVSESS53 at v200","versions folded PITGATE50-at-v200+DEVSESS53-at-v200","version folded STOCKREADY55 at v199","version folded STOCKSESS54 at v199","versions folded STOCKREADY55-at-v199+STOCKSESS54-at-v199","version folded PHOTOREC50 at v198","version folded PHONEREADY52 at v198","version folded PITGATE49 at v197","version folded DEVSESS52 at v197","version folded STOCKREADY54 at v196","version folded STOCKSESS53 at v196","version folded PHOTOREC49 at v195","version folded PHONEREADY51 at v195","version folded PITGATE48 at v194","version folded DEVSESS51 at v194","version folded STOCKREADY53 at v193","version folded STOCKSESS52 at v193","version folded PHOTOREC48 at v192","version folded PHONEREADY50 at v192","version folded PITGATE47 at v191","version folded DEVSESS50 at v191",
 "PITGATE51 folded v203 D203-01","DEVSESS54 folded v203 D203-02","D203-01","D203-02","STOCKREADY56 folded v202 D202-01","STOCKSESS55 folded v202 D202-02","D202-01","D202-02","PHOTOREC51 folded v201 D201-01","PHONEREADY53 folded v201 D201-02","D201-01","D201-02","PITGATE50 folded v200 D200-01","DEVSESS53 folded v200 D200-02","D200-01","D200-02","STOCKREADY55 folded v199 D199-01","STOCKSESS54 folded v199 D199-02","D199-01","D199-02","D198-01","D198-02","D197-01","D197-02","D196-01","D196-02","D195-01","D195-02","D194-01","D194-02","D193-01","D193-02","D192-01","D192-02","D191-01","D191-02","D190-01","D190-02","D189-01","D189-02","D188-01","D188-02",
 "PITGATE50-AUDIT.md","test-pitgate50.py","9152 B","185 lines","389B","size=389","rc=2",
 "DEVSESS53-AUDIT.md","test-devsess53.py","19733 B","155 lines","SPEC-CURRENT","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","084b8602c93b7afb3c05d294901737e15c15b150","084b860","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","F = 4096","BOOT_bytes = parsed_int × F",
 "PHOTOREC51-AUDIT.md","test-photorec51.py","12901 B","146 lines","6676 B","PHOTO-CURRENT","PHOTO-STALE","gaps-not-stale","48 lines","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","5a3fd42a9b6881da75b1e794daf1f53ade8be223","5a3fd42","5b82dc20…ae5db15",
 "PHONEREADY53-AUDIT.md","test-phoneready53.py","11586 B","140 lines","11778 B","52 lines","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","slot readiness 2/4","CP-PRESENT: NO","size=389",
 "STOCKREADY56-AUDIT.md","test-stockready56.py","8105 B","105 lines","STOCKREADY56-AUDIT.md` PRESENT at snapshot","42 lines","SLOT-ORDER-PROVEN","≤ BOOT",
 "STOCKSESS55-AUDIT.md","test-stocksess55.py","17762 B","243 lines","STOCKSESS55-AUDIT.md` PRESENT at snapshot","STOP until supplied","5a3fd42a9b6881da75b1e794daf1f53ade8be223","5a3fd42",
  "PITGATE51-AUDIT.md","test-pitgate51.py","9406 B","189 lines","8022 B","PITGATE51-AUDIT.md` PRESENT at snapshot","mtime_ns=1797012606081462440",
  "DEVSESS54-AUDIT.md","test-devsess54.py","20288 B","169 lines","6881 B","DEVSESS54-AUDIT.md` PRESENT at snapshot","51b5981fc18f32f29436e2dc46e14815040d69a4","51b5981","389B rc2 STOP MATCH","3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f",
  "PHOTOREC52-AUDIT.md","test-photorec52.py","12174 B","134 lines","6458 B","PHOTOREC52-AUDIT.md` PRESENT at snapshot","gaps-not-stale",
  "RELEASE264-AUDIT.md","test-release264.py","30099 B","152 lines","14501 B","RELEASE264-AUDIT.md` PRESENT at snapshot",
  "RELEASE262-AUDIT.md","test-release262.py","RELEASE262-AUDIT.md` PRESENT at snapshot","RELEASE260-AUDIT.md","RELEASE260-or-absent","RELEASE260-AUDIT.md` ABSENT at snapshot","RELEASE259-AUDIT.md","test-release259.py","PASS: 0 BLOCKED: 7","RELEASE259-AUDIT.md` PRESENT at snapshot","PITGATE50-AUDIT.md` PRESENT at snapshot","DEVSESS53-AUDIT.md` PRESENT at snapshot","PHOTOREC51-AUDIT.md` PRESENT at snapshot","PHONEREADY53-AUDIT.md` PRESENT at snapshot",
 "STOCKREADY55-AUDIT.md","test-stockready55.py","7834 B","103 lines","6375 B","RUNBOOK-CURRENT","42 lines","STALE: 0","SUPPLY-SOURCE-FOUND","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","slot readiness 2/4","STOP until supplied","1517568",
 "STOCKSESS54-AUDIT.md","test-stocksess54.py","17766 B","240 lines","11291 B","SPEC-CURRENT","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO",
 "PHOTOREC50-AUDIT.md","test-photorec50.py","12692 B","143 lines","7564 B","PHONEREADY52-AUDIT.md","test-phoneready52.py","11837 B","140 lines","11637 B","52 lines","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
 "88073 B","228 lines","17746 B","HANGSYNTH202-AUDIT.md","test-hangsynth202.py","HANGSYNTH203-AUDIT.md","test-hangsynth203.py","HANGSYNTH201-AUDIT.md",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","67108864","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.","APPLICABLE-4096","measured-dump-governs","PIT-BOOT-OVERSIZE","≤ BOOT",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","out/Mu-a71-boot12-fd12.img","no device photo evidence",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784","descriptor count 89","img-alone ≠ PASS",
 "count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`","count 6 `stale`","count 8 `STALE`","count 16 `stale`","count 0 `STALE`","count 6 `STALE`","count 7 `stale`","no stale token there to quote there",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V203: 4","LIVE-RESIDUALS-V202: 4","LIVE-RESIDUALS-V201: 4","LIVE-RESIDUALS-V200: 4","LIVE-RESIDUALS-V199: 4","LIVE-RESIDUALS-V198: 4","LIVE-RESIDUALS-V197: 4","LIVE-RESIDUALS-V196: 4","LIVE-RESIDUALS-V195: 4","LIVE-RESIDUALS-V194: 4","LIVE-RESIDUALS-V193: 4","LIVE-RESIDUALS-V192: 4","LIVE-RESIDUALS-V191: 4","LIVE-RESIDUALS-V190: 4","LIVE-RESIDUALS-V189: 4","LIVE-RESIDUALS-V188: 4","LIVE-RESIDUALS-V187: 4","LIVE-RESIDUALS-V186: 4","LIVE-RESIDUALS-V185: 4","LIVE-RESIDUALS-V184: 4","LIVE-RESIDUALS-V183: 4","LIVE-RESIDUALS-V182: 4","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "tmp/phase-hangsynth203","logs/phase-hangsynth203-*.log","logs/phase-hangsynth203-probe.log","tmp/phase-hangsynth202","logs/phase-hangsynth202-*",
 "PITGATE51-folded effect","DEVSESS54-folded effect","PHOTOREC52 effect","RELEASE264 effect","STOCKREADY56-folded effect","STOCKSESS55-folded effect","PITGATE51 effect","RELEASE262 effect","PHOTOREC51-folded effect","PHONEREADY53-folded effect","STOCKREADY56 effect","RELEASE260 effect","PITGATE50-folded effect","DEVSESS53-folded effect","PHOTOREC51 effect","STOCKREADY55-carried effect","STOCKSESS54-carried effect","PHOTOREC50-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PITGATE51-folded-v203","DEVSESS54-folded-v203","PHOTOREC52-snapshot-or-absent","RELEASE264-snapshot-or-absent","STOCKREADY56-folded-v202","STOCKSESS55-folded-v202","PITGATE51-snapshot-or-absent","RELEASE262-snapshot-or-absent","PHOTOREC51-folded-v201","PHONEREADY53-folded-v201","STOCKREADY56-snapshot-or-absent","RELEASE260-snapshot-or-absent","PITGATE50-folded-v200","DEVSESS53-folded-v200","PHOTOREC51-snapshot-or-absent","RELEASE259-snapshot-or-absent","STOCKREADY55-folded-v199","STOCKSESS54-folded-v199","PITGATE50-snapshot-or-absent-v199","RELEASE257-snapshot-or-absent-v199",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["DEVSESS54-FOLDED-V202","PHOTOREC52-FOLDED-V203","RELEASE264-FOLDED-V203","STOCKREADY56-FOLDED-V203","STOCKSESS55-FOLDED-V203","PITGATE50-FOLDED-V203","DEVSESS53-FOLDED-V203","PITGATE50-FOLDED-V199","DEVSESS53-FOLDED-V199","PHOTOREC51-FOLDED-V200","PHONEREADY53-FOLDED-V200","PITGATE50-FOLDED-V201","DEVSESS53-FOLDED-V201","STOCKREADY56-FOLDED-V201","STOCKSESS55-FOLDED-V201","PITGATE51-FOLDED-V202","RELEASE262-FOLDED-V202","PHOTOREC51-FOLDED-V202","PHONEREADY53-FOLDED-V202","RELEASE260-FOLDED-V201","RELEASE259-FOLDED-V201","STOCKREADY55-FOLDED-V200","STOCKSESS54-FOLDED-V200","PHOTOREC50-FOLDED-V201","PHONEREADY52-FOLDED-V201"]:
        if bad in t: errs.append(f"BAD token at v203 (folded/carried mislabel): {bad}")
    if t.count("| D203-01 |")!=1: errs.append(f"D203-01 rows={t.count('| D203-01 |')} want 1")
    if t.count("| D203-02 |")!=1: errs.append(f"D203-02 rows={t.count('| D203-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    for name in ["PITGATE51","DEVSESS54","PHOTOREC52","RELEASE264"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    if "RELEASE260-AUDIT.md` ABSENT at snapshot" not in t: errs.append("RELEASE260 ABSENT-at-v201 statement missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v202 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def livecheck(name,toks):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}"); return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        livecheck("PITGATE50-AUDIT.md",["Flash STOP unchanged","389B","size=389","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","084b8602c93b7afb3c05d294901737e15c15b150","084b860","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        livecheck("DEVSESS53-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","084b8602c93b7afb3c05d294901737e15c15b150","084b860","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","389B","size=389","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","F = 4096","APPLICABLE-4096","BOOT_bytes = parsed_int × F","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","1564672","PIT-BOOT-OVERSIZE","measured-dump-governs","PHOTO-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585","c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"])
        livecheck("PITGATE51-AUDIT.md",["Flash STOP unchanged","389B","size=389","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","084b8602c93b7afb3c05d294901737e15c15b150","084b860","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE","Gate: image size must be ≤ BOOT size else STOP — do not flash.","mtime_ns=1797012606081462440"])
        livecheck("DEVSESS54-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","51b5981fc18f32f29436e2dc46e14815040d69a4","51b5981","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c","5a3fd42a9b6881da75b1e794daf1f53ade8be223","5a3fd42","084b8602c93b7afb3c05d294901737e15c15b150","084b860","3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f","389B rc2 STOP MATCH","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","1517568","16384 × 4096 = 67108864","F = 4096","APPLICABLE-4096","BOOT_bytes = parsed_int × F","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","PIT-BOOT-OVERSIZE","measured-dump-governs","PHOTO-CURRENT"])
        livecheck("PHOTOREC51-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","5a3fd42a9b6881da75b1e794daf1f53ade8be223","5a3fd42","48 lines","gaps-not-stale","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","BOOT-SIZE-NOT-FOUND","67108864","1564672","out/Mu-a71-boot12-fd12.img"])
        livecheck("PHONEREADY53-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","52 lines","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","slot readiness 2/4","CP-PRESENT: NO","1517568","BOOT-SIZE-NOT-FOUND","67108864","size=389","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c","084b8602c93b7afb3c05d294901737e15c15b150","084b860","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","PHOTO-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","SPEC-CURRENT","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e"])
        livecheck("STOCKREADY56-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c","1517568","≤ BOOT","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a"])
        livecheck("STOCKSESS55-AUDIT.md",["SPEC-CURRENT","STALE: 0","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STOP until supplied","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","5a3fd42a9b6881da75b1e794daf1f53ade8be223","5a3fd42","1517568","≤ BOOT","RUNBOOK-CURRENT"])
        for snap in ["PHOTOREC52-AUDIT.md","RELEASE264-AUDIT.md"]:
            rp=ROOT/snap
            print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: {snap} (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
    return errs
def cleanup_scratch():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
def main():
    seed="--seed" in sys.argv
    if seed:
        SCRATCH.mkdir(parents=True,exist_ok=True)
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        copy=SCRATCH/AUDIT.name
        txt=AUDIT.read_text(encoding="utf-8").replace("PASS-L5","PASS-L9")
        copy.write_text(txt,encoding="utf-8")
        errs=validate(copy,live=False)
        after=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        if before!=after: errs.append("production audit changed during seed")
        print(f"SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged={before==after}")
        cleanup_scratch()
        if errs:
            print(f"RESULT FAIL (expected seed): {len(errs)} checks failed")
            for e in errs[:20]: print("FAIL",e)
            return 1
        print("RESULT PASS seed-unexpected"); return 0
    errs=validate(AUDIT,live=True)
    cleanup_scratch()
    if errs:
        print(f"RESULT FAIL: {len(errs)} checks failed")
        for e in errs[:40]: print("FAIL",e)
        return 1
    print("RESULT PASS"); return 0
if __name__=="__main__":
    sys.exit(main())
