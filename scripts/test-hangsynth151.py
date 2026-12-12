#!/usr/bin/env python3
"""test-hangsynth151.py — stdlib harness for acpi/HANGSYNTH151-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth151.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH151_AUDIT", ROOT/"acpi/HANGSYNTH151-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH150-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth151"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKREADY39 RUNBOOK-CURRENT; STOCKSESS37 SPEC-CURRENT; flash STOP unchanged; stale quoted if any)","fold newest stockready closure words at v151","fold newest stocksess closure words at v151","STOCKREADY39-FOLDED-V151-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS37-FOLDED-V151-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded STOCKREADY39 at v151","version folded STOCKSESS37 at v151","versions folded STOCKREADY39-at-v151+STOCKSESS37-at-v151","version folded STOCKREADY39-at-v151","version folded STOCKSESS37-at-v151","STOCKREADY39 folded v151 D151-01","STOCKSESS37 folded v151 D151-02","folded v151 D151-01","folded v151 D151-02","602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99c","STOCKREADY39-folded effect","STOCKREADY39 effect","STOCKSESS37-folded effect","STOCKSESS37 effect","STOCKREADY39-AUDIT.md","test-stockready39.py","9645 B","127 lines","9493 B","STOCKSESS37-AUDIT.md","test-stocksess37.py","14239 B","181 lines","11839 B","D151-01","D151-02","RELEASE183-AUDIT.md","test-release183.py","RELEASE183-snapshot","RELEASE183 effect","30738 B","165 lines","16306 B","STOCKREADY39-folded-v151","STOCKSESS37-folded-v151","count 11 `STALE`","count 7 `STALE`","No STALE verbatim token to quote","STOP until supplied","SUPER-PRESENT: YES","super.img.lz4:4963065115","No temporal slot order asserted","CSC erases the phone, HOME_CSC keeps your data","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP","Gate: decompressed stock boot.img size must be \u2264 BOOT size else STOP","byte-identical to STOCKREADY38/STOCKSESS36","byte-identical to STOCKREADY39/STOCKSESS36","fold newest photorec closure words at v150","fold newest phoneready closure words at v150","PHOTOREC34-FOLDED-V150-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY36-FOLDED-V150-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded PHOTOREC34 at v150","version folded PHONEREADY36 at v150","versions folded PHOTOREC34-at-v150+PHONEREADY36-at-v150","version folded PHOTOREC34-at-v150","version folded PHONEREADY36-at-v150","PHOTOREC34 folded v150 D150-01","PHONEREADY36 folded v150 D150-02","folded v150 D150-01","folded v150 D150-02","627871049c702d252f444767e810e6df7c1eb1ca","6278710","PHOTOREC34-FOLDED-V150-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC34-folded effect","PHOTOREC34 effect","PHONEREADY36-folded effect","PHONEREADY36 effect","PITGATE33-FOLDED-V149-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS36-FOLDED-V149-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded PITGATE33 at v149","version folded DEVSESS36 at v149","PITGATE33 folded v149 D149-01","DEVSESS36 folded v149 D149-02","folded v149 D149-01","folded v149 D149-02","PHOTOREC34-AUDIT.md","test-photorec34.py","12441 B","136 lines","7446 B","PHONEREADY36-AUDIT.md","test-phoneready36.py","11650 B","145 lines","10771 B","D150-01","D150-02","RELEASE182-AUDIT.md","test-release182.py","RELEASE182-snapshot","RELEASE182 effect","30652 B","165 lines","15936 B","99110 B","481 lines","31545 B","HANGSYNTH150-AUDIT.md","test-hangsynth150.py","HANGSYNTH149-AUDIT.md","test-hangsynth149.py","LIVE-RESIDUALS-V151: 4","LIVE-RESIDUALS-V150: 4","PITGATE33-AUDIT.md","test-pitgate33.py","8879 B","179 lines","7735 B","f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef","8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4","8c4651f","9e44f17","80fde4b","3e1bd6f","DEVSESS36-AUDIT.md","test-devsess36.py","19731 B","159 lines","6879 B","D149-01","D149-02","RELEASE181-AUDIT.md","test-release181.py","30166 B","164 lines","15711 B","RELEASE181-snapshot","RELEASE181 effect","HANGSYNTH149-AUDIT.md","test-hangsynth149.py","LIVE-RESIDUALS-V149: 4",
 "STOCKREADY38-FOLDED-V148-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS36-FOLDED-V148-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY35-CARRIED-V147-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","SHAFIX84-CARRIED-V147-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","version folded STOCKREADY38 at v148","version folded STOCKSESS36 at v148","version folded STOCKREADY38-at-v148","version folded STOCKSESS36-at-v148","STOCKREADY38 folded v148 D148-01","STOCKSESS36 folded v148 D148-02","folded v148 D148-01","folded v148 D148-02","STOCKREADY38-AUDIT.md","test-stockready38.py","9388 B","121 lines","9316 B","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","4742 B","42 lines","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","50958440","No STALE verbatim token to quote","count 11 `STALE`","count 1 `stale`","D148-01","STOCKSESS36-AUDIT.md","test-stocksess36.py","13751 B","173 lines","11705 B","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","STOP until supplied","count 7 `STALE`","RELEASE179-AUDIT.md","test-release179.py","30125 B","165 lines","15526 B","RELEASE179-snapshot","RELEASE179 effect",
 "PHOTOREC33-CARRIED-V146-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PHONEREADY35-at-v147","version folded SHAFIX84-at-v147","PHOTOREC33 folded v146 D146-01","PHONEREADY35 folded v147 D147-01","SHAFIX84 folded v147 D147-02","folded v147 D147-01","folded v147 D147-02","version folded PITGATE32-at-v145","version folded DEVSESS35-at-v145","version folded STOCKREADY37-at-v144","version folded STOCKSESS35-at-v144","PITGATE32 folded v145 D145-01","DEVSESS35 folded v145 D145-02","PHOTOREC32 folded v143 D143-01","PHONEREADY34 folded v143 D143-02",
 "PHOTOREC33-AUDIT.md","test-photorec33.py","12519 B","138 lines","7642 B","D146-01","PHOTOREC32-carried","0 stale tokens in PHOTO-INTAKE.md","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","9e44f179874847c369589714d11e4745a37d5726","9e44f17","48 lines","OUTCOME-CURRENT","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","67108864","gaps-not-stale","MISSING","Not `PHOTO-STALE`","count 7 `STALE`","count 12 `stale`","No STALE item live against","PHOTOREC33 effect","PHOTOREC33-carried effect",
 "PITGATE32-AUDIT.md","test-pitgate32.py","8760 B","177 lines","7735 B","D145-01","PITGATE32-carried","Flash STOP unchanged:","rc=2","size=389","mtime_ns=1797012606081462440","389B","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1488896","1517568","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","count 0 `STALE`","count 0 `stale`","no stale token there to quote","PITGATE32 effect","PITGATE32-carried effect","PITGATE32-CARRIED-V145-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "DEVSESS35-AUDIT.md","test-devsess35.py","19463 B","155 lines","6769 B","D145-02","DEVSESS35-carried","0 stale DEVSESS1 core tokens","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d3","36925baae5644921d928475fb7de253ab37776fd","36925ba","count 4 `STALE`","count 5 `stale`","No `STALE` DEVSESS1 token to list","DEVSESS35 effect","DEVSESS35-carried effect","DEVSESS35-CARRIED-V145-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PHONEREADY35-AUDIT.md","test-phoneready35.py","11131 B","136 lines","9821 B","PHONEREADY35-carried-v147","PHONEREADY35 effect","PHONEREADY35-carried effect","PHONEREADY35-CARRIED-V147-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","21bbaf8a2caf9f324c745787262741a194301691","21bbaf8","52 lines","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","slot readiness 2/4","lines <=52 (got 52)","STALE list: empty","Not `RUNBOOK-STALE`","count 10 `STALE`","count 3 `stale`","D147-01",
 "RELEASE175-AUDIT.md","test-release175.py","29648 B","162 lines","16170 B","RELEASE175-snapshot","RELEASE175 effect",
 "SHAFIX84-AUDIT.md","test-shafix84.py","7583 B","142 lines","3653 B","SHAFIX84-carried-v147","SHAFIX84 effect","SHAFIX84-carried effect","SHAFIX84-CARRIED-V147-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","TRANSIENT-RACE-STOP-no-edit","HEALTH192 FAIL already resolved, no edit","16611 B","16568 B","32132 B","RESULT PASS","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","FAIL  token 'STATUS157-AUDIT.md' present","FAIL  token 'RELEASE172-AUDIT.md' present","RESULT FAIL: 2 checks failed","Traceback 0","FAIL-STATE cleared","successor to RELEASE173","count 0 `STALE`","count 0 `stale`","D147-02",
 "RELEASE177-AUDIT.md","test-release177.py","30256 B","163 lines","15663 B","RELEASE177-snapshot","RELEASE177 effect",
 "HEALTH192-AUDIT.md","test-health192.py","24728 B","294 lines","5546 B","HEALTH192-snapshot","HEALTH192 effect","TRANSIENT-RACE","SHAFIX83 race verdict","health verdicts not folded beyond closure words","snapshot-or-absent PRESENT",
 "RELEASE174-AUDIT.md","test-release174.py","32132 B","170 lines","16568 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","RELEASE174 effect",
 "STOCKREADY37-AUDIT.md","test-stockready37.py","11402 B","158 lines","9759 B","D144-01","STOCKSESS35-AUDIT.md","test-stocksess35.py","13435 B","168 lines","11557 B","D144-02","STALE: 0","count 11 `STALE`","count 7 `STALE`","No STALE token found",
 "PITGATE31-AUDIT.md","test-pitgate31.py","8761 B","D141-02","nothing to quote verbatim as stale",
 "DEVSESS34-AUDIT.md","test-devsess34.py","19588 B","160 lines","6959 B","D142-01",
 "PHOTOREC32-AUDIT.md","test-photorec32.py","12253 B","133 lines","7383 B","D143-01",
 "PHONEREADY34-AUDIT.md","test-phoneready34.py","10640 B","129 lines","9586 B","D143-02","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3","count 10 `STALE`","count 3 `stale`","no STALE token found",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V150: 4","LIVE-RESIDUALS-V149: 4","TREE-LEAVES: 14","D150-01","D150-02",
 "D148-01","D148-02","D147-01","D147-02","D146-01","D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.","BOOT_bytes = parsed_int \u00d7 F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown \u2192 STOP all",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY39-folded-v151","STOCKSESS37-folded-v151","RELEASE183-snapshot","PHOTOREC34-carried-v150","PHONEREADY36-carried-v150","RELEASE182-snapshot","PITGATE33-carried-v149","DEVSESS36-carried-v149","PITGATE33-folded-v149","DEVSESS36-folded-v149","RELEASE181-snapshot","STOCKREADY38-carried-v148","STOCKSESS36-carried-v148","STOCKREADY38-folded-v148","STOCKSESS36-folded-v148","RELEASE179-snapshot","PHONEREADY35-carried-v147","SHAFIX84-carried-v147","RELEASE177-snapshot","PHOTOREC33-carried-v146","PITGATE32-carried-v145","DEVSESS35-carried-v145",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone \u2260 PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth151","logs/phase-hangsynth151-*.log","logs/phase-hangsynth151-probe.log","STOCKREADY39-folded-v151","STOCKSESS37-folded-v151","PHOTOREC34-carried-v150","PHONEREADY36-carried-v150","PITGATE33-carried-v149","DEVSESS36-carried-v149","PITGATE33-folded-v149","DEVSESS36-folded-v149","STOCKREADY38-carried-v148","STOCKSESS36-carried-v148","STOCKREADY38-carried effect","STOCKSESS36-carried effect","PITGATE33-carried effect","PITGATE33 effect","DEVSESS36-carried effect","DEVSESS36 effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE184-FOLDED","RELEASE183-FOLDED","RELEASE182-FOLDED","RELEASE181-FOLDED","PITGATE33-FOLDED-V151","DEVSESS36-FOLDED-V151","PHOTOREC33-FOLDED-V151","PHONEREADY35-FOLDED-V151","PITGATE32-FOLDED-V151","DEVSESS35-FOLDED-V151","STOCKREADY38-FOLDED-V151","STOCKSESS36-FOLDED-V151","SHAFIX84-FOLDED-V151","HEALTH192-FOLDED","PHOTOREC34-FOLDED-V151","PHONEREADY36-FOLDED-V151","PHOTOREC34-FOLDED-V149","PHONEREADY36-FOLDED-V149","STOCKREADY39-FOLDED-V150","STOCKSESS37-FOLDED-V150","RELEASE179-FOLDED"]:
        if bad in t: errs.append(f"BAD token at v151 (snapshot/carried only): {bad}")
    if t.count("| D151-01 |") != 1: errs.append(f"D151-01 rows={t.count(chr(124)+' D151-01 '+chr(124))} want 1")
    if t.count("| D151-02 |") != 1: errs.append(f"D151-02 rows={t.count(chr(124)+' D151-02 '+chr(124))} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v150 \u00a75 verbatim")
    seg = t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN") < 4: errs.append("obsolete rows <4")
    def live(name, toks, required=True):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT")
            if required: errs.append(f"live absent: {name}")
            return None
        s = p.read_text(encoding="utf-8", errors="replace"); print(f"present: {name} {p.stat().st_size} B")
        for tok in toks:
            if tok not in s: errs.append(f"live {name} missing: {tok}")
        return s
    def snap(name, toks):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT"); return
        s = p.read_text(encoding="utf-8", errors="replace")
        print(f"snapshot-or-absent: {name} PRESENT {p.stat().st_size} B tokens=" + ",".join(f"{tok}:{s.count(tok)}" for tok in toks))
    print(f"snapshot-or-absent: PITGATE33 logs count={len(list((ROOT/'logs').glob('phase-pitgate33-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate33').exists() else 'ABSENT'}")
    pg33 = live("PITGATE33-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","size=389","mtime_ns=1797012606081462440","389B","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1488896","1517568","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e"])
    if pg33 is not None:
        if pg33.count("STALE") != 0: errs.append(f"live PITGATE33 STALE count={pg33.count('STALE')} want 0")
        if pg33.count("stale") != 0: errs.append(f"live PITGATE33 stale count={pg33.count('stale')} want 0")
    print(f"snapshot-or-absent: DEVSESS36 logs count={len(list((ROOT/'logs').glob('phase-devsess36-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-devsess36').exists() else 'ABSENT'}")
    ds36 = live("DEVSESS36-AUDIT.md", ["SPEC-CURRENT","0 stale DEVSESS1 core tokens","f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4","8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4","8c4651f","9e44f179874847c369589714d11e4745a37d5726","9e44f17","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","36925baae5644921d928475fb7de253ab37776fd","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","67108864","1517568","1488896","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","No `STALE` DEVSESS1 token to list","APPLICABLE-4096","measured-dump-governs"])
    if ds36 is not None:
        if ds36.count("STALE") != 4: errs.append(f"live DEVSESS36 STALE count={ds36.count('STALE')} want 4")
        if ds36.count("stale") != 5: errs.append(f"live DEVSESS36 stale count={ds36.count('stale')} want 5")
    print(f"snapshot-or-absent: PHOTOREC33 logs count={len(list((ROOT/'logs').glob('phase-photorec33-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-photorec33').exists() else 'ABSENT'}")
    pr = live("PHOTOREC33-AUDIT.md", ["PHOTO-CURRENT","0 stale tokens","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","9e44f179874847c369589714d11e4745a37d5726","9e44f17","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","OUTCOME-CURRENT","No STALE item live against","gaps-not-stale","48 lines","159c2d4"])
    if pr is not None:
        if pr.count("STALE") != 7: errs.append(f"live PHOTOREC33 STALE count={pr.count('STALE')} want 7")
        if pr.count("stale") != 12: errs.append(f"live PHOTOREC33 stale count={pr.count('stale')} want 12")
    print(f"snapshot-or-absent: PITGATE32 logs count={len(list((ROOT/'logs').glob('phase-pitgate32-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-pitgate32').exists() else 'ABSENT'}")
    pg = live("PITGATE32-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","size=389","mtime_ns=1797012606081462440","389B","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1488896","1517568","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
    if pg is not None:
        if pg.count("STALE") != 0: errs.append(f"live PITGATE32 STALE count={pg.count('STALE')} want 0")
        if pg.count("stale") != 0: errs.append(f"live PITGATE32 stale count={pg.count('stale')} want 0")
    print(f"snapshot-or-absent: DEVSESS35 logs count={len(list((ROOT/'logs').glob('phase-devsess35-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-devsess35').exists() else 'ABSENT'}")
    ds = live("DEVSESS35-AUDIT.md", ["SPEC-CURRENT","0 stale DEVSESS1 core tokens","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","36925baae5644921d928475fb7de253ab37776fd","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","67108864","1517568","1488896","1533952","1542144","1564672","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","No `STALE` DEVSESS1 token to list","APPLICABLE-4096"])
    if ds is not None:
        if ds.count("STALE") != 4: errs.append(f"live DEVSESS35 STALE count={ds.count('STALE')} want 4")
        if ds.count("stale") != 5: errs.append(f"live DEVSESS35 stale count={ds.count('stale')} want 5")
    p32 = live("PHOTOREC32-AUDIT.md", ["PHOTO-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","48 lines","0 stale tokens","No STALE item live against"])
    if p32 is not None:
        if p32.count("STALE") != 7: errs.append(f"live PHOTOREC32 STALE count={p32.count('STALE')} want 7")
        if p32.count("stale") != 12: errs.append(f"live PHOTOREC32 stale count={p32.count('stale')} want 12")
    pr34 = live("PHONEREADY34-AUDIT.md", ["RUNBOOK-CURRENT","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3","STALE: 0","no STALE token found"])
    if pr34 is not None:
        if pr34.count("STALE") != 10: errs.append(f"live PHONEREADY34 STALE count={pr34.count('STALE')} want 10")
        if pr34.count("stale") != 3: errs.append(f"live PHONEREADY34 stale count={pr34.count('stale')} want 3")
    pr35 = live("PHONEREADY35-AUDIT.md", ["RUNBOOK-CURRENT","PHOTO-CURRENT","SPEC-CURRENT","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","21bbaf8a2caf9f324c745787262741a194301691","21bbaf8","52 lines","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","slot readiness 2/4","BOOT-SIZE-NOT-FOUND","67108864","size=389","lines <=52 (got 52)","no STALE token found","STALE list: empty","RUNBOOK-STALE"])
    if pr35 is not None:
        if pr35.count("STALE") != 10: errs.append(f"live PHONEREADY35 STALE count={pr35.count('STALE')} want 10")
        if pr35.count("stale") != 3: errs.append(f"live PHONEREADY35 stale count={pr35.count('stale')} want 3")
    pr34x = live("PHOTOREC34-AUDIT.md", ["PHOTO-CURRENT","0 stale tokens in","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","627871049c702d252f444767e810e6df7c1eb1ca","6278710","f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef","9e44f179874847c369589714d11e4745a37d5726","9e44f17","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","OUTCOME-CURRENT","No STALE item live against","gaps-not-stale","48 lines","PHOTO-STALE","159c2d4","80fde4b","093a3ae","cfdbd53"])
    if pr34x is not None:
        if pr34x.count("STALE") != 7: errs.append(f"live PHOTOREC34 STALE count={pr34x.count('STALE')} want 7")
        if pr34x.count("stale") != 12: errs.append(f"live PHOTOREC34 stale count={pr34x.count('stale')} want 12")
    print(f"snapshot-or-absent: PHOTOREC34 logs count={len(list((ROOT/'logs').glob('phase-photorec34-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-photorec34').exists() else 'ABSENT'}")
    pr36 = live("PHONEREADY36-AUDIT.md", ["RUNBOOK-CURRENT","PHOTO-CURRENT","SPEC-CURRENT","f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","627871049c702d252f444767e810e6df7c1eb1ca","6278710","21bbaf8a2caf9f324c745787262741a194301691","21bbaf8","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","52 lines","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","slot readiness 2/4","BOOT-SIZE-NOT-FOUND","67108864","size=389","lines <=52 (got 52)","no STALE token found","STALE list: empty","No STALE verbatim token to list","RUNBOOK-STALE"])
    if pr36 is not None:
        if pr36.count("STALE") != 10: errs.append(f"live PHONEREADY36 STALE count={pr36.count('STALE')} want 10")
        if pr36.count("stale") != 3: errs.append(f"live PHONEREADY36 stale count={pr36.count('stale')} want 3")
    print(f"snapshot-or-absent: PHONEREADY36 logs count={len(list((ROOT/'logs').glob('phase-phoneready36-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-phoneready36').exists() else 'ABSENT'}")
    live("RELEASE175-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864"], required=False)
    live("HEALTH192-AUDIT.md", ["TRANSIENT-RACE","SHAFIX83 race verdict","PHOTO-CURRENT","release174"], required=False)
    sf84 = live("SHAFIX84-AUDIT.md", ["TRANSIENT-RACE-STOP-no-edit","HEALTH192 FAIL already resolved, no edit","scripts/test-release174.py","16611 B","16568 B","32132 B","RESULT PASS","9e44f179874847c369589714d11e4745a37d5726","21bbaf8a2caf9f324c745787262741a194301691","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","FAIL  token 'STATUS157-AUDIT.md' present","FAIL  token 'RELEASE172-AUDIT.md' present","RESULT FAIL: 2 checks failed","Traceback 0","FAIL-STATE cleared","successor to RELEASE173"])
    if sf84 is not None:
        if sf84.count("STALE") != 0: errs.append(f"live SHAFIX84 STALE count={sf84.count('STALE')} want 0")
        if sf84.count("stale") != 0: errs.append(f"live SHAFIX84 stale count={sf84.count('stale')} want 0")
    sr38 = live("STOCKREADY38-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","No STALE token found","No STALE verbatim token to quote","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","4742 B","42 lines","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","8cedc7c","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3","36925baae5644921d928475fb7de253ab37776fd","36925ba","21bbaf8a2caf9f324c745787262741a194301691","21bbaf8","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","BL-PRESENT: YES","AP-PRESENT: YES","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","50958440","5853721210","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP","Gate: decompressed stock boot.img size must be \u2264 BOOT size else STOP","BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip","AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"])
    if sr38 is not None:
        if sr38.count("STALE") != 11: errs.append(f"live STOCKREADY38 STALE count={sr38.count('STALE')} want 11")
        if sr38.count("stale") != 1: errs.append(f"live STOCKREADY38 stale count={sr38.count('stale')} want 1")
    ss36 = live("STOCKSESS36-AUDIT.md", ["SPEC-CURRENT","STALE: 0","No STALE token found","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","4742 B","42 lines","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","8cedc7c","RUNBOOK-CURRENT","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","CP-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","50958440","5853721210","STOP until supplied","CP/CSC user-supply-needed","No temporal slot order asserted","CSC erases the phone, HOME_CSC keeps your data"])
    if ss36 is not None:
        if ss36.count("STALE") != 7: errs.append(f"live STOCKSESS36 STALE count={ss36.count('STALE')} want 7")
        if ss36.count("stale") != 1: errs.append(f"live STOCKSESS36 stale count={ss36.count('stale')} want 1")
    sr39 = live("STOCKREADY39-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","No STALE token found","No STALE verbatim token to quote","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","4742 B","42 lines","602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99c","627871049c702d252f444767e810e6df7c1eb1ca","6278710","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","8cedc7c","21bbaf8a2caf9f324c745787262741a194301691","21bbaf8","36925baae5644921d928475fb7de253ab37776fd","36925ba","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","BL-PRESENT: YES","AP-PRESENT: YES","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","50958440","5853721210","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP","Gate: decompressed stock boot.img size must be \u2264 BOOT size else STOP","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP \u2014 do not flash (same-session print-pit/pit-parse).","RUNBOOK-STALE","PHONEREADY36-AUDIT.md"])
    if sr39 is not None:
        if sr39.count("STALE") != 11: errs.append(f"live STOCKREADY39 STALE count={sr39.count('STALE')} want 11")
        if sr39.count("stale") != 1: errs.append(f"live STOCKREADY39 stale count={sr39.count('stale')} want 1")
    print(f"snapshot-or-absent: STOCKREADY39 logs count={len(list((ROOT/'logs').glob('phase-stockready39-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stockready39').exists() else 'ABSENT'}")
    ss37 = live("STOCKSESS37-AUDIT.md", ["SPEC-CURRENT","STALE: 0","No STALE token found","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","4742 B","42 lines","602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99c","627871049c702d252f444767e810e6df7c1eb1ca","6278710","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","8cedc7c","f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef","RUNBOOK-CURRENT","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN assignment map, WEBSTOCK1","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","50958440","5853721210","STOP until supplied","No temporal slot order asserted","CSC erases the phone, HOME_CSC keeps your data","Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP","need same-package CP+CSC files for 4-slot load","user download same-package needed"])
    if ss37 is not None:
        if ss37.count("STALE") != 7: errs.append(f"live STOCKSESS37 STALE count={ss37.count('STALE')} want 7")
        if ss37.count("stale") != 1: errs.append(f"live STOCKSESS37 stale count={ss37.count('stale')} want 1")
    print(f"snapshot-or-absent: STOCKSESS37 logs count={len(list((ROOT/'logs').glob('phase-stocksess37-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stocksess37').exists() else 'ABSENT'}")
    snap("RELEASE183-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT","PHOTO-CURRENT","SPEC-CURRENT"])
    snap("RELEASE182-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT","PHOTO-CURRENT","SPEC-CURRENT"])
    snap("RELEASE181-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT","SPEC-CURRENT"])
    snap("RELEASE179-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT","SPEC-CURRENT"])
    snap("RELEASE177-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864"])
    snap("RELEASE174-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged"])
    print(f"snapshot-or-absent: RELEASE183 logs count={len(list((ROOT/'logs').glob('phase-release183-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release183').exists() else 'ABSENT'} audit={'PRESENT' if (ROOT/'RELEASE183-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE182 logs count={len(list((ROOT/'logs').glob('phase-release182-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release182').exists() else 'ABSENT'} audit={'PRESENT' if (ROOT/'RELEASE182-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PHONEREADY35 logs count={len(list((ROOT/'logs').glob('phase-phoneready35-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-phoneready35').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: STOCKREADY38 logs count={len(list((ROOT/'logs').glob('phase-stockready38-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stockready38').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: STOCKSESS36 logs count={len(list((ROOT/'logs').glob('phase-stocksess36-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stocksess36').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE181 logs count={len(list((ROOT/'logs').glob('phase-release181-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release181').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE179 logs count={len(list((ROOT/'logs').glob('phase-release179-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release179').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE175 logs count={len(list((ROOT/'logs').glob('phase-release175-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release175').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: SHAFIX84 logs count={len(list((ROOT/'logs').glob('phase-shafix84-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-shafix84').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE177 logs count={len(list((ROOT/'logs').glob('phase-release177-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release177').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: HEALTH192 logs count={len(list((ROOT/'logs').glob('phase-health192-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-health192').exists() else 'ABSENT'}")
    live("PITGATE31-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","size=389"])
    d34 = live("DEVSESS34-AUDIT.md", ["SPEC-CURRENT","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","0 stale DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","size=389"])
    if d34 is not None:
        if d34.count("STALE") != 4: errs.append(f"live DEVSESS34 STALE count={d34.count('STALE')} want 4")
        if d34.count("stale") != 5: errs.append(f"live DEVSESS34 stale count={d34.count('stale')} want 5")
    live("STOCKREADY37-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
    live("STOCKSESS35-AUDIT.md", ["SPEC-CURRENT","STALE: 0","36925baae5644921d928475fb7de253ab37776fd"])
    for s in ["test-stockready39.py","test-stocksess37.py","test-hangsynth150.py","test-photorec34.py","test-phoneready36.py","test-pitgate33.py","test-devsess36.py","test-hangsynth149.py","test-stockready38.py","test-stocksess36.py","test-phoneready35.py","test-shafix84.py","test-photorec33.py","test-pitgate32.py","test-devsess35.py","test-pitgate31.py","test-devsess34.py","test-stockready37.py","test-stocksess35.py","test-hangsynth148.py","test-photorec32.py","test-phoneready34.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-release183.py","test-release182.py","test-release181.py","test-release179.py","test-release177.py","test-release175.py","test-health192.py","test-release174.py"]:
        p = ROOT/"scripts"/s
        print(f"snapshot harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent, not required)")
    dump = ROOT/"tmp/phase-flash-pit.txt"
    if dump.exists() and dump.stat().st_size <= 10000000:
        dsx = dump.read_text(encoding="utf-8", errors="replace")
        print(f"dump: {dump.stat().st_size} B Entry#={dsx.count('Entry #')}")
        if dump.stat().st_size != 389: errs.append(f"dump size={dump.stat().st_size} want 389")
        if dsx.count("Entry #") != 0: errs.append("dump Entry # nonzero")
    return errs

def main():
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        copy = SCRATCH/"HANGSYNTH151-AUDIT.md"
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
    print("PASS hangsynth151: chain PASS-L5, STOCKREADY39+STOCKSESS37 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
