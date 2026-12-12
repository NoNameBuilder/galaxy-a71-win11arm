#!/usr/bin/env python3
"""test-hangsynth27.py — stdlib harness for acpi/HANGSYNTH27-AUDIT.md.

Asserts: delta-row count vs token (1) + sequential D27 numbering, old/new
verdict pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D27-01 GUIDE42 landed STOCK-READY L40 in-place CP/CSC absent 42/42,
rollback BL/AP present + CP/CSC user-supply-needed token),
tokens (HOME_CSC, PASS-L5, READINESS-CHAIN: PASS-L5, 67108864, FD12 sha+desc89;
L5 PASS only with landed FD12BUILD sha+desc — img-alone never suffices),
TRIAGE2 fixed3/obsolete4 restated (obsolete exact4 unchanged), DEVICE-GATE
quotes + thresholds + BOOT 67108864 size-GO all / flash STOP pending device
dump+photo, residual confirm/no-reorder vs v25, tree 14 verbatim vs
HANGSYNTH26 §5, §6 DEVSESS1 tokens, reclaim HOLD token.
Live: TEST-GUIDE :527-530 exact (working + git show HEAD:), GUIDE42 /
STOCK-READY L40 + 42 lines, WEBSTOCK1 / RELEASE22 / FD12BUILD / DEVSESS1
tokens; STOCKZIP1 census tokens; RELEASE23 + STATUS30 snapshot-or-absent
prints (HOME_CSC-or-CP token as found where present).
--seed flips 67108864 -> 67108865 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth27.py [--seed]
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH27-AUDIT.md"
V25 = ROOT / "acpi" / "HANGSYNTH26-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth27"
GUIDE42 = ROOT / "GUIDE42-AUDIT.md"
STATUS30 = ROOT / "STATUS30-AUDIT.md"
STOCKREADY = ROOT / "STOCK-READY.md"
STOCKZIP1 = ROOT / "STOCKZIP1-AUDIT.md"
DEVSESS1 = ROOT / "DEVSESS1-AUDIT.md"
RELEASE23 = ROOT / "RELEASE23-AUDIT.md"
RELEASE22 = ROOT / "RELEASE22-AUDIT.md"
WEBSTOCK1 = ROOT / "WEBSTOCK1-AUDIT.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D27-01", "— (v26 recheck: census sentence live in STOCK-READY L40 worktree, no GUIDE42 audit landed; STOCKZIP1 census audit only, CP/CSC files verified ABSENT 2/4 slots)", "GUIDE42-LANDED-STOCKREADY-L40-CP-CSC-ABSENT-42LINES"),
]
THRESHOLDS = ["1488896", "1517568", "1533952", "1542144", "1564672"]
FIXED3 = ["scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py"]
OBSOLETE4 = ["scripts/test-guide35.py", "scripts/test-outcome4.py",
             "scripts/test-specx2.py", "scripts/test-guide33.py"]
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
TG_LINES = {
    527: "Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).",
    528: "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.",
    529: "BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.",
    530: "Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.",
}
L40 = "Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. No temporal slot order asserted."
BL_ZIP = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_ZIP = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "PASS-L5", "HOME_CSC", "8388608", "67108864", "16384",
    "TEST-GUIDE.md:527-530", "snapshot-or-absent", "boot-cause NONE",
    "device effect: none", "harness effect:", "device-gate effect:",
    "STOCK-READY.md", "STOCK-READY.md:40", "SLOT-ORDER-PROVEN",
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
    "Load each file into its slot", "SM-A715F", "A715FXXSBDXB1",
    "boot.img.lz4", "strong-exact-secondary",
    "CSC erases the phone, HOME_CSC keeps your data",
    "You can't send the compressed file to the device",
    "BL→BL; AP→AP; CP→CP; CSC or HOME_CSC→CSC slot",
    "42/42", "42 lines", "L40 replaced in place",
    "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP",
    "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP",
    "STOCKZIP1-AUDIT.md", "GUIDE42-AUDIT.md",
    "GUIDE42-LANDED-STOCKREADY-L40-CP-CSC-ABSENT-42LINES",
    "CP/CSC user-supply-needed", "slot readiness 2/4",
    "need same-package CP+CSC files for 4-slot load",
    "BL-PRESENT: YES", "AP-PRESENT: YES", "CP-PRESENT: NO", "CSC-PRESENT: NO",
    "HOME_CSC-PRESENT: NO", "DL_CP_CSC_DXB1_COUNT=0", "50958440", "5853721210",
    "CP/CSC exact-build packages are still not verified on disk per WEBSTOCK1 §4",
    "CP and CSC/HOME_CSC packages matching the exact build/region are not verified on disk in the docs read",
    "not verified on disk", "RELEASE23-AUDIT.md", "STATUS30-AUDIT.md", "CLAIMS: 13",
    "RELEASE23-AUDIT.md",
    "DEVSESS1-AUDIT.md", "bisect first", "Measured dump governs",
    "APPLICABLE-4096", BISECT_SHA, "adb absent expected",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "BOOT upload successful", "no reboot command", "heimdall detect",
    "RELEASE22-AUDIT.md", "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7",
    "BLOCKER-REFINED: 1", "READINESS-CHAIN: PRESENT-L1-L5",
    "CHAIN-STATE-CHANGED: 0",
    "WEBSTOCK1-AUDIT.md",
    "BOOT `67108864` size-GO all", "flash STOP pending",
    "device dump+photo", "device print-pit+photo", "web ≠ on-device dump",
    "web PIT is not a device dump", "BOOT_bytes=67108864", "16384×4096",
    "type8 UFS sourced", "thresholds all size-GO",
    "853c87ce", FD12_FD_SHA, "descriptor count 89 both methods", "desc 89",
    "BUILD PASS rc0", "img-alone ≠ PASS", "PRESENT-UNVERIFIED",
    "FD12BUILD-AUDIT.md", "sha+desc",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS", "L5 FD12 PASS",
    "335784", "56034", "6664",
    "BOOT_bytes = parsed_int × F", "BOOT-SIZE-NOT-FOUND", "Exit: 0 found, 2 not found",
    "exit 2", "no PIT dump on host", "BOOT block count UNKNOWN",
    "no device photo evidence", "MemoryBaseAddress=", "SEC era", "DXE era",
    "PIT-BOOT-OVERSIZE", "fit UNKNOWN", "+30720", "protocol order, not pure size order",
    "smallest first-flash candidate", "not immediate next flash", "R08→R11→R09",
    "OBSOLETE-BY-DESIGN", "FAIL-by-design",
    "scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py",
    "scripts/test-guide35.py", "scripts/test-outcome4.py",
    "scripts/test-specx2.py", "scripts/test-guide33.py",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 1",
    "LIVE-RESIDUALS-V27: 4", "CONFIRMED same as v26",
    "Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
    "Joint memmap interaction outside modelled margins",
    "DISK-RECLAIM-TOKEN", "HOLD-now reclaimable 0 B", "1366644356",
    "2026-12-12T20:26:37", "DF_FREE_NOW 8911900672", "+1469980672",
    "Download mode", "print-pit", "pit-parse", "PHOTO-INTAKE",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "BOOT_bytes = parsed_int × F", "PIT-BOOT-OVERSIZE",
               "fit UNKNOWN", "8388608", "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
               "web PIT is not a device dump", "BOOT `67108864` size-GO all",
               "flash STOP pending", "device dump+photo",
               "no PIT dump on host", "no device photo evidence", "MemoryBaseAddress=",
               "HOME_CSC", "SLOT-ORDER-PROVEN", "not verified on disk",
               "Measured dump governs", "bisect first", "CP/CSC user-supply-needed"]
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
        if re.match(r"\| D27-\d+ \|", line):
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
        f"{label}: boot-cause NONE on every D27 row ({len(dlines)} rows)")
    req(len(dlines) == 1 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D27 row")
    req(len(dlines) == 1 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D27 row")
    req(len(dlines) == 1 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D27 row")
    req(len(dlines) == 1 and "GUIDE42-AUDIT.md" in dlines[0]
        and "STOCK-READY.md" in dlines[0] and "L40 replaced in place" in dlines[0]
        and "42/42" in dlines[0]
        and "BL-PRESENT: YES" in dlines[0] and "AP-PRESENT: YES" in dlines[0]
        and "CP-PRESENT: NO" in dlines[0] and "CSC-PRESENT: NO" in dlines[0]
        and "HOME_CSC-PRESENT: NO" in dlines[0] and "DL_CP_CSC_DXB1_COUNT=0" in dlines[0]
        and "2 of 4" in dlines[0]
        and "CP/CSC user-supply-needed" in dlines[0]
        and "not verified on disk" in dlines[0] and "HOME_CSC" in dlines[0]
        and "SLOT-ORDER-PROVEN" in dlines[0] and "CP→CP" in dlines[0]
        and "boot.img.lz4" in dlines[0]
        and "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP" in dlines[0],
        f"{label}: D27-01 GUIDE42 landed L40 CP/CSC absent rollback token")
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
    req("no GUIDE42/RELEASE23/STATUS30 file" in text
        and "unchanged by GUIDE42 /" in text,
        f"{label}: D27 rows add/remove no obsolete (obsolete set unchanged exact4)")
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
    req("CONFIRMED same as v26" in text, f"{label}: residuals confirm/no-reorder vs v26 token")
    req("LIVE-RESIDUALS-V27: 4" in text, f"{label}: LIVE-RESIDUALS-V27: 4 token")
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
        v25dt = [l for l in V25.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        same = dt == v25dt
        req(same, f"{label}: DT lines verbatim vs HANGSYNTH26 ({len(dt)}=={len(v25dt)})")
        if not same:
            for a, b in zip(dt, v25dt):
                if a != b:
                    print(f"  DT diff got: {a}\n  DT diff exp: {b}"); break
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH26 read ({e})")
    s6 = sec(text, "## 6.", "## 7.")
    for tok in ["Download mode", "print-pit", "pit-parse", "R08→R11→R09", "PHOTO-INTAKE",
                "heimdall detect", "Measured dump governs", "bisect", "adb absent expected"]:
        req(tok in s6, f"{label}: §6 DEVSESS1 sequence token {tok!r} present")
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
        r = subprocess.run(["git", "show", "HEAD:TEST-GUIDE.md"], capture_output=True, text=True, cwd=ROOT, timeout=30)
        hl = r.stdout.splitlines()
        req(r.returncode == 0 and all((hl[n - 1] if len(hl) >= n else "") == w for n, w in TG_LINES.items()),
            "git show HEAD:TEST-GUIDE.md :527-530 exact lines (GUIDE40@HEAD)")
    except Exception as e:
        req(False, f"git show HEAD check ({e})")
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
    req(tok(WEBSTOCK1, "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN", "SM-A715F",
            "A715FXXSBDXB1", "boot.img.lz4", "Load each file into its slot",
            "not verified on disk", BL_ZIP, AP_ZIP,
            "CP or CSC/HOME_CSC files are present on disk"),
        "WEBSTOCK1 landed + SLOT-ORDER-PROVEN/per-slot tokens live")
    req(tok(RELEASE22, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7",
            "BLOCKER-REFINED: 1", "SLOT-ORDER-PROVEN",
            "CP/CSC/HOME_CSC exact-build packages not verified on disk"),
        "RELEASE22 landed + G7 CP/CSC unverified tokens live")
    req(tok(DEVSESS1, "1517568", "1488896", "APPLICABLE-4096",
            "BOOT_bytes = parsed_int × F", "Measured dump governs",
            "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
            "heimdall print-pit > tmp/phase-flash-pit.txt",
            "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
            "adb absent expected", BISECT_SHA),
        "DEVSESS1 landed + bisect-first/measured-governs tokens live")
    # STOCKZIP1 snapshot-or-absent: ABSENT folded in audit; if landed by live
    # check time, HOME_CSC-or-CP token as found — never fabricate a verdict.
    if STOCKZIP1.is_file():
        req(tok(STOCKZIP1, "HOME_CSC") or tok(STOCKZIP1, "CP"),
            "STOCKZIP1 present at live check HOME_CSC-or-CP token as found (snapshot print below)")
        req(tok(STOCKZIP1, "BL-PRESENT: YES", "AP-PRESENT: YES", "CP-PRESENT: NO",
                "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO", "DL_CP_CSC_DXB1_COUNT=0"),
            "STOCKZIP1 landed census tokens live (BL/AP YES, CP/CSC NO)")
    else:
        req(True, "STOCKZIP1-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    # RELEASE23 snapshot-or-absent: PRESENT folded in audit §0; tokens as found.
    if RELEASE23.is_file():
        req(tok(RELEASE23, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7"),
            "RELEASE23 present at live check PASS/BLOCKED tokens as found (snapshot print below)")
    else:
        req(True, "RELEASE23-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    # STATUS30 snapshot-or-absent: PRESENT folded in audit §0; tokens as found.
    if STATUS30.is_file():
        req(tok(STATUS30, "CLAIMS: 13", "CHANGED: 2", "UNCHANGED: 11")
            or tok(STATUS30, "HOME_CSC") or tok(STATUS30, "CP"),
            "STATUS30 present at live check CLAIMS/HOME_CSC-or-CP token as found (snapshot print below)")
    else:
        req(True, "STATUS30-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    req(tok(FD12BUILD, FD12_FD_SHA, "89"),
        "FD12BUILD landed + FD sha/desc89 tokens live")
    req(tok(V25, "READINESS-CHAIN: PASS-L5", "67108864"),
        "HANGSYNTH26 base present + PASS-L5 tokens live")
    print(f"snapshot-only: STOCKZIP1 lexists={os.path.lexists(STOCKZIP1)} "
          f"test-stockzip1 lexists={os.path.lexists(ROOT / 'scripts' / 'test-stockzip1.py')} "
          f"tmp-stockzip1 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-stockzip1')} "
          f"RELEASE23 lexists={os.path.lexists(RELEASE23)} "
          f"GUIDE42 lexists={os.path.lexists(GUIDE42)} STATUS30 lexists={os.path.lexists(STATUS30)} "
          f"RELEASE22 lexists={os.path.lexists(RELEASE22)} "
          f"DEVSESS1 lexists={os.path.lexists(DEVSESS1)}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH27-AUDIT.md"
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
