#!/usr/bin/env python3
"""test-hangsynth175.py — stdlib harness for acpi/HANGSYNTH175-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth175.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH175_AUDIT", ROOT/"acpi/HANGSYNTH175-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH174-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth175"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKREADY47 RUNBOOK-CURRENT probe `cf409d2e149c0891a872f258aa3ba640863dab27` short `cf409d2`; STOCKSESS45 SPEC-CURRENT probe `e49d1e39c00f724de7ab3d487144a3ec11a6e409` short `e49d1e3`; flash STOP unchanged; stale quoted if any)",
 "fold newest stockready closure words at v175","fold newest stocksess closure words at v175","STOCKREADY47-or-absent","RELEASE216-or-absent","RUNBOOK-CURRENT` if present",
 "STOCKREADY47-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS45-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC42-FOLDED-V174-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY44-FOLDED-V174-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE41-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS44-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY46-FOLDED-V172-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS45-FOLDED-V172-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC41-FOLDED-V171-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY43-FOLDED-V171-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE40-FOLDED-V170-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS43-FOLDED-V170-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY45-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS44-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY47 at v175","version folded STOCKSESS45 at v175","versions folded STOCKREADY47-at-v175+STOCKSESS45-at-v175","version folded PHOTOREC42 at v174","version folded PHONEREADY44 at v174","versions folded PHOTOREC42-at-v174+PHONEREADY44-at-v174","version folded PITGATE41 at v173","version folded DEVSESS44 at v173","versions folded PITGATE41-at-v173+DEVSESS44-at-v173","version folded STOCKREADY46 at v172","version folded STOCKSESS45 at v172","version folded PHOTOREC41 at v171","version folded PHONEREADY43 at v171","version folded PITGATE40 at v170","version folded DEVSESS43 at v170","version folded STOCKREADY45 at v169","version folded STOCKSESS44 at v169","version folded PHOTOREC40 at v168","version folded PHONEREADY42 at v168","version folded PITGATE39 at v167","version folded DEVSESS42 at v167","version folded STOCKREADY44 at v166","version folded STOCKSESS42 at v166","version folded PHOTOREC39 at v165","version folded PHONEREADY41 at v165",
 "STOCKREADY47 folded v175 D175-01","STOCKSESS45 folded v175 D175-02","D175-01","D175-02","PHOTOREC42 folded v174 D174-01","PHONEREADY44 folded v174 D174-02","D174-01","D174-02","PITGATE41 folded v173 D173-01","DEVSESS44 folded v173 D173-02","D173-01","D173-02","STOCKREADY46 folded v172 D172-01","STOCKSESS45 folded v172 D172-02","D172-01","D172-02","PHOTOREC41 folded v171 D171-01","PHONEREADY43 folded v171 D171-02","D171-01","D171-02","PITGATE40 folded v170 D170-01","DEVSESS43 folded v170 D170-02","D170-01","D170-02","STOCKREADY45 folded v169 D169-01","STOCKSESS44 folded v169 D169-02","D169-01","D169-02","PHOTOREC40 folded v168 D168-01","PHONEREADY42 folded v168 D168-02","D168-01","D168-02","PITGATE39 folded v167 D167-01","DEVSESS42 folded v167 D167-02","D167-01","D167-02","STOCKREADY44 folded v166 D166-01","STOCKSESS42 folded v166 D166-02","D166-01","D166-02","PHOTOREC39 folded v165 D165-01","PHONEREADY41 folded v165 D165-02","D165-01","D165-02","PITGATE38 folded v164 D164-01","DEVSESS41 folded v164 D164-02","D164-01","D164-02","D163-01","D163-02","D162-01","D162-02","D161-01","D161-02","D160-01","D160-02","D159-01","D159-02","D158-01","D158-02",
 "STOCKREADY47-AUDIT.md","test-stockready47.py","10054 B","138 lines","9729 B","STOCKSESS45-AUDIT.md","test-stocksess45.py","15289 B","201 lines","11323 B","RELEASE216-AUDIT.md","30602 B","150 lines","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7",
 "PHOTOREC42-AUDIT.md","test-photorec42.py","12491 B","139 lines","7495 B","PHONEREADY44-AUDIT.md","test-phoneready44.py","13241 B","163 lines","11984 B","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","5052183091236757247c70d546acdd4816f83e7a","5052183","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","AP-PRESENT: YES","BL-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","STOP until supplied","STALE: 0",
 "a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","4724 B","0 stale tokens","gaps-not-stale","PHOTO-STALE","0 stale DEVSESS1 core tokens","No STALE DEVSESS1 token to list",
 "48c0dff12bbf47398384741b8a6b48fd0dbf271b","48c0dff","812d238c0b2a8b1291003bcd96236df9684fac51","812d238",
 "PITGATE41-AUDIT.md","test-pitgate41.py","9312 B","186 lines","7998 B","DEVSESS44-AUDIT.md","test-devsess44.py","20744 B","169 lines","7215 B","STOCKREADY46-AUDIT.md","test-stockready46.py","9594 B","130 lines","9493 B","PHOTOREC41-AUDIT.md","test-photorec41.py","12280 B","135 lines","7404 B","PHONEREADY43-AUDIT.md","test-phoneready43.py","13128 B","162 lines","11844 B","PITGATE40-AUDIT.md","test-pitgate40.py","9719 B","193 lines","8176 B","DEVSESS43-AUDIT.md","test-devsess43.py","20497 B","166 lines","7117 B","STOCKREADY45-AUDIT.md","STOCKSESS44-AUDIT.md","PHOTOREC40-AUDIT.md","PHONEREADY42-AUDIT.md","RELEASE214-AUDIT.md","test-release214.py","29411 B","14596 B",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "count 11 `STALE`","count 9 `STALE`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 1 `stale`","count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","no stale token there to quote there",
 "No STALE token found","STALE list: none","no STALE token found","STALE list: empty","not SPEC-STALE","RUNBOOK-STALE","SPEC-STALE","PHOTO-STALE",
 "71560 B","259 lines","19747 B","HANGSYNTH174-AUDIT.md","test-hangsynth174.py",
 "HANGSYNTH175-AUDIT.md","test-hangsynth175.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","LIVE-RESIDUALS-V172: 4","LIVE-RESIDUALS-V171: 4","LIVE-RESIDUALS-V170: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth175","logs/phase-hangsynth175-*.log","logs/phase-hangsynth175-probe.log","STOCKREADY47-folded effect","STOCKSESS45-folded effect","STOCKREADY47 effect","STOCKSESS45 effect","PHOTOREC42-carried effect","PHONEREADY44-carried effect","PHOTOREC42 effect","PHONEREADY44 effect","PITGATE41-carried effect","DEVSESS44-carried effect","PITGATE41 effect","DEVSESS44 effect","STOCKREADY46-carried effect","STOCKSESS45-carried effect","STOCKREADY46 effect","PHOTOREC41-carried effect","PHONEREADY43-carried effect","PHOTOREC41 effect","PHONEREADY43 effect","PITGATE40-carried effect","DEVSESS43-carried effect","PITGATE40 effect","DEVSESS43 effect","STOCKREADY45-carried effect","STOCKSESS44-carried effect","STOCKREADY45 effect","STOCKSESS44 effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY47-folded-v175","STOCKSESS45-folded-v175","RELEASE216-snapshot-or-absent","PHOTOREC42-carried-v174","PHONEREADY44-carried-v174","RELEASE214-carried-v174","PHOTOREC42-folded-v174","PHONEREADY44-folded-v174","PITGATE41-carried-v173","DEVSESS44-carried-v173","PITGATE41-folded-v173","DEVSESS44-folded-v173","STOCKREADY46-carried-v172","STOCKSESS45-carried-v172","STOCKREADY46-folded-v172","STOCKSESS45-folded-v172","PHOTOREC41-carried-v171","PHONEREADY43-carried-v171","PHOTOREC41-folded-v171","PHONEREADY43-folded-v171","PITGATE40-carried-v170","DEVSESS43-carried-v170","PITGATE40-folded-v170","DEVSESS43-folded-v170","STOCKREADY45-carried-v169","STOCKSESS44-carried-v169","STOCKREADY45-folded-v169","STOCKSESS44-folded-v169","PHOTOREC40-carried-v168","PHONEREADY42-carried-v168","PHOTOREC40-folded-v168","PHONEREADY42-folded-v168","PITGATE39-carried-v167","DEVSESS42-carried-v167","STOCKREADY44-carried-v166","STOCKSESS42-carried-v166","PHOTOREC39-carried-v165","PHONEREADY41-carried-v165","PITGATE38-carried-v164","DEVSESS41-carried-v164","STOCKREADY43-carried-v163","STOCKSESS41-carried-v163","PHOTOREC38-carried-v162","PHONEREADY40-carried-v162","PITGATE37-carried-v161","DEVSESS40-carried-v161","STOCKREADY42-carried-v160","STOCKSESS40-carried-v160","PHOTOREC37-carried-v159","PHONEREADY39-carried-v159","PITGATE36-carried-v158","DEVSESS39-carried-v158","PHOTOREC36-carried-v156","PHONEREADY38-carried-v156",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE216-FOLDED","PHOTOREC42-FOLDED-V175","PHONEREADY44-FOLDED-V175","PITGATE41-FOLDED-V175","DEVSESS44-FOLDED-V175","STOCKREADY46-FOLDED-V175","STOCKREADY47-FOLDED-V174","STOCKSESS45-FOLDED-V174","PHOTOREC41-FOLDED-V175","PHONEREADY43-FOLDED-V175","PITGATE40-FOLDED-V175","DEVSESS43-FOLDED-V175","STOCKREADY45-FOLDED-V175","STOCKSESS44-FOLDED-V175","RELEASE214-FOLDED-V175"]:
        if bad in t: errs.append(f"BAD token at v175 (snapshot/carried only): {bad}")
    if t.count("| D175-01 |")!=1: errs.append(f"D175-01 rows={t.count('| D175-01 |')} want 1")
    if t.count("| D175-02 |")!=1: errs.append(f"D175-02 rows={t.count('| D175-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "RELEASE216-AUDIT.md` PRESENT at first probe" not in t: errs.append("RELEASE216 PRESENT-at-first-probe statement missing")
    if "STOCKREADY47-AUDIT.md` PRESENT at snapshot" not in t: errs.append("STOCKREADY47 PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v174 §5 verbatim")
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
        livecheck("STOCKREADY47-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","5052183091236757247c70d546acdd4816f83e7a","5052183","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","No STALE token found","STALE list: none","Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).","SPEC-CURRENT"])
        livecheck("STOCKSESS45-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","RUNBOOK-CURRENT","STALE: 0","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","5052183091236757247c70d546acdd4816f83e7a","5052183","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","slot readiness 2/4","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","STOP until supplied","No STALE token found","STALE list: none"])
        rp=ROOT/"RELEASE216-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE216-AUDIT.md (snapshot §0 only, never folded)")
        livecheck("PHOTOREC42-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","0 stale tokens","gaps-not-stale","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","67108864","1564672"])
        livecheck("PHONEREADY44-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","no STALE token found","STALE list: empty","STALE: 0","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","5052183091236757247c70d546acdd4816f83e7a","5052183","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","4724 B","PHOTO-CURRENT","SPEC-CURRENT","a054e7cbd894af1e6326720647ec171a6dc00c55","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","slot readiness 2/4","size=389","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs","1517568"])
        livecheck("PITGATE41-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","SPEC-CURRENT","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","PIT-BOOT-OVERSIZE","parsed_int","BOOT_bytes = parsed_int × F","1488896","1517568","1533952","1542144","1564672","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        livecheck("DEVSESS44-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","PIT-BOOT-OVERSIZE","parsed_int","BOOT_bytes = parsed_int × F","0 stale DEVSESS1 core tokens","DEVSESS1 token to list"])
        livecheck("STOCKREADY46-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","5052183091236757247c70d546acdd4816f83e7a","5052183","b8c0526d6b57ea861315a1d973c8a16d2bd278f4","b8c0526","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","No STALE token found","STALE list: none"])
        livecheck("PHOTOREC41-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","0 stale tokens","gaps-not-stale","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","67108864","1564672"])
        livecheck("PHONEREADY43-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","no STALE token found","STALE list: empty","STALE: 0","5052183091236757247c70d546acdd4816f83e7a","5052183","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6","PHOTO-CURRENT","SPEC-CURRENT","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","4724 B","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","slot readiness 2/4","size=389","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568"])
        livecheck("PITGATE40-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","SPEC-CURRENT","812d238c0b2a8b1291003bcd96236df9684fac51","812d238","48c0dff12bbf47398384741b8a6b48fd0dbf271b","48c0dff","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","PIT-BOOT-OVERSIZE","parsed_int","BOOT_bytes = parsed_int × F","1488896","1517568","1533952","1542144","1564672"])
        livecheck("DEVSESS43-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6","48c0dff12bbf47398384741b8a6b48fd0dbf271b","48c0dff","812d238c0b2a8b1291003bcd96236df9684fac51","812d238","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","PIT-BOOT-OVERSIZE","parsed_int","BOOT_bytes = parsed_int × F","0 stale DEVSESS1 core tokens"])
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
