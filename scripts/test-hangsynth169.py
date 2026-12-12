#!/usr/bin/env python3
"""test-hangsynth169.py — stdlib harness for acpi/HANGSYNTH169-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth169.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH169_AUDIT", ROOT/"acpi/HANGSYNTH169-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH168-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth169"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKREADY45 RUNBOOK-CURRENT probe `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` short `b8c0526`; STOCKSESS44 SPEC-CURRENT probe `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` short `b8c0526`; flash STOP unchanged; stale quoted if any)",
 "fold newest stockready closure words at v169","fold newest stocksess closure words at v169",
 "STOCKREADY45-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS44-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE39-FOLDED-V167-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS42-FOLDED-V167-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY44-FOLDED-V166-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS42-FOLDED-V166-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY45 at v169","version folded STOCKSESS44 at v169","versions folded STOCKREADY45-at-v169+STOCKSESS44-at-v169","version folded PHOTOREC40 at v168","version folded PHONEREADY42 at v168","PHOTOREC40+PHONEREADY42 folded v168 carried","version folded PITGATE39 at v167","version folded DEVSESS42 at v167","version folded STOCKREADY44 at v166","version folded STOCKSESS42 at v166",
 "STOCKREADY45 folded v169 D169-01","STOCKSESS44 folded v169 D169-02","D169-01","D169-02","PHOTOREC40 folded v168 D168-01","PHONEREADY42 folded v168 D168-02","D168-01","D168-02","PITGATE39 folded v167 D167-01","DEVSESS42 folded v167 D167-02","D167-01","D167-02","STOCKREADY44 folded v166 D166-01","STOCKSESS42 folded v166 D166-02","D166-01","D166-02","PHOTOREC39 folded v165 D165-01","PHONEREADY41 folded v165 D165-02","D165-01","D165-02","PITGATE38 folded v164 D164-01","DEVSESS41 folded v164 D164-02","D164-01","D164-02","D163-01","D163-02","D162-01","D162-02","D161-01","D161-02","D160-01","D160-02","D159-01","D159-02","D158-01","D158-02",
 "STOCKREADY45-AUDIT.md","test-stockready45.py","9593 B","128 lines","9489 B","STOCKSESS44-AUDIT.md","test-stocksess44.py","14949 B","195 lines","11189 B","RELEASE208-AUDIT.md","test-release208.py","31372 B","153 lines","15289 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5",
 "b8c0526d6b57ea861315a1d973c8a16d2bd278f4","b8c0526","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","a46b3071d168a57264537c157d3ee805ef354f69","a46b307","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","gaps-not-stale","PHOTO-STALE","RUNBOOK-STALE","SPEC-STALE",
 "STOCKREADY44-AUDIT.md","test-stockready44.py","9243 B","121 lines","9426 B","STOCKSESS42-AUDIT.md","test-stocksess42.py","14448 B","186 lines","10941 B",
 "PHOTOREC40-AUDIT.md","test-photorec40.py","12337 B","136 lines","7411 B","PHONEREADY42-AUDIT.md","test-phoneready42.py","12609 B","154 lines","11399 B",
 "STALE: 0","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","BL-PRESENT: YES","SLOT-ORDER-PROVEN","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","STOP until supplied","No temporal slot order asserted",
 "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","389B","size=389","rc=2","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion",
 "count 0 `STALE`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 9 `STALE`","count 11 `STALE`","count 1 `stale`",
 "No STALE item live against","no STALE token found","STALE list: empty","No STALE token found","STALE list: none","not SPEC-STALE",
 "68341 B","247 lines","18102 B","HANGSYNTH168-AUDIT.md","test-hangsynth168.py","HANGSYNTH169-AUDIT.md","test-hangsynth169.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V169: 4","LIVE-RESIDUALS-V168: 4","LIVE-RESIDUALS-V167: 4","LIVE-RESIDUALS-V166: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth169","logs/phase-hangsynth169-*.log","logs/phase-hangsynth169-probe.log","STOCKREADY45-folded effect","STOCKSESS44-folded effect","STOCKREADY45 effect","STOCKSESS44 effect","PHOTOREC40-carried effect","PHONEREADY42-carried effect","PHOTOREC40 effect","PHONEREADY42 effect","STOCKREADY44 effect","STOCKSESS42 effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY45-folded-v169","STOCKSESS44-folded-v169","RELEASE208-snapshot","PHOTOREC40-carried-v168","PHONEREADY42-carried-v168","PHOTOREC40-folded-v168","PHONEREADY42-folded-v168","PITGATE39-carried-v167","DEVSESS42-carried-v167","PITGATE39-folded-v167","DEVSESS42-folded-v167","STOCKREADY44-folded-v166","STOCKSESS42-folded-v166","STOCKREADY44-carried-v166","STOCKSESS42-carried-v166","PHOTOREC39-carried-v165","PHONEREADY41-carried-v165","PITGATE38-carried-v164","DEVSESS41-carried-v164","STOCKREADY43-carried-v163","STOCKSESS41-carried-v163","PHOTOREC38-carried-v162","PHONEREADY40-carried-v162","PITGATE37-carried-v161","DEVSESS40-carried-v161","STOCKREADY42-carried-v160","STOCKSESS40-carried-v160","PHOTOREC37-carried-v159","PHONEREADY39-carried-v159","PITGATE36-carried-v158","DEVSESS39-carried-v158","PHOTOREC36-carried-v156","PHONEREADY38-carried-v156",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE208-FOLDED","STOCKREADY45-FOLDED-V168","STOCKSESS44-FOLDED-V168","PHOTOREC40-FOLDED-V169","PHONEREADY42-FOLDED-V169","STOCKREADY44-FOLDED-V169","STOCKSESS42-FOLDED-V169","PITGATE39-FOLDED-V169","DEVSESS42-FOLDED-V169"]:
        if bad in t: errs.append(f"BAD token at v168 (snapshot/carried only): {bad}")
    if t.count("| D169-01 |")!=1: errs.append(f"D169-01 rows={t.count('| D169-01 |')} want 1")
    if t.count("| D169-02 |")!=1: errs.append(f"D169-02 rows={t.count('| D169-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v168 §5 verbatim")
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
        livecheck("STOCKREADY45-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","b8c0526d6b57ea861315a1d973c8a16d2bd278f4","b8c0526","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","50958440","5853721210","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","No STALE token found","STALE list: none","RUNBOOK-STALE","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP"])
        livecheck("STOCKSESS44-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","b8c0526d6b57ea861315a1d973c8a16d2bd278f4","b8c0526","a46b3071d168a57264537c157d3ee805ef354f69","a46b307","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","No temporal slot order asserted","SUPPLY-SOURCE-FOUND","BL-PRESENT: YES","AP-PRESENT: YES","50958440","CP-PRESENT: NO","slot readiness 2/4","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","STOP until supplied","No STALE token found","STALE list: none","SPEC-STALE"])
        rp=ROOT/"RELEASE208-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE208-AUDIT.md")
        livecheck("PHOTOREC40-AUDIT.md",["PHOTO-CURRENT","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","PHOTO-STALE","gaps-not-stale","No STALE item live against","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","67108864"])
        livecheck("PHONEREADY42-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820","lines <=52 (got 52)","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","slot readiness 2/4","size=389","BOOT-SIZE-NOT-FOUND","67108864","no STALE token found","STALE list: empty","No STALE verbatim token to list","RUNBOOK-STALE"])
        livecheck("STOCKREADY44-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","No STALE token found","STALE list: none"])
        livecheck("STOCKSESS42-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","No temporal slot order asserted","SUPPLY-SOURCE-FOUND","BL-PRESENT: YES","AP-PRESENT: YES","50958440","CP-PRESENT: NO","slot readiness 2/4","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","STOP until supplied","No STALE token found","not SPEC-STALE","STALE list: none"])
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
