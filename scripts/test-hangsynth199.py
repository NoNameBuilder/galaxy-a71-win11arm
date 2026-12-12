#!/usr/bin/env python3
"""test-hangsynth199.py — stdlib harness for acpi/HANGSYNTH199-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth199.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH199_AUDIT", ROOT/"acpi/HANGSYNTH199-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH198-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth199"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","PHOTO-STALE","RUNBOOK-CURRENT","RUNBOOK-STALE","SPEC-CURRENT","SPEC-STALE",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest stockready closure words at v199","fold newest stocksess closure words at v199","PHOTOREC50-or-absent","PHONEREADY52-or-absent","STOCKREADY55-or-absent","STOCKSESS54-or-absent","PITGATE50-or-absent","RELEASE257-or-absent","RELEASE256-or-absent","PITGATE49-or-absent","DEVSESS52-or-absent","RELEASE253-or-absent","STOCKREADY54-or-absent","STOCKSESS53-or-absent","RELEASE250-or-absent","PHOTOREC49-or-absent","PHONEREADY51-or-absent","RELEASE249-or-absent","PITGATE48-or-absent","DEVSESS51-or-absent","STOCKREADY53-or-absent","STOCKSESS52-or-absent","PHOTOREC48-or-absent","PHONEREADY50-or-absent","PITGATE47-or-absent","STOCKREADY52-or-absent","STOCKSESS51-or-absent",
 "STOCKREADY55-FOLDED-V199-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS54-FOLDED-V199-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC50-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY52-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE49-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS52-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY54-FOLDED-V196-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS53-FOLDED-V196-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC49-FOLDED-V195-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY51-FOLDED-V195-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE48-FOLDED-V194-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS51-FOLDED-V194-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY53-FOLDED-V193-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS52-FOLDED-V193-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC48-FOLDED-V192-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY50-FOLDED-V192-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE47-FOLDED-V191-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY52-FOLDED-V190-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS51-FOLDED-V190-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY55 at v199","version folded STOCKSESS54 at v199","versions folded STOCKREADY55-at-v199+STOCKSESS54-at-v199","version folded PHOTOREC50 at v198","version folded PHONEREADY52 at v198","versions folded PHOTOREC50-at-v198+PHONEREADY52-at-v198","version folded PITGATE49 at v197","version folded DEVSESS52 at v197","versions folded PITGATE49-at-v197+DEVSESS52-at-v197","version folded STOCKREADY54 at v196","version folded STOCKSESS53 at v196","version folded PHOTOREC49 at v195","version folded PHONEREADY51 at v195","version folded PITGATE48 at v194","version folded DEVSESS51 at v194","version folded STOCKREADY53 at v193","version folded STOCKSESS52 at v193","version folded PHOTOREC48 at v192","version folded PHONEREADY50 at v192","version folded PITGATE47 at v191","version folded STOCKREADY52 at v190","version folded STOCKSESS51 at v190",
 "STOCKREADY55 folded v199 D199-01","STOCKSESS54 folded v199 D199-02","D199-01","D199-02","PHOTOREC50 folded v198 D198-01","PHONEREADY52 folded v198 D198-02","D198-01","D198-02","PITGATE49 folded v197 D197-01","DEVSESS52 folded v197 D197-02","D197-01","D197-02","D196-01","D196-02","D195-01","D195-02","D194-01","D194-02","D193-01","D193-02","D192-01","D192-02","D191-01","D191-02","D190-01","D190-02","D189-01","D189-02","D188-01","D188-02",
 "STOCKREADY54-AUDIT.md","test-stockready54.py","11456 B","164 lines","RUNBOOK-CURRENT","STALE: 0","42 lines","SUPPLY-SOURCE-FOUND","23b1aab30056216d645b9d2b0308b74334e4c622","23b1aab","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","BL-PRESENT: YES","AP-PRESENT: YES","CP-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND",
 "STOCKSESS53-AUDIT.md","test-stocksess53.py","17516 B","234 lines","SPEC-CURRENT","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","STOP until supplied",
 "PITGATE49-AUDIT.md","test-pitgate49.py","9621 B","193 lines","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","PIT-BOOT-OVERSIZE","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "DEVSESS52-AUDIT.md","test-devsess52.py","21606 B","179 lines","SPEC-CURRENT","084b8602c93b7afb3c05d294901737e15c15b150","084b860","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","F = 4096","BOOT_bytes = parsed_int × F","389B","size=389","mtime_ns=1797012606081462440",
 "PHOTOREC50-AUDIT.md","test-photorec50.py","12692 B","143 lines","7564 B","PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","gaps-not-stale","PHOTOREC50-AUDIT.md` PRESENT at snapshot","PHONEREADY52-AUDIT.md` PRESENT at snapshot",
  "PHONEREADY52-AUDIT.md","test-phoneready52.py","11837 B","140 lines","11637 B","RUNBOOK-CURRENT","RUNBOOK-STALE","52 lines","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","PHONEREADY52-AUDIT.md` PRESENT at snapshot","STOCKREADY55-AUDIT.md` PRESENT at snapshot","STOCKSESS54-AUDIT.md` PRESENT at snapshot","PITGATE50-AUDIT.md` PRESENT at snapshot","RELEASE257-AUDIT.md` PRESENT at snapshot","RELEASE256-AUDIT.md` PRESENT at snapshot","STOCKREADY55-AUDIT.md","test-stockready55.py","7834 B","103 lines","6375 B","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","RELEASE256-AUDIT.md","test-release256.py","RELEASE256-or-absent","STOCKREADY55-or-absent",
 "RELEASE253-AUDIT.md","test-release253.py","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7","RELEASE256-AUDIT.md` PRESENT at snapshot","RELEASE250-AUDIT.md","test-release250.py","152 lines","RELEASE250-AUDIT.md` PRESENT at snapshot",
 "PHOTOREC49-AUDIT.md","test-photorec49.py","12506 B","140 lines","48 lines","gaps-not-stale","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","out/Mu-a71-boot12-fd12.img","5b82dc20…ae5db15",
 "PHONEREADY51-AUDIT.md","test-phoneready51.py","11301 B","133 lines","52 lines","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1",
 "PITGATE48-AUDIT.md","test-pitgate48.py","11293 B","223 lines","8848 B","F = 4096","BOOT_bytes = parsed_int × F",
 "DEVSESS51-AUDIT.md","test-devsess51.py","21298 B","175 lines","7337 B","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82",
 "PHOTOREC48-AUDIT.md","test-photorec48.py","12203 B","PHONEREADY50-AUDIT.md","test-phoneready50.py","10892 B",
 "113174 B","280 lines","23102 B","HANGSYNTH198-AUDIT.md","test-hangsynth198.py","HANGSYNTH199-AUDIT.md","test-hangsynth199.py","9152 B","185 lines","7900 B","29756 B","17766 B","240 lines","11291 B","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","PITGATE50-AUDIT.md","test-pitgate50.py","RELEASE257-AUDIT.md","STOCKSESS54-AUDIT.md","test-stocksess54.py",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","67108864","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
 "1517568","PIT-BOOT-OVERSIZE","≤ BOOT",
 "count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`","count 6 `STALE`","count 8 `stale`","no stale token there to quote there",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V199: 4","LIVE-RESIDUALS-V198: 4","LIVE-RESIDUALS-V197: 4","LIVE-RESIDUALS-V196: 4","LIVE-RESIDUALS-V195: 4","LIVE-RESIDUALS-V194: 4","LIVE-RESIDUALS-V193: 4","LIVE-RESIDUALS-V192: 4","LIVE-RESIDUALS-V191: 4","LIVE-RESIDUALS-V190: 4","LIVE-RESIDUALS-V189: 4","LIVE-RESIDUALS-V188: 4","LIVE-RESIDUALS-V187: 4","LIVE-RESIDUALS-V186: 4","LIVE-RESIDUALS-V185: 4","LIVE-RESIDUALS-V184: 4","LIVE-RESIDUALS-V183: 4","LIVE-RESIDUALS-V182: 4","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth199","logs/phase-hangsynth199-*.log","logs/phase-hangsynth199-probe.log",
 "STOCKREADY55-folded effect","STOCKSESS54-folded effect","PITGATE50 effect","RELEASE257 effect","STOCKSESS54 effect","PHOTOREC50-folded effect","PHONEREADY52-folded effect","STOCKREADY55 effect","RELEASE256 effect","STOCKREADY54-carried effect","STOCKREADY54 effect","STOCKSESS53-carried effect","STOCKSESS53 effect","PITGATE49-carried effect","PITGATE49 effect","DEVSESS52-carried effect","DEVSESS52 effect","PHOTOREC50 effect","RELEASE253-carried effect","RELEASE253-carried effect","RELEASE250-carried effect","PHOTOREC49-carried effect","PHOTOREC49 effect","PHONEREADY51-carried effect","PHONEREADY51 effect","PITGATE48-carried effect","DEVSESS51-carried effect","STOCKREADY53-carried effect","STOCKREADY53 effect","STOCKSESS52-carried effect","PHOTOREC48-carried effect","PHONEREADY50-carried effect","PITGATE47-carried effect","DEVSESS50-carried effect","STOCKREADY52-carried effect","STOCKSESS51-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY55-folded-v199","STOCKSESS54-folded-v199","PITGATE50-snapshot-or-absent","RELEASE257-snapshot-or-absent","PHOTOREC50-folded-v198","PHONEREADY52-folded-v198","STOCKREADY55-snapshot-or-absent","RELEASE256-snapshot-or-absent","PITGATE49-folded-v197","DEVSESS52-folded-v197","PHOTOREC50-snapshot-or-absent-v197","RELEASE253-snapshot-or-absent","STOCKREADY54-folded-v196","STOCKSESS53-folded-v196","RELEASE250-snapshot-or-absent","PHOTOREC49-folded-v195","PHONEREADY51-folded-v195","PITGATE48-folded-v194","DEVSESS51-folded-v194","STOCKREADY53-folded-v193","STOCKSESS52-folded-v193","PHOTOREC48-folded-v192","PHONEREADY50-folded-v192","PITGATE47-folded-v191","STOCKREADY52-folded-v190","STOCKSESS51-folded-v190",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["STOCKREADY55-FOLDED-V198","STOCKSESS54-FOLDED-V198","PHOTOREC50-FOLDED-V199","PHONEREADY52-FOLDED-V199","PITGATE50-FOLDED-V199","RELEASE257-FOLDED-V199","RELEASE256-FOLDED-V199","PITGATE49-FOLDED-V199","DEVSESS52-FOLDED-V199","STOCKREADY54-FOLDED-V199","STOCKSESS53-FOLDED-V199","RELEASE253-FOLDED-V199","PHOTOREC49-FOLDED-V199","PHONEREADY51-FOLDED-V199","PITGATE48-FOLDED-V199","DEVSESS51-FOLDED-V199","STOCKREADY53-FOLDED-V199","STOCKSESS52-FOLDED-V199"]:
        if bad in t: errs.append(f"BAD token at v199 (folded/carried mislabel): {bad}")
    if t.count("| D199-01 |")!=1: errs.append(f"D199-01 rows={t.count('| D199-01 |')} want 1")
    if t.count("| D199-02 |")!=1: errs.append(f"D199-02 rows={t.count('| D199-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    for name in ["STOCKREADY55","STOCKSESS54","PITGATE50","RELEASE257"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    if "RELEASE257-AUDIT.md` PRESENT at snapshot" not in t: errs.append("RELEASE257 PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v198 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def livecheck(name,toks):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}")
            return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        livecheck("STOCKREADY54-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","SUPPLY-SOURCE-FOUND","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","23b1aab30056216d645b9d2b0308b74334e4c622","23b1aab","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","5853721210","50958440","BL-PRESENT: YES","AP-PRESENT: YES","CP-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","1517568"])
        livecheck("STOCKSESS53-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","23b1aab30056216d645b9d2b0308b74334e4c622","23b1aab","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","RUNBOOK-CURRENT","STALE: 0","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","STOP until supplied","1517568"])
        livecheck("PITGATE49-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        livecheck("DEVSESS52-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","084b8602c93b7afb3c05d294901737e15c15b150","084b860","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","F = 4096","APPLICABLE-4096","BOOT_bytes = parsed_int × F","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","1564672","PIT-BOOT-OVERSIZE","measured-dump-governs","PHOTO-CURRENT","6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"])
        livecheck("PHOTOREC50-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","084b8602c93b7afb3c05d294901737e15c15b150","084b860","48 lines","gaps-not-stale","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","BOOT-SIZE-NOT-FOUND","67108864","1564672","out/Mu-a71-boot12-fd12.img"])
        livecheck("PHONEREADY52-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","SPEC-CURRENT","PHOTO-CURRENT","084b8602c93b7afb3c05d294901737e15c15b150","084b860","23b1aab30056216d645b9d2b0308b74334e4c622","23b1aab","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1","52 lines","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","1517568","BOOT-SIZE-NOT-FOUND","67108864","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
        livecheck("STOCKREADY55-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","42 lines","SUPPLY-SOURCE-FOUND","SPEC-CURRENT","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","084b8602c93b7afb3c05d294901737e15c15b150","084b860","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","23b1aab30056216d645b9d2b0308b74334e4c622","23b1aab","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","BL-PRESENT: YES","AP-PRESENT: YES","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","1517568"])
        livecheck("STOCKSESS54-AUDIT.md",["SPEC-CURRENT","STALE: 0","RUNBOOK-CURRENT","42 lines","SUPPLY-SOURCE-FOUND","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","084b8602c93b7afb3c05d294901737e15c15b150","084b860","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","23b1aab30056216d645b9d2b0308b74334e4c622","23b1aab","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","STOP until supplied","1517568"])
        livecheck("PITGATE50-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","675777aca4a5e95bbbb20a860ea43317ce3c2fcd","675777a","084b8602c93b7afb3c05d294901737e15c15b150","084b860","b05a20147283bc93b26ea093abdf3135f4655439","b05a201","7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        for snap in ["RELEASE257-AUDIT.md"]:
            rp=ROOT/snap
            print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: {snap} (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
            if rp.exists():
                print(f"snapshot-or-absent PRESENT: {snap} (live tokens not asserted; snapshot-only)")
        livecheck("PHOTOREC49-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","48 lines","gaps-not-stale","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","BOOT-SIZE-NOT-FOUND","67108864","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","out/Mu-a71-boot12-fd12.img","1564672"])
        livecheck("PHONEREADY51-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","SPEC-CURRENT","PHOTO-CURRENT","52 lines","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","23b1aab30056216d645b9d2b0308b74334e4c622","23b1aab","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","BOOT-SIZE-NOT-FOUND","67108864","1517568","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","STALE: 0"])
        livecheck("PITGATE48-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE"])
        livecheck("DEVSESS51-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","F = 4096","BOOT_bytes = parsed_int × F","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","1564672","PIT-BOOT-OVERSIZE"])
        livecheck("STOCKREADY53-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4"])
        livecheck("STOCKSESS52-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","STOP until supplied","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","5853721210","50958440"])
        livecheck("PHOTOREC48-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","SPEC-CURRENT","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","gaps-not-stale","BOOT-SIZE-NOT-FOUND","67108864"])
        livecheck("PHONEREADY50-AUDIT.md",["RUNBOOK-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","BOOT-SIZE-NOT-FOUND","67108864"])
        livecheck("PITGATE47-AUDIT.md",["Flash STOP unchanged","389B","size=389","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","SPEC-CURRENT"])
        livecheck("DEVSESS50-AUDIT.md",["SPEC-CURRENT","22f5a8287764be60913a0e1199ef5286bfdf9cb9","389B","BOOT-SIZE-NOT-FOUND","67108864","F = 4096","BOOT_bytes = parsed_int × F"])
        livecheck("STOCKREADY52-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
        livecheck("STOCKSESS51-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","22f5a82","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4"])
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
