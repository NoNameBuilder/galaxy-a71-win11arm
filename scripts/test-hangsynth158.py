#!/usr/bin/env python3
"""test-hangsynth158.py — stdlib harness for acpi/HANGSYNTH158-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth158.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH158_AUDIT", ROOT/"acpi/HANGSYNTH158-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH157-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth158"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","OUTCOME-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (PITGATE36 Flash STOP unchanged; DEVSESS39 SPEC-CURRENT; flash STOP unchanged; stale quoted if any)",
 "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","feb60d1",
 "fold newest pitgate closure words at v158","fold newest devsess closure words at v158",
 "PITGATE36-FOLDED-V158-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS39-FOLDED-V158-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY41-FOLDED-V157-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS39-FOLDED-V157-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE36 at v158","version folded DEVSESS39 at v158","versions folded PITGATE36-at-v158+DEVSESS39-at-v158","version folded STOCKREADY41 at v157","version folded STOCKSESS39 at v157",
 "PITGATE36 folded v158 D158-01","DEVSESS39 folded v158 D158-02","folded v158 D158-01","folded v158 D158-02","D158-01","D158-02","STOCKREADY41 folded v157 D157-01","STOCKSESS39 folded v157 D157-02","D157-01","D157-02",
 "STOCKREADY41-AUDIT.md","test-stockready41.py","10772 B","144 lines","10181 B",
 "STOCKSESS39-AUDIT.md","test-stocksess39.py","13232 B","164 lines","10401 B",
 "PITGATE36-AUDIT.md","test-pitgate36.py","9156 B","183 lines","7798 B",
 "DEVSESS39-AUDIT.md","test-devsess39.py","19589 B","155 lines","6769 B",
 "RELEASE195-AUDIT.md","test-release195.py","16620 B","30265 B","163 lines","RELEASE195-snapshot","RELEASE195 effect","PASS: 0 BLOCKED: 7",
 "RUNBOOK-CURRENT","SPEC-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
 "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4",
 "AP-PRESENT: YES","BL-PRESENT: YES","5853721210","50958440","SUPER-PRESENT: YES","super.img.lz4:4963065115","STOP until supplied",
 "f84f38cf356fcb10d8dc0ec121b129b1e02f12b5","f84f38c",
 "9e99e450a89a692f4df4c74cdd0f9071b978b7bf","9e99e45","15b63f7062dd51c688103bc94a31935d64574298","15b63f7",
 "0a1a50d0490fe816f3232a587f84af70e4927d56","0a1a50d","284f6d29fdc953532a21600ef5806147f109bac4","284f6d2",
 "45cb09838371c3630578f654411dc52fe5c5a62e","45cb098","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","fc7953c",
 "602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99c",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","STOCK-READY.md","42 lines","4742 B",
 "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","PHOTO-INTAKE.md","48 lines","PRESENT (landed, 48 lines)","out/Mu-a71-boot12-fd12.img","5b82dc20…ae5db15","boot12-fd12 branches words-only, no next asset named",
 "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","PHONE-READY.md","52 lines","lines <=52 (got 52)",
 "size=389","mtime_ns=1797012606081462440",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "Flash STOP unchanged:","389B","rc=2","16384 × 4096 = 67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs",
 "0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","SPEC-STALE","## STALE search (verbatim)",
 "0 stale tokens","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","gaps-not-stale",
 "count 0 `STALE`","count 0 `stale`","no stale token there to quote","count 4 `STALE`","count 5 `stale`","count 7 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`",
 "No STALE item live against","Not `PHOTO-STALE`","no STALE token found","STALE list: empty","No STALE verbatim token to list","Not RUNBOOK-STALE","No STALE token found","STALE list: none","STALE tokens: none","No STALE verbatim token to quote","not RUNBOOK-STALE","not SPEC-STALE",
 "RELEASE193-AUDIT.md","RELEASE193-carried","RELEASE193-carried effect","29914 B","162 lines","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged",
 "PHOTOREC36-AUDIT.md","test-photorec36.py","12692 B","142 lines","7600 B",
 "PHONEREADY38-AUDIT.md","test-phoneready38.py","11001 B","132 lines","10682 B",
 "PITGATE35-AUDIT.md","test-pitgate35.py","9111 B","182 lines","7798 B",
 "DEVSESS38-AUDIT.md","test-devsess38.py","20339 B","167 lines","7099 B",
 "PHOTOREC35-AUDIT.md","test-photorec35.py","12411 B","136 lines","7446 B",
 "PHONEREADY37-AUDIT.md","test-phoneready37.py","12446 B","154 lines","11133 B",
 "STOCKREADY40-AUDIT.md","test-stockready40.py","10266 B","137 lines","9827 B",
 "STOCKSESS38-AUDIT.md","test-stocksess38.py","14293 B","183 lines","11973 B",
 "69055 B","241 lines","13845 B","HANGSYNTH157-AUDIT.md","test-hangsynth157.py","HANGSYNTH158-AUDIT.md","test-hangsynth158.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V158: 4","LIVE-RESIDUALS-V157: 4","TREE-LEAVES: 14",
 "D158-01","D158-02","D157-01","D157-02","D156-01","D156-02","D155-01","D155-02","D154-01","D154-02","D153-01","D153-02","D152-01","D152-02","D151-01","D151-02","D150-01","D150-02","D149-01","D149-02","D148-01","D148-02","D147-01","D147-02","D146-01","D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth158","logs/phase-hangsynth158-*.log","logs/phase-hangsynth158-probe.log","PITGATE36-folded effect","PITGATE36 effect","DEVSESS39-folded effect","DEVSESS39 effect","STOCKREADY41-carried effect","STOCKSESS39-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PITGATE36-folded-v158","DEVSESS39-folded-v158","RELEASE195-snapshot","STOCKREADY41-carried-v157","STOCKSESS39-carried-v157","STOCKREADY41-folded-v157","STOCKSESS39-folded-v157","RELEASE193-carried","PHOTOREC36-carried-v156","PHONEREADY38-carried-v156","PITGATE35-carried-v155","DEVSESS38-carried-v155","STOCKREADY40-carried-v154","STOCKSESS38-carried-v154","PHOTOREC35-carried-v153","PHONEREADY37-carried-v153",
 "STOCKREADY41 effect","STOCKSESS39 effect",
 "PHOTOREC36-FOLDED-V156-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY38-FOLDED-V156-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PITGATE35-FOLDED-V155-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS38-FOLDED-V155-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE195-FOLDED","PITGATE36-FOLDED-V157","DEVSESS39-FOLDED-V157","STOCKREADY41-FOLDED-V158","STOCKSESS39-FOLDED-V158","PHOTOREC36-FOLDED-V157","PHONEREADY38-FOLDED-V157","PITGATE35-FOLDED-V158","DEVSESS38-FOLDED-V158","STOCKREADY40-FOLDED-V157","STOCKSESS38-FOLDED-V157","PHOTOREC35-FOLDED-V157","PHONEREADY37-FOLDED-V157"]:
        if bad in t: errs.append(f"BAD token at v158 (snapshot/carried only): {bad}")
    if t.count("| D158-01 |")!=1: errs.append(f"D158-01 rows={t.count('| D158-01 |')} want 1")
    if t.count("| D158-02 |")!=1: errs.append(f"D158-02 rows={t.count('| D158-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v157 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def livecheck(name,toks,required=True):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}")
            if required: errs.append(f"live missing: {name}")
            return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        livecheck("PITGATE36-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","PIT-BOOT-OVERSIZE","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        livecheck("DEVSESS39-AUDIT.md",["SPEC-CURRENT","0 stale DEVSESS1 core tokens","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","0a1a50d0490fe816f3232a587f84af70e4927d56","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","measured-dump-governs","67108864","1517568","AP-PRESENT: YES","5853721210","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        livecheck("RELEASE195-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT","PHOTO-CURRENT"],required=False)
        livecheck("STOCKREADY41-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","f84f38cf356fcb10d8dc0ec121b129b1e02f12b5","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","CP-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0"],required=False)
        livecheck("STOCKSESS39-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","f84f38cf356fcb10d8dc0ec121b129b1e02f12b5","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","CP-PRESENT: NO","SUPER-PRESENT: YES","super.img.lz4:4963065115"],required=False)
        livecheck("RELEASE193-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","RUNBOOK-CURRENT","SPEC-CURRENT","PHOTO-CURRENT"],required=False)
        livecheck("PHOTOREC36-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","SPEC-CURRENT","9e99e450a89a692f4df4c74cdd0f9071b978b7bf","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","15b63f7062dd51c688103bc94a31935d64574298","67108864"],required=False)
        livecheck("PHONEREADY38-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","45cb09838371c3630578f654411dc52fe5c5a62e","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","9e99e450a89a692f4df4c74cdd0f9071b978b7bf","BOOT-SIZE-NOT-FOUND","size=389"],required=False)
        livecheck("PITGATE35-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","67108864","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"],required=False)
        livecheck("DEVSESS38-AUDIT.md",["SPEC-CURRENT","0 stale DEVSESS1 core tokens","0a1a50d0490fe816f3232a587f84af70e4927d56","284f6d29fdc953532a21600ef5806147f109bac4","BOOT-SIZE-NOT-FOUND","size=389","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"],required=False)
        livecheck("PHOTOREC35-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","15b63f7062dd51c688103bc94a31935d64574298"],required=False)
        livecheck("PHONEREADY37-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","45cb09838371c3630578f654411dc52fe5c5a62e","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"],required=False)
        livecheck("STOCKREADY40-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO"],required=False)
        livecheck("STOCKSESS38-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","0a1a50d0490fe816f3232a587f84af70e4927d56","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","CP-PRESENT: NO"],required=False)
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
