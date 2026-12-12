#!/usr/bin/env python3
"""test-hangsynth125.py — stdlib harness for acpi/HANGSYNTH125-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth125.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH125_AUDIT", ROOT/"acpi/HANGSYNTH125-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH124-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth125"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V125: 4","LIVE-RESIDUALS-V124: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "STOCKSESS29-FOLDED-V124-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS29-AUDIT.md","test-stocksess29.py","14054 B","182 lines","10198 B","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","ec580bf","version folded STOCKSESS29","version folded PITGATE26 at v125","STOCKSESS29-carried if STOCKSESS30 absent","STOCKSESS28-carried predecessor","STOCKSESS30-AUDIT.md","test-stocksess30.py","STOCKSESS30-AUDIT.md` ABSENT","acpi/STOCKSESS30-AUDIT.md","RELEASE143-AUDIT.md","test-release143.py","27063 B","149 lines","14847 B","RELEASE143 effect","RELEASE142-AUDIT.md","test-release142.py","27078 B","14876 B","RELEASE142 effect",
 "DEVSESS28-FOLDED-V123-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS28-AUDIT.md","test-devsess28.py","18853 B","147 lines","6477 B","e4a84422b318396791844ca5145c050a64f6d06d","e4a8442","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","no live-stale DEVSESS1 token","Execution stays gated","version folded DEVSESS28","version folded PITGATE26 at v125","DEVSESS28-carried if DEVSESS29 absent","DEVSESS27-carried predecessor",
 "DEVSESS29-AUDIT.md","test-devsess29.py","DEVSESS29-AUDIT.md` ABSENT","acpi/DEVSESS29-AUDIT.md",
 "PITGATE25-FOLDED-V122-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE25-AUDIT.md","test-pitgate25.py","8526 B","173 lines","7511 B","version folded DEVSESS28","PITGATE25-carried if PITGATE26 absent","PITGATE24-carried predecessor",
 "PITGATE26-FOLDED-V125-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE26-AUDIT.md","test-pitgate26.py","8526 B","173 lines","7511 B","version folded PITGATE26","version folded PITGATE26 at v125","PITGATE26-carried if PITGATE27 absent","PITGATE27-AUDIT.md","test-pitgate27.py","PITGATE27-AUDIT.md` ABSENT","acpi/PITGATE27-AUDIT.md",
 "STOCKSESS28-FOLDED-V121-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS28-AUDIT.md","test-stocksess28.py","13664 B","174 lines","10064 B","STOCKSESS28-carried if STOCKSESS29 absent","STOCKSESS27-carried predecessor",
 "STOCKSESS29-AUDIT.md` PRESENT",
 "RELEASE141-AUDIT.md","test-release141.py","27254 B","149 lines","14973 B","RELEASE141 effect",
 "RELEASE140-AUDIT.md","test-release140.py","27139 B","14881 B","RELEASE140 effect",
 "RELEASE139-AUDIT.md","test-release139.py","27097 B","150 lines","14888 B","RELEASE139 effect","RELEASE138-AUDIT.md","test-release138.py","27071 B","14842 B","RELEASE138 effect",
 "DEVSESS27-CARRIED-V119-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS27-AUDIT.md","test-devsess27.py","18843 B","149 lines","6532 B","debe2b90149ce9f3cb9ed2e55775b64c36700bc6","debe2b9",
 "RELEASE134-AUDIT.md","test-release134.py","27160 B","148 lines","14684 B","RELEASE134 effect","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "RELEASE136-AUDIT.md","test-release136.py","27084 B","147 lines","14956 B","RELEASE136 effect",
 "PITGATE24-CARRIED-V118-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE24-AUDIT.md","test-pitgate24.py","8711 B","175 lines","count 0 `STALE`","count 0 `stale`","nothing live-stale to quote verbatim",
 "RELEASE133-AUDIT.md","test-release133.py","27890 B","15098 B","RELEASE133 effect",
 "STOCKSESS27-CARRIED-V117-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS27-AUDIT.md","test-stocksess27.py","12591 B","155 lines","9729 B","e276c21e949809d542cccb3b30e7c306f558fbc9","e276c21","STALE: 0","No STALE token found — nothing to quote verbatim as stale","no live-stale STOCKSESS1 token","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
 "DEVSESS26-CARRIED-V116-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS26-AUDIT.md","test-devsess26.py","18685 B","146 lines","21075aadaf61351bb5a35ae4a086986483411e1b","21075aa",
 "PITGATE23-CARRIED-V115-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE23-AUDIT.md","test-pitgate23.py","8625 B",
 "STOCKSESS26-CARRIED-V114-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","9f1a63bbc616fb0cc4f5dc882052480826226c56","9f1a63b",
 "DEVSESS25-CARRIED-V113-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS25-AUDIT.md","test-devsess25.py","18638 B","145 lines","009c477a449a1fbaadc9e71482cc885f16ab98ff","009c477",
 "PITGATE22-CARRIED-V112-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED",
 "test-release132.py","29451 B","15889 B","RELEASE132 effect",
 "test-release131.py","30343 B","161 lines","15919 B","RELEASE131 effect",
 "test-release129.py","30781 B","164 lines","17387 B","RELEASE129 effect",
 "118188 B","500 lines","20258 B","HANGSYNTH124-AUDIT.md","HANGSYNTH125-AUDIT.md",
 "CSC-PRESENT: NO","HOME_CSC-PRESENT: NO",
 "user download same-package needed","Odin on Windows","NO-EVIDENCE",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D118-01","D117-01","D116-01","D115-01","D114-01","D113-01","D112-01","D111-01","D110-01","D109-01","D108-01","D107-01","D106-01","D105-01","D104-01","D103-01","D102-01","D101-01","D100-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "tmp/phase-hangsynth125","logs/phase-hangsynth125-*.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "STOCKSESS30-FOLDED" in t: errs.append("BAD stocksess30 folded token at v125 (absent)")
    if "RELEASE143-FOLDED" in t: errs.append("BAD release143 folded token at v125 (snapshot only)")
    if "RELEASE142-FOLDED" in t: errs.append("BAD release142 folded token at v125 (snapshot only)")
    if "RELEASE141-FOLDED" in t: errs.append("BAD release141 folded token at v125 (snapshot only)")
    if "RELEASE140-FOLDED" in t: errs.append("BAD release140 folded token at v125 (snapshot only)")
    if "RELEASE139-FOLDED" in t: errs.append("BAD release139 folded token at v125 (snapshot only)")
    if "RELEASE138-FOLDED" in t: errs.append("BAD release138 folded token at v125 (snapshot only)")
    if "RELEASE136-FOLDED" in t: errs.append("BAD release136 folded token at v125 (snapshot only)")
    if "DEVSESS29-FOLDED" in t: errs.append("BAD devsess29 folded token at v125 (absent)")
    if "STOCKSESS29-FOLDED-V124" not in t: errs.append("BAD stocksess29 folded token missing at v124")
    if "PITGATE27-FOLDED" in t: errs.append("BAD pitgate27 folded token at v125 (absent)")
    if "PITGATE26-FOLDED-V125" not in t: errs.append("BAD pitgate26 folded token missing at v125")
    if "DEVSESS28-FOLDED-V123" not in t: errs.append("BAD devsess28 folded token missing at v124")
    if "| D120-01 |" in t: errs.append("BAD D120-01 row (v120 DELTA-ROWS 0)")
    if t.count("STOCKSESS29-carried if STOCKSESS30 absent") < 1: errs.append("BAD stocksess29-carried statement missing")
    if t.count("PITGATE26-carried if PITGATE27 absent") < 1: errs.append("BAD pitgate26-carried statement missing")
    if t.count("DEVSESS28-carried if DEVSESS29 absent") < 1: errs.append("BAD devsess28-carried statement missing")
    for row in ["D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D118-01","D117-01","D116-01","D115-01","D114-01","D113-01","D112-01"]:
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT missing")
    if "ec580bf" not in t: errs.append("SPEC-CURRENT @ec580bf missing")
    if "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8" not in t: errs.append("SPEC-CURRENT @ec580bf31... missing")
    if "e4a8442" not in t: errs.append("SPEC-CURRENT @e4a8442 missing")
    if "e4a84422b318396791844ca5145c050a64f6d06d" not in t: errs.append("SPEC-CURRENT @e4a84422... missing")
    if "debe2b9" not in t: errs.append("SPEC-CURRENT @debe2b9 missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v124 §5 verbatim")
    seg = t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN") < 4: errs.append("obsolete rows <4")
    def live(name, toks, required=True):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT")
            if required: errs.append(f"live absent: {name}")
            return
        s = p.read_text(encoding="utf-8", errors="replace"); print(f"present: {name} {p.stat().st_size} B")
        for tok in toks:
            if tok not in s: errs.append(f"live {name} missing: {tok}")
    live("DEVSESS28-AUDIT.md", ["SPEC-CURRENT","e4a84422b318396791844ca5145c050a64f6d06d","e4a8442","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","67108864","1517568","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","Execution stays gated","BOOT-SIZE-NOT-FOUND","rc=2"])
    print(f"snapshot-or-absent: DEVSESS29-AUDIT.md {'PRESENT '+str((ROOT/'DEVSESS29-AUDIT.md').stat().st_size)+' B' if (ROOT/'DEVSESS29-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/DEVSESS29-AUDIT.md {'PRESENT' if (ROOT/'acpi/DEVSESS29-AUDIT.md').exists() else 'ABSENT'}")
    live("DEVSESS27-AUDIT.md", ["SPEC-CURRENT","debe2b90149ce9f3cb9ed2e55775b64c36700bc6","debe2b9","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","67108864","1517568","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","Execution stays gated","BOOT-SIZE-NOT-FOUND","rc=2"])
    live("PITGATE25-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    live("PITGATE24-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    live("PITGATE26-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","PITGATE25-AUDIT.md"])
    print(f"snapshot-or-absent: PITGATE27-AUDIT.md {'PRESENT '+str((ROOT/'PITGATE27-AUDIT.md').stat().st_size)+' B' if (ROOT/'PITGATE27-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/PITGATE27-AUDIT.md {'PRESENT' if (ROOT/'acpi/PITGATE27-AUDIT.md').exists() else 'ABSENT'}")
    live("STOCKSESS28-AUDIT.md", ["SPEC-CURRENT","e4a84422b318396791844ca5145c050a64f6d06d","e4a8442","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","1517568","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"])
    live("STOCKSESS29-AUDIT.md", ["SPEC-CURRENT","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","ec580bf","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","1517568","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
    print(f"snapshot-or-absent: STOCKSESS30-AUDIT.md {'PRESENT '+str((ROOT/'STOCKSESS30-AUDIT.md').stat().st_size)+' B' if (ROOT/'STOCKSESS30-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/STOCKSESS30-AUDIT.md {'PRESENT' if (ROOT/'acpi/STOCKSESS30-AUDIT.md').exists() else 'ABSENT'}")
    live("STOCKSESS27-AUDIT.md", ["SPEC-CURRENT","e276c21e949809d542cccb3b30e7c306f558fbc9","e276c21","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","1517568","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"])
    live("STOCKSESS26-AUDIT.md", ["SPEC-CURRENT","9f1a63bbc616fb0cc4f5dc882052480826226c56","STALE: 0","CP-PRESENT: NO","1517568"], required=False)
    live("DEVSESS26-AUDIT.md", ["SPEC-CURRENT","21075aadaf61351bb5a35ae4a086986483411e1b","21075aa","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","67108864","1517568","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","Execution stays gated","BOOT-SIZE-NOT-FOUND"])
    live("PITGATE23-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    live("DEVSESS25-AUDIT.md", ["SPEC-CURRENT","009c477a449a1fbaadc9e71482cc885f16ab98ff","009c477","Stale count: 0 DEVSESS1 core tokens","0 stale DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","1517568","67108864"])
    live("PITGATE22-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs"])
    print(f"snapshot-or-absent: RELEASE141-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE141-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE141-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE143-AUDIT.md {'PRESENT ' if (ROOT/'RELEASE143-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: acpi/RELEASE143-AUDIT.md {'PRESENT' if (ROOT/'acpi/RELEASE143-AUDIT.md').exists() else 'ABSENT'}")
    live("RELEASE143-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE142-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE141-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE140-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE139-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE138-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE136-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE134-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE133-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE132-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE131-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE129-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("STOCKSESS25-AUDIT.md", ["SPEC-CURRENT","9b82943028066302ccad63b343d586807c9932da","STALE: 0"], required=False)
    for s in ["test-devsess28.py","test-devsess27.py","test-pitgate25.py","test-pitgate24.py","test-stocksess28.py","test-stocksess27.py","test-stocksess26.py","test-devsess26.py","test-pitgate23.py","test-devsess25.py","test-pitgate22.py","test-hangsynth123.py","test-stocksess29.py","test-pitgate26.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-devsess29.py","test-pitgate27.py","test-stocksess30.py","test-release143.py","test-release142.py","test-release141.py","test-release140.py","test-release139.py","test-release138.py","test-release136.py","test-release134.py","test-release133.py","test-release132.py","test-release131.py","test-release130.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent)")
    dump = ROOT/"tmp/phase-flash-pit.txt"
    if dump.exists() and dump.stat().st_size <= 10000000:
        ds = dump.read_text(encoding="utf-8", errors="replace")
        print(f"dump: {dump.stat().st_size} B Entry#={ds.count('Entry #')}")
        if dump.stat().st_size != 389: errs.append(f"dump size={dump.stat().st_size} want 389")
        if ds.count("Entry #") != 0: errs.append("dump Entry # nonzero")
    return errs

def main():
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        copy = SCRATCH/"HANGSYNTH125-AUDIT.md"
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
    print("PASS hangsynth125: chain PASS-L5, PITGATE26-folded D125-01 (PITGATE27 absent, DELTA-ROWS 1) gate words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
