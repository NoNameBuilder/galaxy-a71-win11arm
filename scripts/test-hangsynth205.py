#!/usr/bin/env python3
"""test-hangsynth205.py — stdlib harness for acpi/HANGSYNTH205-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth205.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH205_AUDIT", ROOT/"acpi/HANGSYNTH205-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH204-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth205"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","RUNBOOK-STALE","SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","PHOTO-STALE",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest stockready closure words at v205","fold newest stocksess closure words at v205","STOCKREADY57-or-absent","STOCKSESS56-or-absent","PITGATE52-or-absent","RELEASE269-or-absent","PHOTOREC52-or-absent","PHONEREADY54-or-absent","STOCKREADY56-or-absent","STOCKSESS55-or-absent","PITGATE50-or-absent","DEVSESS53-or-absent","PHONEREADY52-or-absent",
 "STOCKREADY57-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS56-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC52-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY54-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE51-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS54-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY56-FOLDED-V202-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS55-FOLDED-V202-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC51-FOLDED-V201-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY53-FOLDED-V201-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE50-FOLDED-V200-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS53-FOLDED-V200-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY52-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY57 at v205","version folded STOCKSESS56 at v205","versions folded STOCKREADY57-at-v205+STOCKSESS56-at-v205","version folded PHOTOREC52 at v204","version folded PHONEREADY54 at v204","version folded PITGATE51 at v203","version folded DEVSESS54 at v203","version folded STOCKREADY56 at v202","version folded STOCKSESS55 at v202","version folded PHOTOREC51 at v201","version folded PHONEREADY53 at v201",
 "STOCKREADY57 folded v205 D205-01","STOCKSESS56 folded v205 D205-02","D205-01","D205-02","PHOTOREC52 folded v204 D204-01","PHONEREADY54 folded v204 D204-02","D204-01","D204-02","PITGATE51 folded v203 D203-01","DEVSESS54 folded v203 D203-02","D203-01","D203-02","STOCKREADY56 folded v202 D202-01","STOCKSESS55 folded v202 D202-02","D202-01","D202-02","PHOTOREC51 folded v201 D201-01","PHONEREADY53 folded v201 D201-02","D201-01","D201-02","PITGATE50 folded v200 D200-01","DEVSESS53 folded v200 D200-02","D200-01","D200-02","STOCKREADY55 folded v199 D199-01","STOCKSESS54 folded v199 D199-02","D199-01","D199-02","D198-01","D198-02","D197-01","D197-02","D196-01","D196-02","D195-01","D195-02","D194-01","D194-02","D193-01","D193-02","D192-01","D192-02","D191-01","D191-02","D190-01","D190-02","D189-01","D189-02","D188-01","D188-02",
 "STOCKREADY57-AUDIT.md","test-stockready57.py","8483 B","109 lines","6438 B","STOCKREADY57-AUDIT.md` PRESENT at snapshot","42 lines","STALE: 0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","AP-PRESENT: YES","5853721210","50958440","slot readiness 2/4","CP-PRESENT: NO","1517568","≤ BOOT","2dd786ee093cd00cbae83662243f9d1343ab0442","2dd786e","62d86e9520239bfe2eca67df3c2bf5b4b7cf298c","62d86e9","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c",
 "STOCKSESS56-AUDIT.md","test-stocksess56.py","18323 B","251 lines","11701 B","STOCKSESS56-AUDIT.md` PRESENT at snapshot","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)","51b5981fc18f32f29436e2dc46e14815040d69a4","51b5981",
 "PITGATE52-AUDIT.md","test-pitgate52.py","9508 B","190 lines","8097 B","PITGATE52-AUDIT.md` PRESENT at snapshot","389B","rc=2","size=389",
 "RELEASE269-AUDIT.md","test-release269.py","RELEASE269-AUDIT.md` PRESENT at snapshot","30070 B","152 lines","14506 B","RELEASE269-or-absent","count 3 `STALE`","count 11 `stale`","no stale token there to quote there",
 "PHOTOREC52-AUDIT.md","test-photorec52.py","12174 B","134 lines","6458 B","48 lines","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","gaps-not-stale","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","51b5981",
 "PHONEREADY54-AUDIT.md","test-phoneready54.py","11070 B","133 lines","11709 B","52 lines","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND",
 "PITGATE51-AUDIT.md","test-pitgate51.py","9406 B","189 lines","DEVSESS54-AUDIT.md","test-devsess54.py","20288 B","169 lines","389B rc2 STOP MATCH",
 "RELEASE266-AUDIT.md","test-release266.py","30519 B","152 lines","14592 B","PASS: 0 BLOCKED: 7",
 "RELEASE264-AUDIT.md","test-release264.py",
 "PHOTOREC51-AUDIT.md","12901 B","146 lines","PHONEREADY53-AUDIT.md","11586 B","140 lines",
 "STOCKREADY56-AUDIT.md","8105 B","105 lines","STOCKSESS55-AUDIT.md","17762 B","243 lines",
 "56434 B","213 lines","14017 B","HANGSYNTH204-AUDIT.md","test-hangsynth204.py","HANGSYNTH205-AUDIT.md","test-hangsynth205.py",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","67108864","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.","APPLICABLE-4096","measured-dump-governs","PIT-BOOT-OVERSIZE",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected","no device photo evidence",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784","descriptor count 89","img-alone ≠ PASS",
 "count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`","count 6 `stale`","count 16 `stale`","count 7 `STALE`","count 7 `stale`","no stale token there to quote there",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V205: 4","LIVE-RESIDUALS-V204: 4","LIVE-RESIDUALS-V203: 4","LIVE-RESIDUALS-V202: 4","LIVE-RESIDUALS-V201: 4","LIVE-RESIDUALS-V200: 4","LIVE-RESIDUALS-V199: 4","LIVE-RESIDUALS-V198: 4","LIVE-RESIDUALS-V197: 4","LIVE-RESIDUALS-V196: 4","LIVE-RESIDUALS-V195: 4","LIVE-RESIDUALS-V194: 4","LIVE-RESIDUALS-V193: 4","LIVE-RESIDUALS-V192: 4","LIVE-RESIDUALS-V191: 4","LIVE-RESIDUALS-V190: 4","LIVE-RESIDUALS-V189: 4","LIVE-RESIDUALS-V188: 4","LIVE-RESIDUALS-V187: 4","LIVE-RESIDUALS-V186: 4","LIVE-RESIDUALS-V185: 4","LIVE-RESIDUALS-V184: 4","LIVE-RESIDUALS-V183: 4","LIVE-RESIDUALS-V182: 4","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "tmp/phase-hangsynth205","logs/phase-hangsynth205-*.log","logs/phase-hangsynth205-probe.log","tmp/phase-hangsynth204","logs/phase-hangsynth204-*",
 "STOCKREADY57-folded effect","STOCKSESS56-folded effect","PITGATE52 effect","RELEASE269 effect","PHOTOREC52-carried effect","PHONEREADY54-carried effect","PITGATE51-carried effect","DEVSESS54-carried effect","RELEASE264 effect","PHOTOREC51-carried effect","PHONEREADY53-carried effect","RELEASE260 effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY57-folded-v205","STOCKSESS56-folded-v205","PITGATE52-snapshot-or-absent","RELEASE269-snapshot-or-absent","PHOTOREC52-folded-v204","PHONEREADY54-folded-v204","STOCKREADY57-snapshot-or-absent","RELEASE266-snapshot-or-absent","PITGATE51-folded-v203","DEVSESS54-folded-v203","PHOTOREC52-snapshot-or-absent","RELEASE264-snapshot-or-absent","STOCKREADY56-folded-v202","STOCKSESS55-folded-v202","PITGATE51-snapshot-or-absent","RELEASE262-snapshot-or-absent","PHOTOREC51-folded-v201","PHONEREADY53-folded-v201","STOCKREADY56-snapshot-or-absent","RELEASE260-snapshot-or-absent","PITGATE50-folded-v200","DEVSESS53-folded-v200",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["STOCKREADY57-FOLDED-V204","STOCKSESS56-FOLDED-V204","PITGATE52-FOLDED-V205","RELEASE269-FOLDED-V205","PHOTOREC52-FOLDED-V205","PHONEREADY54-FOLDED-V205","STOCKREADY57-FOLDED-V203","STOCKSESS56-FOLDED-V203","PITGATE51-FOLDED-V205","DEVSESS54-FOLDED-V205","RELEASE266-FOLDED-V205","PHOTOREC52-FOLDED-V203","PHONEREADY54-FOLDED-V203"]:
        if bad in t: errs.append(f"BAD token at v205 (folded/carried mislabel): {bad}")
    if t.count("| D205-01 |")!=1: errs.append(f"D205-01 rows={t.count('| D205-01 |')} want 1")
    if t.count("| D205-02 |")!=1: errs.append(f"D205-02 rows={t.count('| D205-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    for name in ["STOCKREADY57","STOCKSESS56","PITGATE52"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    if "RELEASE269-AUDIT.md` PRESENT at snapshot" not in t: errs.append("RELEASE269 PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v204 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for hh in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{hh}" not in seg: errs.append(f"obsolete missing in 1a: {hh}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def livecheck(name,toks):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}"); return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        livecheck("STOCKREADY57-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","AP-PRESENT: YES","5853721210","50958440","slot readiness 2/4","CP-PRESENT: NO","1517568","≤ BOOT","SPEC-CURRENT","2dd786ee093cd00cbae83662243f9d1343ab0442","2dd786e","62d86e9520239bfe2eca67df3c2bf5b4b7cf298c","62d86e9","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c"])
        livecheck("STOCKSESS56-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","STALE: 0","42 lines","RUNBOOK-CURRENT","SUPPLY-SOURCE-FOUND","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)","SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","5853721210","50958440","slot readiness 2/4","CP-PRESENT: NO","1517568","≤ BOOT","2dd786ee093cd00cbae83662243f9d1343ab0442","2dd786e","62d86e9520239bfe2eca67df3c2bf5b4b7cf298c","62d86e9","51b5981fc18f32f29436e2dc46e14815040d69a4","51b5981","e3a889c3ea8739e3022764b65fe7e9b6d64bb15f","e3a889c"])
        # PITGATE51/DEVSESS54 carried live tokens (folded earlier, still live)
        livecheck("PITGATE51-AUDIT.md",["Flash STOP unchanged","389B"])
        livecheck("DEVSESS54-AUDIT.md",["SPEC-CURRENT","389B rc2 STOP MATCH"])
        for snap in ["PITGATE52-AUDIT.md","RELEASE269-AUDIT.md"]:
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
