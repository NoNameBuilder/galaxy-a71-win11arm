#!/usr/bin/env python3
"""test-hangsynth166.py — stdlib harness for acpi/HANGSYNTH166-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth166.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH166_AUDIT", ROOT/"acpi/HANGSYNTH166-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH165-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth166"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKREADY44 RUNBOOK-CURRENT probe `b87a07d649c86db12d5c660d68a6fdccafe02101` short `b87a07d`; STOCKSESS42 SPEC-CURRENT probe `b87a07d649c86db12d5c660d68a6fdccafe02101` short `b87a07d`; flash STOP unchanged; stale quoted if any)",
 "fold newest stockready closure words at v166","fold newest stocksess closure words at v166",
 "STOCKREADY44-FOLDED-V166-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS42-FOLDED-V166-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC39-FOLDED-V165-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY41-FOLDED-V165-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE38-FOLDED-V164-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS41-FOLDED-V164-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY43-FOLDED-V163-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS41-FOLDED-V163-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY44 at v166","version folded STOCKSESS42 at v166","versions folded STOCKREADY44-at-v166+STOCKSESS42-at-v166","version folded PHOTOREC39 at v165","version folded PHONEREADY41 at v165","PHOTOREC39+PHONEREADY41 folded v165 carried","version folded PITGATE38 at v164","version folded DEVSESS41 at v164","version folded STOCKREADY43 at v163","version folded STOCKSESS41 at v163","version folded PHOTOREC38 at v162","version folded PHONEREADY40 at v162","version folded PITGATE37 at v161","version folded DEVSESS40 at v161","version folded STOCKREADY42 at v160","version folded STOCKSESS40 at v160","version folded PHOTOREC37 at v159","version folded PHONEREADY39 at v159","version folded PITGATE36 at v158","version folded DEVSESS39 at v158",
 "PHOTOREC39 folded v165 D165-01","PHONEREADY41 folded v165 D165-02","folded v165 D165-01","folded v165 D165-02","D165-01","D165-02","PITGATE38 folded v164 D164-01","DEVSESS41 folded v164 D164-02","D164-01","D164-02","STOCKREADY43 folded v163 D163-01","STOCKSESS41 folded v163 D163-02","D163-01","D163-02","PHOTOREC38 folded v162 D162-01","PHONEREADY40 folded v162 D162-02","D162-01","D162-02","PITGATE37 folded v161 D161-01","DEVSESS40 folded v161 D161-02","D161-01","D161-02","D160-01","D160-02","D159-01","D159-02","D158-01","D158-02",
 "PHOTOREC39-AUDIT.md","test-photorec39.py","13722 B","158 lines","7949 B",
 "PHONEREADY41-AUDIT.md","test-phoneready41.py","11980 B","145 lines","11027 B",
 "PITGATE38-AUDIT.md","test-pitgate38.py","9560 B","189 lines","7987 B",
 "DEVSESS41-AUDIT.md","test-devsess41.py","19564 B","154 lines","6775 B",
 "STOCKREADY43-AUDIT.md","test-stockready43.py","11598 B","159 lines","10527 B",
 "STOCKSESS41-AUDIT.md","test-stocksess41.py","14526 B","187 lines","10874 B",
 "PHOTOREC38-AUDIT.md","test-photorec38.py","13363 B","152 lines","7869 B",
 "PHONEREADY40-AUDIT.md","test-phoneready40.py","11562 B","140 lines","10804 B",
 "PITGATE37-AUDIT.md","test-pitgate37.py","9165 B","183 lines",
 "DEVSESS40-AUDIT.md","test-devsess40.py","19975 B","159 lines","6940 B",
 "303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820","6fcbe888d16a76a77953317f0918697dbc47a608","6fcbe88","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7","665422da681519d4ce2d3dd39496efdf21e08213","665422d","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines",
 "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","48 lines","52 lines","lines <=52 (got 52)","0 stale tokens","gaps-not-stale","PHOTO-STALE",
 "SPEC-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","slot readiness 2/4",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.","Gate: img size must be ≤ BOOT size else STOP — do not flash.",
 "Flash STOP unchanged:","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608",
 "0 stale DEVSESS1 core tokens","SPEC-STALE","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","heimdall flash --BOOT out/Mu-a71-boot-bisect.img","do not flash on an unstated conversion","AP-PRESENT: YES",
 "count 0 `STALE`","count 0 `stale`","no stale token there to quote","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 4 `STALE`","count 5 `stale`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`",
 "No STALE item live against","no STALE token found","STALE list: empty","No STALE token found","STALE list: none","not RUNBOOK-STALE","not SPEC-STALE","No STALE DEVSESS1 token to list","## STALE search (verbatim)","No STALE verbatim token to list",
 "55175 B","217 lines","14325 B","HANGSYNTH165-AUDIT.md","test-hangsynth165.py","HANGSYNTH166-AUDIT.md","test-hangsynth166.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V166: 4","LIVE-RESIDUALS-V165: 4","LIVE-RESIDUALS-V164: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth166","logs/phase-hangsynth166-*.log","logs/phase-hangsynth166-probe.log","STOCKREADY44-folded effect","STOCKSESS42-folded effect","STOCKREADY44 effect","STOCKSESS42 effect","PHOTOREC39-carried effect","PHONEREADY41-carried effect","PHOTOREC39 effect","PHONEREADY41 effect","PITGATE38-carried effect","DEVSESS41-carried effect","STOCKREADY43-carried effect","STOCKSESS41-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY44-folded-v166","STOCKSESS42-folded-v166","RELEASE205-snapshot","PHOTOREC39-carried-v165","PHONEREADY41-carried-v165","PHOTOREC39-folded-v165","PHONEREADY41-folded-v165","PITGATE38-carried-v164","DEVSESS41-carried-v164","STOCKREADY43-carried-v163","STOCKSESS41-carried-v163","PHOTOREC38-carried-v162","PHONEREADY40-carried-v162","PITGATE37-carried-v161","DEVSESS40-carried-v161","STOCKREADY42-carried-v160","STOCKSESS40-carried-v160","PHOTOREC37-carried-v159","PHONEREADY39-carried-v159","PITGATE36-carried-v158","DEVSESS39-carried-v158","PHOTOREC36-carried-v156","PHONEREADY38-carried-v156",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE205-FOLDED","STOCKREADY44-FOLDED-V165","STOCKSESS42-FOLDED-V165","PHOTOREC39-FOLDED-V166","PHONEREADY41-FOLDED-V166","PITGATE38-FOLDED-V166","DEVSESS41-FOLDED-V166","STOCKREADY43-FOLDED-V166","STOCKSESS41-FOLDED-V166","PHOTOREC38-FOLDED-V166","PHONEREADY40-FOLDED-V166","PITGATE37-FOLDED-V166","DEVSESS40-FOLDED-V166","PHOTOREC37-FOLDED-V166","PHONEREADY39-FOLDED-V166","PITGATE36-FOLDED-V166","DEVSESS39-FOLDED-V166","STOCKREADY42-FOLDED-V166","STOCKSESS40-FOLDED-V166"]:
        if bad in t: errs.append(f"BAD token at v166 (snapshot/carried only): {bad}")
    if t.count("| D166-01 |")!=1: errs.append(f"D166-01 rows={t.count('| D166-01 |')} want 1")
    if t.count("| D166-02 |")!=1: errs.append(f"D166-02 rows={t.count('| D166-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v165 §5 verbatim")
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
        livecheck("STOCKREADY44-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","No STALE token found","STALE list: none","not RUNBOOK-STALE","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP"])
        livecheck("STOCKSESS42-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","No temporal slot order asserted","SUPPLY-SOURCE-FOUND","BL-PRESENT: YES","AP-PRESENT: YES","50958440","5853721210","CP-PRESENT: NO","slot readiness 2/4","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","STOP until supplied","No STALE token found","not SPEC-STALE","STALE list: none"])
        livecheck("PHOTOREC39-AUDIT.md",["PHOTO-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","48 lines","No STALE item live against","PHOTO-STALE","gaps-not-stale","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","67108864","0 stale tokens"])
        livecheck("PHONEREADY41-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","lines <=52 (got 52)","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","5853721210","size=389","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","67108864","no STALE token found","STALE list: empty","No STALE verbatim token to list","303e82028936ecff8c1f0aa0588822cfece1d4ce"])
        # RELEASE205 snapshot-or-absent printed only, never asserted live
        rp=ROOT/"RELEASE205-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE205-AUDIT.md")
        livecheck("PITGATE38-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","mtime_ns=1797012606081462440","measured-dump-governs","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        livecheck("DEVSESS41-AUDIT.md",["SPEC-CURRENT","6fcbe888d16a76a77953317f0918697dbc47a608","6fcbe88","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7","0 stale DEVSESS1 core tokens","389B","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","BOOT_bytes = parsed_int × F","APPLICABLE-4096","67108864","SPEC-STALE","## STALE search (verbatim)"])
        livecheck("STOCKREADY43-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","42 lines","665422da681519d4ce2d3dd39496efdf21e08213","665422d","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","No STALE token found","STALE list: none","not RUNBOOK-STALE"])
        livecheck("STOCKSESS41-AUDIT.md",["SPEC-CURRENT","STALE: 0","665422da681519d4ce2d3dd39496efdf21e08213","665422d","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","No STALE token found","not SPEC-STALE"])
        livecheck("PITGATE37-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","67108864","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","mtime_ns=1797012606081462440","measured-dump-governs","APPLICABLE-4096"])
        livecheck("DEVSESS40-AUDIT.md",["SPEC-CURRENT","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7","0 stale DEVSESS1 core tokens","389B","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs"])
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
