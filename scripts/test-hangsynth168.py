#!/usr/bin/env python3
"""test-hangsynth168.py — stdlib harness for acpi/HANGSYNTH168-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth168.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH168_AUDIT", ROOT/"acpi/HANGSYNTH168-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH167-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth168"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (PHOTOREC40 PHOTO-CURRENT probe `8b5323cad066a27b19a7bdfde76b8de566e48cd6` short `8b5323c`; PHONEREADY42 RUNBOOK-CURRENT probe `8b5323cad066a27b19a7bdfde76b8de566e48cd6` short `8b5323c`; flash STOP unchanged; stale quoted if any)",
 "fold newest photorec closure words at v168","fold newest phoneready closure words at v168",
 "PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE39-FOLDED-V167-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS42-FOLDED-V167-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY44-FOLDED-V166-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS42-FOLDED-V166-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC39-FOLDED-V165-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY41-FOLDED-V165-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE38-FOLDED-V164-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS41-FOLDED-V164-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PHOTOREC40 at v168","version folded PHONEREADY42 at v168","versions folded PHOTOREC40-at-v168+PHONEREADY42-at-v168","version folded PITGATE39 at v167","version folded DEVSESS42 at v167","PITGATE39+DEVSESS42 folded v167 carried","version folded STOCKREADY44 at v166","version folded STOCKSESS42 at v166","version folded PHOTOREC39 at v165","version folded PHONEREADY41 at v165","version folded PITGATE38 at v164","version folded DEVSESS41 at v164",
 "PHOTOREC40 folded v168 D168-01","PHONEREADY42 folded v168 D168-02","D168-01","D168-02","PITGATE39 folded v167 D167-01","DEVSESS42 folded v167 D167-02","D167-01","D167-02","STOCKREADY44 folded v166 D166-01","STOCKSESS42 folded v166 D166-02","D166-01","D166-02","PHOTOREC39 folded v165 D165-01","PHONEREADY41 folded v165 D165-02","folded v165 D165-01","folded v165 D165-02","D165-01","D165-02","PITGATE38 folded v164 D164-01","DEVSESS41 folded v164 D164-02","D164-01","D164-02","STOCKREADY43 folded v163 D163-01","STOCKSESS41 folded v163 D163-02","D163-01","D163-02","PHOTOREC38 folded v162 D162-01","PHONEREADY40 folded v162 D162-02","D162-01","D162-02","PITGATE37 folded v161 D161-01","DEVSESS40 folded v161 D161-02","D161-01","D161-02","D160-01","D160-02","D159-01","D159-02","D158-01","D158-02",
 "PHOTOREC40-AUDIT.md","test-photorec40.py","12337 B","136 lines","7411 B","PHONEREADY42-AUDIT.md","test-phoneready42.py","12609 B","154 lines","11399 B","RELEASE207-AUDIT.md","test-release207.py","31183 B","153 lines","15209 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5",
 "8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820","812d238c0b2a8b1291003bcd96236df9684fac51","812d238",
 "PITGATE39-AUDIT.md","test-pitgate39.py","9517 B","189 lines","8113 B","DEVSESS42-AUDIT.md","test-devsess42.py","20015 B","160 lines","6940 B",
 "PHOTOREC39-AUDIT.md","test-photorec39.py","13722 B","158 lines","7949 B",
 "PHONEREADY41-AUDIT.md","test-phoneready41.py","11980 B","145 lines","11027 B",
 "STOCKREADY44-AUDIT.md","test-stockready44.py","9243 B","121 lines","9426 B",
 "STOCKSESS42-AUDIT.md","test-stocksess42.py","14448 B","186 lines","10941 B",
 "6fcbe888d16a76a77953317f0918697dbc47a608","6fcbe88","a46b3071d168a57264537c157d3ee805ef354f69","a46b307","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","52 lines","48 lines","gaps-not-stale","PHOTO-STALE","RUNBOOK-STALE",
 "SPEC-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","lines <=52 (got 52)","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","slot readiness 2/4",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "Flash STOP unchanged:","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608",
 "0 stale DEVSESS1 core tokens","SPEC-STALE","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion",
 "count 0 `STALE`","count 0 `stale`","no stale token there to quote","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 4 `STALE`","count 5 `stale`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`",
 "No STALE item live against","no STALE token found","STALE list: empty","No STALE token found","STALE list: none","not SPEC-STALE","## STALE search (verbatim)","No STALE verbatim token to list",
 "60337 B","229 lines","16165 B","HANGSYNTH167-AUDIT.md","test-hangsynth167.py","HANGSYNTH168-AUDIT.md","test-hangsynth168.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V168: 4","LIVE-RESIDUALS-V167: 4","LIVE-RESIDUALS-V166: 4","LIVE-RESIDUALS-V165: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth168","logs/phase-hangsynth168-*.log","logs/phase-hangsynth168-probe.log","PHOTOREC40-folded effect","PHONEREADY42-folded effect","PHOTOREC40 effect","PHONEREADY42 effect","PITGATE39-carried effect","DEVSESS42-carried effect","PITGATE39 effect","DEVSESS42 effect","STOCKREADY44 effect","STOCKSESS42 effect","PHOTOREC39-carried effect","PHONEREADY41-carried effect","PHOTOREC39 effect","PHONEREADY41 effect","PITGATE38-carried effect","DEVSESS41-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PHOTOREC40-folded-v168","PHONEREADY42-folded-v168","RELEASE207-snapshot","PITGATE39-carried-v167","DEVSESS42-carried-v167","PITGATE39-folded-v167","DEVSESS42-folded-v167","RELEASE206-snapshot","STOCKREADY44-folded-v166","STOCKSESS42-folded-v166","STOCKREADY44-carried-v166","STOCKSESS42-carried-v166","PHOTOREC39-carried-v165","PHONEREADY41-carried-v165","PHOTOREC39-folded-v165","PHONEREADY41-folded-v165","PITGATE38-carried-v164","DEVSESS41-carried-v164","STOCKREADY43-carried-v163","STOCKSESS41-carried-v163","PHOTOREC38-carried-v162","PHONEREADY40-carried-v162","PITGATE37-carried-v161","DEVSESS40-carried-v161","STOCKREADY42-carried-v160","STOCKSESS40-carried-v160","PHOTOREC37-carried-v159","PHONEREADY39-carried-v159","PITGATE36-carried-v158","DEVSESS39-carried-v158","PHOTOREC36-carried-v156","PHONEREADY38-carried-v156",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE207-FOLDED","PHOTOREC40-FOLDED-V167","PHONEREADY42-FOLDED-V167","PITGATE39-FOLDED-V168","DEVSESS42-FOLDED-V168","STOCKREADY44-FOLDED-V168","STOCKSESS42-FOLDED-V168","PHOTOREC39-FOLDED-V168","PHONEREADY41-FOLDED-V168","PITGATE38-FOLDED-V168","DEVSESS41-FOLDED-V168","STOCKREADY43-FOLDED-V168","STOCKSESS41-FOLDED-V168","PHOTOREC38-FOLDED-V168","PHONEREADY40-FOLDED-V168","PITGATE37-FOLDED-V168","DEVSESS40-FOLDED-V168","STOCKREADY42-FOLDED-V168","STOCKSESS40-FOLDED-V168","RELEASE206-FOLDED"]:
        if bad in t: errs.append(f"BAD token at v167 (snapshot/carried only): {bad}")
    if t.count("| D168-01 |")!=1: errs.append(f"D168-01 rows={t.count('| D168-01 |')} want 1")
    if t.count("| D168-02 |")!=1: errs.append(f"D168-02 rows={t.count('| D168-02 |')} want 1")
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
        if basedt!=mydt: errs.append("DT lines differ from v167 §5 verbatim")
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
        livecheck("PHOTOREC40-AUDIT.md",["PHOTO-CURRENT","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820","812d238c0b2a8b1291003bcd96236df9684fac51","812d238","093a3aec29c966d0f660da13fcca2df228e27078","PHOTO-STALE","gaps-not-stale","No STALE item live against","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","67108864"])
        livecheck("PHONEREADY42-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","812d238c0b2a8b1291003bcd96236df9684fac51","lines <=52 (got 52)","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","size=389","BOOT-SIZE-NOT-FOUND","67108864","no STALE token found","STALE list: empty","No STALE verbatim token to list","RUNBOOK-STALE"])
        # RELEASE207 snapshot-or-absent printed only, never asserted live
        rp=ROOT/"RELEASE207-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE207-AUDIT.md")
        livecheck("PITGATE39-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","mtime_ns=1797012606081462440","measured-dump-governs","Gate: image size must be ≤ BOOT size else STOP — do not flash.","parsed_int","PIT-BOOT-OVERSIZE","a46b3071d168a57264537c157d3ee805ef354f69","a46b307"])
        livecheck("DEVSESS42-AUDIT.md",["SPEC-CURRENT","812d238c0b2a8b1291003bcd96236df9684fac51","812d238","6fcbe888d16a76a77953317f0918697dbc47a608","6fcbe88","a46b3071d168a57264537c157d3ee805ef354f69","a46b307","303e82028936ecff8c1f0aa0588822cfece1d4ce","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7","0 stale DEVSESS1 core tokens","389B","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","BOOT_bytes = parsed_int × F","APPLICABLE-4096","67108864","SPEC-STALE","## STALE search (verbatim)","No `STALE` DEVSESS1 token to list","MemoryBaseAddress=","Exception at","SEC era","DXE era"])
        livecheck("STOCKREADY44-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","No STALE token found","STALE list: none","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP"])
        livecheck("STOCKSESS42-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","No temporal slot order asserted","SUPPLY-SOURCE-FOUND","BL-PRESENT: YES","AP-PRESENT: YES","50958440","CP-PRESENT: NO","slot readiness 2/4","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","STOP until supplied","No STALE token found","not SPEC-STALE","STALE list: none"])
        livecheck("PHOTOREC39-AUDIT.md",["PHOTO-CURRENT","No STALE item live against","PHOTO-STALE","gaps-not-stale","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","67108864"])
        livecheck("PHONEREADY41-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","size=389","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","67108864","no STALE token found","STALE list: empty","No STALE verbatim token to list","303e82028936ecff8c1f0aa0588822cfece1d4ce"])
        livecheck("PITGATE38-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","mtime_ns=1797012606081462440","measured-dump-governs","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        livecheck("DEVSESS41-AUDIT.md",["SPEC-CURRENT","6fcbe888d16a76a77953317f0918697dbc47a608","6fcbe88","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7","0 stale DEVSESS1 core tokens","389B","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","BOOT_bytes = parsed_int × F","APPLICABLE-4096","67108864","SPEC-STALE","## STALE search (verbatim)"])
        livecheck("STOCKREADY43-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","No STALE token found","STALE list: none"])
        livecheck("STOCKSESS41-AUDIT.md",["SPEC-CURRENT","STALE: 0","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","No STALE token found","not SPEC-STALE"])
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
