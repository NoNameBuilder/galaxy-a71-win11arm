#!/usr/bin/env python3
"""test-hangsynth92.py — stdlib harness for acpi/HANGSYNTH92-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth92.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH92_AUDIT", ROOT/"acpi/HANGSYNTH92-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH91-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth92"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","SPEC-CURRENT","SPEC-STALE",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "fd10e1ea54a120cda0bdddc00d653707e3d911b4","fd10e1e",
  "d89975f1b3abdb7c7eabf63c33137f122be85991","d89975f",
  "6ba012e9a1378bd96f3a83325801fcd8ab7e1f35","6ba012e","Stale count: 0 DEVSESS1 core tokens",
 "Execution stays gated (spec-ready ≠ executed)",
 "READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED 0","UNCHANGED 7",
 "f126b665e9719c4106ae0d35727b0cf772b92724","f126b66","STALE: 0",
 "No STALE token found — nothing to quote verbatim as stale",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0",
 "slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load",
 "user download same-package needed","Odin fact (Windows only","NO-EVIDENCE",
 "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP",
 "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP",
 "RUNBOOK-CURRENT","81a61ef697866bde912abf4cabe3df993bfe2d26","81a61ef",
 "de3948362bd730439c2c831342b6714c22606d04","de39483",
 "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2","c10d4bc",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V92: 4","LIVE-RESIDUALS-V91: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "DEVSESS17-FOLDED-SPEC-CURRENT-FD10E1E-STALE0-FLASH-STOP-UNCHANGED",
  "STOCKSESS17-FOLDED-SPEC-CURRENT-D89975F-STALE0-FLASH-STOP-UNCHANGED",
 "PITGATE15-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND",
  "PITGATE16-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND",
  "DEVSESS18-FOLDED-SPEC-CURRENT-BAB4323-STALE0-FLASH-STOP-UNCHANGED",
  "bab4323c622dc8e8413d3308c8aab2bbf9b2e344","bab4323",
  "010b8177d0ba24b3c1a23accaa5e1540a7774f51",
 "STOCKSESS16-FOLDED-SPEC-CURRENT-F126B66-STALE0-FLASH-STOP-UNCHANGED",
 "No `STALE` DEVSESS1 token to list","## STALE search (verbatim)",
 "D92-01","D91-01","D90-01","D89-01","D88-01","D87-01","D86-01","D85-01","D84-01","D83-01","D82-01","D81-01",
 "test-pitgate16.py","test-devsess18.py","test-release95.py","test-release94.py","test-stocksess17.py","test-stockready16.py","test-release93.py","test-release92.py","test-devsess17.py","test-pitgate15.py","test-release91.py","test-release90.py","test-stocksess16.py","test-stockready15.py","test-release89.py",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "tmp/phase-hangsynth92","logs/phase-hangsynth92-*.log","LIVE-RESIDUALS-V92: 4","LIVE-RESIDUALS-V91: 4","97533 B",
  "DEVSESS19-FOLDED-SPEC-CURRENT-9779394-STALE0-FLASH-STOP-UNCHANGED","RELEASE98-AUDIT.md","test-release98.py","28660 B","15707 B","28264 B","15588 B","PITGATE17-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND","8675 B","7509 B","test-pitgate17.py",
  "977939417929662d845c80a97eacc12ce922d913","9779394","17533 B","test-devsess19.py",
  "RELEASE97-AUDIT.md","DEVSESS19-AUDIT.md","PITGATE17-AUDIT.md",
  "STOCKSESS18-FOLDED-SPEC-CURRENT-010B817-STALE0-FLASH-STOP-UNCHANGED",
  "010b8177d0ba24b3c1a23accaa5e1540a7774f51","010b817",
  "734e6ab1271e2e0bb0a49171027612666fdbaa8d","734e6ab",
  "28462 B","test-stocksess18.py","test-stockready17.py","test-release96.py","D90-01",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "PITGATE15-FOLDED-SPEC-STALE" in t: errs.append("BAD stale folded verdict")
    if "DEVSESS17-FOLDED-SPEC-STALE" in t: errs.append("BAD stale devsess17 verdict")
    if "STOCKSESS17-FOLDED-SPEC-STALE" in t: errs.append("BAD stale stocksess17 verdict")
    if "PITGATE16-FOLDED-FLASH-STOP-CHANGED" in t: errs.append("BAD pitgate16 verdict")
    if "DEVSESS18-FOLDED-SPEC-STALE" in t: errs.append("BAD stale devsess18 verdict")
    if "STOCKSESS18-FOLDED-SPEC-STALE" in t: errs.append("BAD stale stocksess18 verdict")
    if "PITGATE17-FOLDED-FLASH-STOP-CHANGED" in t: errs.append("BAD pitgate17 verdict")
    if "DEVSESS19-FOLDED-SPEC-STALE" in t: errs.append("BAD stale devsess19 verdict")
    if t.count("| D92-") != 1: errs.append(f"D92 rows={t.count('| D92-')} want 1")
    if t.count("| D91-") != 1: errs.append(f"D91 rows={t.count('| D91-')} want 1")
    if t.count("| D90-") != 1: errs.append(f"D90 rows={t.count('| D90-')} want 1")
    if t.count("| D89-") != 1: errs.append(f"D89 rows={t.count('| D89-')} want 1")
    if t.count("| D88-") != 1: errs.append(f"D88 rows={t.count('| D88-')} want 1")
    if t.count("| D87-") != 1: errs.append(f"D87 rows={t.count('| D87-')} want 1")
    if t.count("| D86-") != 1: errs.append(f"D86 rows={t.count('| D86-')} want 1")
    if t.count("| D85-") != 1: errs.append(f"D85 rows={t.count('| D85-')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v91 §5 verbatim")
    seg = t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN") < 4: errs.append("obsolete rows <4")
    def live(name, toks):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT"); return
        s = p.read_text(encoding="utf-8", errors="replace"); print(f"present: {name} {p.stat().st_size} B")
        for tok in toks:
            if tok not in s: errs.append(f"live {name} missing: {tok}")
    live("STOCKSESS18-AUDIT.md", ["SPEC-CURRENT","010b8177d0ba24b3c1a23accaa5e1540a7774f51","010b817","STALE: 0","No STALE token found","nothing to quote verbatim as stale","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","734e6ab1271e2e0bb0a49171027612666fdbaa8d"])
    live("PITGATE17-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    live("DEVSESS19-AUDIT.md", ["SPEC-CURRENT","977939417929662d845c80a97eacc12ce922d913","9779394","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","67108864","1517568"])
    live("RELEASE97-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND"])
    live("STOCKREADY17-AUDIT.md", ["RUNBOOK-CURRENT","734e6ab1271e2e0bb0a49171027612666fdbaa8d","734e6ab","STALE: 0","No STALE token","found — nothing to quote verbatim as stale","CP-PRESENT: NO","slot readiness 2/4","SPEC-CURRENT"])
    live("RELEASE98-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"])
    live("RELEASE96-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND"])
    live("DEVSESS18-AUDIT.md", ["SPEC-CURRENT","bab4323c622dc8e8413d3308c8aab2bbf9b2e344","bab4323","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","## STALE search (verbatim)","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND"])
    live("PITGATE16-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    live("RELEASE95-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND","SPEC-CURRENT","bab4323c622dc8e8413d3308c8aab2bbf9b2e344"])
    live("RELEASE94-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND"])
    live("STOCKSESS17-AUDIT.md", ["SPEC-CURRENT","d89975f1b3abdb7c7eabf63c33137f122be85991","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35"])
    live("STOCKREADY16-AUDIT.md", ["RUNBOOK-CURRENT","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35","STALE: 0","CP-PRESENT: NO","slot readiness 2/4"])
    live("RELEASE93-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND"])
    live("RELEASE92-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND"])
    live("DEVSESS17-AUDIT.md", ["SPEC-CURRENT","SPEC-STALE","fd10e1ea54a120cda0bdddc00d653707e3d911b4","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","## STALE search (verbatim)","Execution stays gated (spec-ready ≠ executed)"])
    live("PITGATE15-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs"])
    live("RELEASE91-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND"])
    live("RELEASE90-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"])
    live("STOCKSESS16-AUDIT.md", ["SPEC-CURRENT","f126b665e9719c4106ae0d35727b0cf772b92724","STALE: 0","CP-PRESENT: NO","slot readiness 2/4"])
    live("DEVSESS16-AUDIT.md", ["SPEC-CURRENT","c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2"])
    live("PITGATE14-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND"])
    for s in ["test-pitgate16.py","test-devsess18.py","test-stocksess17.py","test-stockready16.py","test-stocksess18.py","test-stockready17.py","test-release92.py","test-devsess17.py","test-pitgate15.py","test-release91.py","test-release90.py","test-stocksess16.py","test-hangsynth90.py","test-hangsynth89.py","test-hangsynth88.py","test-pitgate17.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-release93.py","test-release94.py","test-release95.py","test-release96.py","test-devsess19.py","test-release97.py","test-release98.py","test-hangsynth91.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent)")
    return errs

def main():
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        copy = SCRATCH/"HANGSYNTH92-AUDIT.md"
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
    print("PASS hangsynth92: chain PASS-L5, D92-01 DEVSESS19 SPEC-CURRENT 9779394 STALE0 STOP, PITGATE17/STOCKSESS18/DEVSESS18/PITGATE16 carried, RELEASE98/RELEASE97 snapshot, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
