#!/usr/bin/env python3
"""test-hangsynth154.py — stdlib harness for acpi/HANGSYNTH154-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth154.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH154_AUDIT", ROOT/"acpi/HANGSYNTH154-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH153-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth154"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKREADY40 RUNBOOK-CURRENT; STOCKSESS38 SPEC-CURRENT; flash STOP unchanged; stale quoted if any)",
 "fold newest stockready closure words at v154","fold newest stocksess closure words at v154",
 "STOCKREADY40-FOLDED-V154-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS38-FOLDED-V154-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY40 at v154","version folded STOCKSESS38 at v154","versions folded STOCKREADY40-at-v154+STOCKSESS38-at-v154",
 "STOCKREADY40 folded v154 D154-01","STOCKSESS38 folded v154 D154-02","folded v154 D154-01","folded v154 D154-02","D154-01","D154-02",
 "STOCKREADY40-AUDIT.md","test-stockready40.py","10266 B","137 lines","9827 B",
 "STOCKSESS38-AUDIT.md","test-stocksess38.py","14293 B","183 lines","11973 B",
 "fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","fc7953c","0a1a50d0490fe816f3232a587f84af70e4927d56","0a1a50d",
 "45cb09838371c3630578f654411dc52fe5c5a62e","45cb098","602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99c",
 "627871049c702d252f444767e810e6df7c1eb1ca","6278710","284f6d29fdc953532a21600ef5806147f109bac4","284f6d2",
 "15b63f7062dd51c688103bc94a31935d64574298","15b63f7","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","8cedc7c",
 "21bbaf8a2caf9f324c745787262741a194301691","21bbaf8","36925baae5644921d928475fb7de253ab37776fd","36925ba",
 "STOCK-READY.md","42 lines","4742 B","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
 "STALE: 0","SUPPLY-SOURCE-FOUND","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)",
 "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1",
 "BL-PRESENT: YES","AP-PRESENT: YES","5853721210","50958440","slot readiness 2/4","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO",
 "DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","need same-package CP+CSC files for 4-slot load",
 "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).",
 "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).",
 "size=389","67108864","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs",
 "count 11 `STALE`","count 1 `stale`","No STALE token found","STALE list: none","No STALE verbatim token to quote","not RUNBOOK-STALE",
 "STALE tokens: none","not a STALE operational token",
 "count 7 `STALE`","No STALE item live against","count 10 `STALE`","count 3 `stale`",
 "no STALE token found","STALE list: empty","No STALE verbatim token to list","Not RUNBOOK-STALE","PHOTO-STALE",
 "RELEASE188-AUDIT.md","test-release188.py","RELEASE188-snapshot","RELEASE188 effect","30592 B","164 lines","16031 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged",
 "PHOTOREC35-AUDIT.md","test-photorec35.py","12411 B","136 lines","7446 B","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","0 stale tokens","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","gaps-not-stale",
 "PHONEREADY37-AUDIT.md","test-phoneready37.py","12446 B","154 lines","11133 B",
 "STOCKREADY39-AUDIT.md","test-stockready39.py","9645 B","127 lines","9493 B",
 "STOCKSESS37-AUDIT.md","test-stocksess37.py","14239 B","181 lines","11839 B",
 "54383 B","216 lines","9788 B","HANGSYNTH153-AUDIT.md","test-hangsynth153.py","HANGSYNTH154-AUDIT.md","test-hangsynth154.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V154: 4","LIVE-RESIDUALS-V153: 4","TREE-LEAVES: 14",
 "D153-01","D153-02","D152-01","D152-02","D151-01","D151-02","D150-01","D150-02","D149-01","D149-02","D148-01","D148-02","D147-01","D147-02","D146-01","D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth154","logs/phase-hangsynth154-*.log","logs/phase-hangsynth154-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY40-folded-v154","STOCKSESS38-folded-v154","RELEASE188-snapshot","PHOTOREC35-carried-v153","PHONEREADY37-carried-v153",
 "STOCKREADY40-folded effect","STOCKREADY40 effect","STOCKSESS38-folded effect","STOCKSESS38 effect",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE188-FOLDED","STOCKREADY40-FOLDED-V153","STOCKSESS38-FOLDED-V153","PHOTOREC35-FOLDED-V154","PHONEREADY37-FOLDED-V154","PITGATE34-FOLDED-V154","DEVSESS37-FOLDED-V154","STOCKREADY39-FOLDED-V154","STOCKSESS37-FOLDED-V154"]:
        if bad in t: errs.append(f"BAD token at v154 (snapshot/carried only): {bad}")
    if t.count("| D154-01 |")!=1: errs.append(f"D154-01 rows={t.count('| D154-01 |')} want 1")
    if t.count("| D154-02 |")!=1: errs.append(f"D154-02 rows={t.count('| D154-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v153 §5 verbatim")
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
        livecheck("STOCKREADY40-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO"])
        livecheck("STOCKSESS38-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","0a1a50d0490fe816f3232a587f84af70e4927d56","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","CP-PRESENT: NO"])
        livecheck("RELEASE188-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","RUNBOOK-CURRENT"],required=False)
        livecheck("PHOTOREC35-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","15b63f7062dd51c688103bc94a31935d64574298"],required=False)
        livecheck("PHONEREADY37-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","45cb09838371c3630578f654411dc52fe5c5a62e","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"],required=False)
        livecheck("STOCKREADY39-AUDIT.md",["RUNBOOK-CURRENT"],required=False)
        livecheck("STOCKSESS37-AUDIT.md",["SPEC-CURRENT"],required=False)
    return errs
def cleanup():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
def main():
    seed="--seed" in sys.argv
    try:
        if seed:
            cleanup(); SCRATCH.mkdir(parents=True,exist_ok=True)
            before=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            copy=SCRATCH/AUDIT.name
            txt=AUDIT.read_text(encoding="utf-8").replace("PASS-L5","PASS-L9")
            copy.write_text(txt,encoding="utf-8")
            errs=validate(copy,live=False)
            after=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if before!=after: errs.append("production audit changed during seed")
            print(f"SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged={before==after}")
            if errs:
                print(f"RESULT FAIL (expected seed): {len(errs)} checks failed")
                for e in errs[:20]: print("FAIL",e)
                return 1
            print("RESULT PASS seed-unexpected"); return 0
        errs=validate(AUDIT,live=True)
        if errs:
            print(f"RESULT FAIL: {len(errs)} checks failed")
            for e in errs[:40]: print("FAIL",e)
            return 1
        print("RESULT PASS"); return 0
    finally:
        cleanup()
if __name__=="__main__":
    sys.exit(main())
