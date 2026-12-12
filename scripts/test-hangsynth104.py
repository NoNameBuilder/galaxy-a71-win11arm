#!/usr/bin/env python3
"""test-hangsynth104.py — stdlib harness for acpi/HANGSYNTH104-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth104.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH104_AUDIT", ROOT/"acpi/HANGSYNTH104-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH103-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth104"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V104: 4","LIVE-RESIDUALS-V103: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "PITGATE19-CARRIED-NO-NEW-PITGATE20-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND","PITGATE20-AUDIT.md","test-pitgate20.py","PITGATE19-AUDIT.md","test-pitgate19.py","8670 B","7511 B","version folded PITGATE19-carried",
 "STOCKSESS22-CARRIED-SPEC-CURRENT-7239865-STALE0-FLASH-STOP-UNCHANGED","STOCKSESS22-AUDIT.md","test-stocksess22.py","14218 B","11799 B","7239865004e928306c729bdf495ce47e1eb37e12","7239865","DL_CP_CSC_DXB1_COUNT=0",
 "DEVSESS21-CARRIED-NO-NEW-DEVSPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED","DEVSESS21-AUDIT.md","test-devsess21.py","17763 B","3894 B","version folded DEVSESS21-carried",
 "PITGATE19-FOLDED-V100-CARRIED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND",
  "DEVSESS22-FOLDED-SPEC-CURRENT-7239865-STALE0-FLASH-STOP-UNCHANGED","DEVSESS22-AUDIT.md","test-devsess22.py","18841 B","4025 B","version folded DEVSESS22","DEVSESS23-AUDIT.md","test-devsess23.py","RELEASE111-AUDIT.md","test-release111.py","27646 B","15371 B","RELEASE111 effect","48907 B","9603 B",
 "329b31ec857478b29510eb0e336f76d547dc5f0b","329b31e","RUNBOOK-CURRENT",
 "RELEASE110-AUDIT.md","test-release110.py","27730 B","15298 B","RELEASE110 effect","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "RELEASE109-carried effect","logs/phase-hangsynth103-*",
 "count 0 `STALE`",
 "STALE: 0","No STALE token found — nothing to quote verbatim as stale","no live-stale STOCKSESS1 token",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO",
 "slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "user download same-package needed","Odin on Windows","NO-EVIDENCE",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)",
 "D104-01","D103-01","D102-01","D101-01","D100-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "tmp/phase-hangsynth104","logs/phase-hangsynth104-*.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","snapshot-or-absent",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "PITGATE20-FOLDED" in t: errs.append("BAD pitgate20 folded token at v104 (absent)")
    if "DEVSESS23-FOLDED" in t: errs.append("BAD devsess23 folded token at v104 (absent)")
    if "PITGATE20-CARRIED-FLASH" in t: errs.append("BAD pitgate20 carried token at v103")
    if "STOCKSESS22-FOLDED-SPEC-CURRENT" in t: errs.append("BAD stocksess22 folded token at v103 (carried)")
    for row in ["D104-01","D103-01","D102-01","D101-01","D100-01"]:
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v103 §5 verbatim")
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
    live("DEVSESS23-AUDIT.md", ["SPEC-CURRENT"], required=False)
    live("DEVSESS22-AUDIT.md", ["SPEC-CURRENT","7239865004e928306c729bdf495ce47e1eb37e12","7239865","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","67108864","APPLICABLE-4096"])
    live("RELEASE111-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("PITGATE20-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND"], required=False)
    live("PITGATE19-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
    live("RELEASE110-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE109-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("STOCKSESS22-AUDIT.md", ["SPEC-CURRENT","7239865004e928306c729bdf495ce47e1eb37e12","7239865","STALE: 0","No STALE token found","nothing to quote verbatim as stale","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","1517568","RUNBOOK-CURRENT","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load","user download same-package needed","Odin fact (Windows only"])
    live("DEVSESS21-AUDIT.md", ["SPEC-CURRENT","329b31ec857478b29510eb0e336f76d547dc5f0b","329b31e","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND","1517568","measured-dump-governs"])
    for s in ["test-pitgate19.py","test-hangsynth103.py","test-stocksess22.py","test-devsess21.py","test-devsess22.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-pitgate20.py","test-release110.py","test-release109.py","test-devsess23.py","test-release111.py"]:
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
        copy = SCRATCH/"HANGSYNTH104-AUDIT.md"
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
    print("PASS hangsynth104: chain PASS-L5, D104-01 DEVSESS23-absent DEVSESS22-folded flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
