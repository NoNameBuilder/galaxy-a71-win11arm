#!/usr/bin/env python3
"""test-hangsynth29.py — stdlib harness for acpi/HANGSYNTH29-AUDIT.md.

Asserts: delta-row count vs token (1) + D29 numbering, old/new verdict
pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D29-01 DEVSESS2 SPEC-CURRENT 0 stale, HEAD b6042383, not SPEC-STALE;
GUIDE42 L40 CP/CSC absent 2/4 carried), tokens (PASS-L5,
READINESS-CHAIN: PASS-L5, 67108864, FD12 sha+desc89; L5 PASS only with
landed FD12BUILD sha+desc — img-alone never suffices), TRIAGE2
fixed3/obsolete4 restated (obsolete exact4 unchanged), DEVICE-GATE
quotes + thresholds + BOOT 67108864 size-GO all / flash STOP pending
device dump+photo, residual confirm/no-reorder vs v28, tree 14 verbatim
vs HANGSYNTH28 §5, §6 DEVSESS1/DEVSESS2 tokens, reclaim HOLD token.
Live: TEST-GUIDE :527-530 exact (working file only, no git),
GUIDE42/STOCK-READY L40 + 42 lines, DEVSESS1/DEVSESS2 tokens,
FD12BUILD tokens; RELEASE25 + STATUS33 snapshot-or-absent prints.
--seed flips 67108864 -> 67108865 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth29.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH29-AUDIT.md"
V28 = ROOT / "acpi" / "HANGSYNTH28-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth29"
GUIDE42 = ROOT / "GUIDE42-AUDIT.md"
DEVSESS2 = ROOT / "DEVSESS2-AUDIT.md"
RELEASE25 = ROOT / "RELEASE25-AUDIT.md"
STATUS33 = ROOT / "STATUS33-AUDIT.md"
STOCKREADY = ROOT / "STOCK-READY.md"
DEVSESS1 = ROOT / "DEVSESS1-AUDIT.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D29-01", "— (v28 snapshot: DEVSESS2-AUDIT.md ABSENT in sibling snapshots, DEVSESS1 spec not yet re-validated at current HEAD, no SPEC-CURRENT verdict token landed)", "DEVSESS2-SPEC-CURRENT-NO-STALE-TOKENS"),
]
THRESHOLDS = ["1488896", "1517568", "1533952", "1542144", "1564672"]
FIXED3 = ["scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py"]
OBSOLETE4 = ["scripts/test-guide35.py", "scripts/test-outcome4.py",
             "scripts/test-specx2.py", "scripts/test-guide33.py"]
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
HEAD29 = "b6042383062a6455b8b85cbc05b0f2b918824f1a"
PARENT29 = "d70cea05a5043b663fe39578218da6fc434b43ac"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
TG_LINES = {
    527: "Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).",
    528: "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.",
    529: "BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.",
    530: "Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.",
}
L40 = "Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. No temporal slot order asserted."
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "PASS-L5", "67108864", "snapshot-or-absent",
    "boot-cause NONE", "device effect: none", "harness effect:", "device-gate effect:",
    "DEVSESS2-AUDIT.md", "DEVSESS2-SPEC-CURRENT-NO-STALE-TOKENS", "SPEC-CURRENT", "SPEC-STALE",
    "0 stale DEVSESS1 core tokens", "Stale count: 0", HEAD29, PARENT29,
    "adb absent expected", "F = 4096", "APPLICABLE-4096", "Measured dump governs",
    "bisect first", "spec-currency words only", "flash STOP unchanged",
    "spec-ready ≠ executed", "measured dump ≠ flash GO",
    "RELEASE25-AUDIT.md", "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7",
    "BLOCKER-REFINED: 1", "READINESS-CHAIN: PRESENT-L1-L5", "CHAIN-STATE-CHANGED: 0",
    "STATUS33-AUDIT.md", "ABSENT at snapshot",
    "HOME_CSC", "SLOT-ORDER-PROVEN", "CP/CSC user-supply-needed", "slot readiness 2/4",
    "BL-PRESENT: YES", "AP-PRESENT: YES", "CP-PRESENT: NO", "CSC-PRESENT: NO",
    "HOME_CSC-PRESENT: NO", "42/42", "8388608",
    "BOOT `67108864` size-GO all", "flash STOP pending", "device dump+photo",
    "device print-pit+photo", "web ≠ on-device dump", "web PIT is not a device dump",
    "BOOT_bytes=67108864", "16384×4096", "thresholds all size-GO",
    "853c87ce", FD12_FD_SHA, "descriptor count 89 both methods", "desc 89",
    "BUILD PASS rc0", "img-alone ≠ PASS", "PRESENT-UNVERIFIED", "FD12BUILD-AUDIT.md", "sha+desc",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS", "L5 FD12 PASS",
    "335784", "56034", "6664",
    "BOOT_bytes = parsed_int × F", "BOOT-SIZE-NOT-FOUND", "exit 2",
    "no PIT dump on host", "BOOT block count UNKNOWN", "no device photo evidence",
    "MemoryBaseAddress=", "SEC era", "DXE era", "PIT-BOOT-OVERSIZE", "fit UNKNOWN", "+30720",
    "protocol order, not pure size order", "smallest first-flash candidate",
    "not immediate next flash", "R08→R11→R09",
    "OBSOLETE-BY-DESIGN", "FAIL-by-design",
    "scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py",
    "scripts/test-guide35.py", "scripts/test-outcome4.py",
    "scripts/test-specx2.py", "scripts/test-guide33.py",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 1",
    "LIVE-RESIDUALS-V29: 4", "CONFIRMED same as v28",
    "Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
    "Joint memmap interaction outside modelled margins",
    "DISK-RECLAIM-TOKEN", "HOLD-now reclaimable 0 B", "1366644356",
    "2026-12-12T20:26:37", "DF_FREE_NOW 8911900672", "+1469980672",
    "Download mode", "print-pit", "pit-parse", "PHOTO-INTAKE", BISECT_SHA,
    "heimdall detect", "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "BOOT upload successful", "no reboot command", "adb absent expected",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "BOOT_bytes = parsed_int × F", "PIT-BOOT-OVERSIZE",
               "fit UNKNOWN", "8388608", "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
               "web PIT is not a device dump", "BOOT `67108864` size-GO all",
               "flash STOP pending", "device dump+photo", "no PIT dump on host",
               "no device photo evidence", "MemoryBaseAddress=", "HOME_CSC",
               "SLOT-ORDER-PROVEN", "Measured dump governs", "bisect first",
               "CP/CSC user-supply-needed", "SPEC-CURRENT"]
LINKS = ["L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
         "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS", "L5 FD12 PASS"]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
         "Joint memmap interaction outside modelled margins"]


def sec(text, a, b):
    return text.split(a, 1)[1].split(b, 1)[0] if a in text else ""


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    pairs, dlines = [], []
    for line in text.splitlines():
        if re.match(r"\| D29-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 1 and all("boot-cause none" in l.lower() for l in dlines),
        f"{label}: boot-cause NONE on every D29 row ({len(dlines)} rows)")
    req(len(dlines) == 1 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D29 row")
    req(len(dlines) == 1 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D29 row")
    req(len(dlines) == 1 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D29 row")
    req(len(dlines) == 1 and "DEVSESS2-AUDIT.md" in dlines[0]
        and "SPEC-CURRENT" in dlines[0] and "SPEC-STALE" in dlines[0]
        and "0 stale" in dlines[0] and HEAD29 in dlines[0] and PARENT29 in dlines[0]
        and "adb absent expected" in dlines[0] and "F = 4096" in dlines[0]
        and "APPLICABLE-4096" in dlines[0] and "flash STOP unchanged" in dlines[0]
        and "spec-currency words only" in dlines[0]
        and "BL-PRESENT: YES" in dlines[0] and "CP-PRESENT: NO" in dlines[0]
        and "HOME_CSC" in dlines[0] and "SLOT-ORDER-PROVEN" in dlines[0]
        and "CP/CSC user-supply-needed" in dlines[0] and "2/4" in dlines[0],
        f"{label}: D29-01 DEVSESS2 SPEC-CURRENT 0-stale token")
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    fixed, obsolete = [], []
    for line in text.splitlines():
        mm = re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|", line)
        if mm:
            (fixed if mm.group(2).strip().startswith("FIXED") else
             obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed == FIXED3, f"{label}: TRIAGE2 fixed exact3 {fixed}")
    req(obsolete == OBSOLETE4, f"{label}: TRIAGE2 obsolete exact4 updated {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN") >= 4, f"{label}: OBSOLETE-BY-DESIGN token repeated")
    req("no DEVSESS2/RELEASE25/STATUS33 file" in text
        and "unchanged by DEVSESS2 /" in text,
        f"{label}: D29 rows add/remove no obsolete (obsolete set unchanged exact4)")
    if "| L5 FD12 PASS |" in text:
        ok = False
        if FD12BUILD.is_file():
            t = FD12BUILD.read_text(errors="replace")
            ok = bool(re.search(r"\b[0-9a-f]{64}\b", t) and re.search(r"(descriptor|desc)\D{0,20}\d+", t, re.I))
        req(ok, f"{label}: L5 PASS only with FD12BUILD audit sha+desc tokens")
        req(FD12_FD_SHA in text and "descriptor count 89" in text,
            f"{label}: L5 PASS quotes FD12BUILD FD sha + desc89 tokens")
    else:
        req(False, f"{label}: L5 token as found (PASS) present")
    s2 = sec(text, "## 2.", "## 3.")
    pos = [s2.find(x) for x in LINKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos), f"{label}: chain L1..L5 order {pos}")
    s3 = sec(text, "## 3.", "## 4.")
    for tok in GATE_TOKENS:
        req(tok in s3, f"{label}: DEVICE-GATE token {tok[:50]!r} in §3")
    for tok in THRESHOLDS:
        req(tok in s3, f"{label}: DEVICE-GATE threshold {tok!r} in §3")
    req("CONFIRMED same as v28" in text, f"{label}: residuals confirm/no-reorder vs v28 token")
    req("LIVE-RESIDUALS-V29: 4" in text, f"{label}: LIVE-RESIDUALS-V29: 4 token")
    s4 = sec(text, "## 4.", "## 5.")
    pos = [s4.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14", f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)], f"{label}: DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,
        f"{label}: tree-leaf count statement verbatim")
    dt = [l for l in text.splitlines() if re.match(r"\| DT-\d+ \|", l)]
    try:
        v28dt = [l for l in V28.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        same = dt == v28dt
        req(same, f"{label}: DT lines verbatim vs HANGSYNTH28 ({len(dt)}=={len(v28dt)})")
        if not same:
            for a, b in zip(dt, v28dt):
                if a != b:
                    print(f"  DT diff got: {a}\n  DT diff exp: {b}"); break
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH28 read ({e})")
    s6 = sec(text, "## 6.", "## 7.")
    for tok in ["Download mode", "print-pit", "pit-parse", "R08→R11→R09", "PHOTO-INTAKE",
                "heimdall detect", "Measured dump governs", "bisect", "adb absent expected",
                "SPEC-CURRENT", "67108864"]:
        req(tok in s6, f"{label}: §6 DEVSESS1/DEVSESS2 sequence token {tok!r} present")
    dtok = [l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok) == 1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],
        f"{label}: reclaim HOLD token one line in §3 ({len(dtok)})")
    return fails


def tok(path, *toks):
    try:
        t = path.read_text(errors="replace")
    except OSError:
        return False
    return all(x in t for x in toks)


def live_check():
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  live: {msg}")
        if not cond:
            fails.append(msg)

    try:
        lines = TESTGUIDE.read_text(errors="replace").splitlines()
        for n, want in TG_LINES.items():
            got = lines[n - 1] if len(lines) >= n else ""
            req(got == want, f"TEST-GUIDE.md:{n} exact line")
    except OSError as e:
        req(False, f"TEST-GUIDE read ({e})")
    try:
        sl = STOCKREADY.read_text(errors="replace").splitlines()
        req(len(sl) == 42 and len(sl) <= 42, f"STOCK-READY live 42 lines (42/42) got {len(sl)}")
        req(len(sl) >= 40 and sl[39] == L40, "STOCK-READY.md:40 GUIDE42 L40 verbatim live")
        req(tok(STOCKREADY, "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP",
                "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP",
                "HOME_CSC", "SLOT-ORDER-PROVEN"),
            "STOCK-READY ≤BOOT gates L10/L37 + HOME_CSC tokens live")
    except OSError as e:
        req(False, f"STOCK-READY read ({e})")
    req(tok(GUIDE42, "SLOT-ORDER-PROVEN", "HOME_CSC", "42 lines", "L40",
            "CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO",
            "slot readiness 2/4", "STOCK-READY.md"),
        "GUIDE42 landed + SLOT-ORDER-PROVEN/HOME_CSC/42/CP-CSC-absent tokens live")
    req(tok(DEVSESS1, "1517568", "1488896", "APPLICABLE-4096",
            "BOOT_bytes = parsed_int × F", "Measured dump governs",
            "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
            "heimdall print-pit > tmp/phase-flash-pit.txt",
            "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
            "adb absent expected", BISECT_SHA),
        "DEVSESS1 landed + bisect-first/measured-governs tokens live")
    # DEVSESS2 snapshot-or-absent: LANDED folded in audit; tokens as found.
    if DEVSESS2.is_file():
        req(tok(DEVSESS2, "SPEC-CURRENT", "SPEC-STALE", "67108864", "APPLICABLE-4096",
                "adb absent expected", "F = 4096", HEAD29),
            "DEVSESS2 present at live check SPEC-CURRENT/not-SPEC-STALE tokens as found (snapshot print below)")
    else:
        req(True, "DEVSESS2-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    # RELEASE25 snapshot-or-absent: PRESENT in-flight folded in audit §0.
    if RELEASE25.is_file():
        req(tok(RELEASE25, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7")
            or tok(RELEASE25, "HOME_CSC") or tok(RELEASE25, "CP"),
            "RELEASE25 present at live check PASS/BLOCKED or HOME_CSC-or-CP tokens as found (snapshot print below)")
    else:
        req(True, "RELEASE25-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    # STATUS33 snapshot-or-absent: ABSENT folded in audit §0; successor ok.
    if STATUS33.is_file():
        req(True, "STATUS33 present at live check (successor landing after snapshot, snapshot-or-absent in audit)")
    else:
        req(True, "STATUS33-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    req(tok(FD12BUILD, FD12_FD_SHA, "89"),
        "FD12BUILD landed + FD sha/desc89 tokens live")
    req(tok(V28, "READINESS-CHAIN: PASS-L5", "67108864"),
        "HANGSYNTH28 base present + PASS-L5 tokens live")
    print(f"snapshot-only: DEVSESS2 lexists={os.path.lexists(DEVSESS2)} "
          f"test-devsess2 lexists={os.path.lexists(ROOT / 'scripts' / 'test-devsess2.py')} "
          f"tmp-devsess2 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-devsess2')} "
          f"RELEASE25 lexists={os.path.lexists(RELEASE25)} tmp-release25 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-release25')} "
          f"STATUS33 lexists={os.path.lexists(STATUS33)} tmp-status33 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-status33')} "
          f"GUIDE42 lexists={os.path.lexists(GUIDE42)} "
          f"DEVSESS1 lexists={os.path.lexists(DEVSESS1)}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH29-AUDIT.md"
        seeded = text.replace("67108864", "67108865")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped token 67108864 -> 67108865 in {seed} (flipped={flipped})")
        fails = check(seeded, "seed")
        try: seed.unlink()
        except OSError: pass
        try: TMP.rmdir()
        except OSError: pass
        after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        print(f"seed: production audit sha unchanged={before == after}")
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed"); return 1
        print("RESULT PASS (seed UNEXPECTED)"); return 0
    fails = check(text, "audit")
    fails += live_check()
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
