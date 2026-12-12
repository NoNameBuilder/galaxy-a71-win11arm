#!/usr/bin/env python3
"""test-hangsynth33.py — stdlib harness for acpi/HANGSYNTH33-AUDIT.md.

Asserts: delta-row count vs token (2) + D33 numbering, old/new verdict
pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D33-01 SHAFIX50 hangsynth30 FIXED GUIDE43 L40 LIVE-GUARD disposition;
D33-02 PITGATE2 junk dump 389 parser rc2 flash STOP unchanged if junk
dump), tokens (PASS-L5, READINESS-CHAIN: PASS-L5, 67108864, FD12 sha+desc89;
L5 PASS only with landed FD12BUILD sha+desc — img-alone never suffices),
TRIAGE2 fixed3/obsolete4 restated (obsolete exact4 unchanged),
DEVICE-GATE quotes + thresholds + BOOT 67108864 size-GO all / flash STOP
pending device dump+photo, residual confirm/no-reorder vs v32, tree 14
verbatim vs HANGSYNTH32 §5, §6 tokens, reclaim HOLD token.
Live: TEST-GUIDE :527-530 exact (working file only, no git),
GUIDE43/STOCK-READY L40 core + 42 lines, FD12BUILD tokens, SHAFIX50 +
test-hangsynth30.py GUIDE43-L40 tokens, PITGATE2 tokens + dump stat
389/0 Entry # + pit-parse.py sha256; RELEASE29 snapshot-or-absent print;
Downloads CP/CSC DXB1 count 0 live.
--seed flips PASS-L5 -> PASS-L9 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth33.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH33-AUDIT.md"
V32 = ROOT / "acpi" / "HANGSYNTH32-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth33"
SHAFIX50 = ROOT / "SHAFIX50-AUDIT.md"
HS30 = ROOT / "scripts" / "test-hangsynth30.py"
PITGATE2 = ROOT / "PITGATE2-AUDIT.md"
RELEASE29 = ROOT / "RELEASE29-AUDIT.md"
PITPARSE = ROOT / "scripts" / "pit-parse.py"
DUMP = ROOT / "tmp" / "phase-flash-pit.txt"
STOCKREADY = ROOT / "STOCK-READY.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D33-01", "test-hangsynth30.py LIVE-GUARD stale GUIDE42 L40 pin FAIL rc1 (GUIDE43 fold superseded exact-line pin)", "SHAFIX50-HANGSYNTH30-FIXED-GUIDE43-L40-LIVE-GUARD"),
    ("D33-02", "v32 gate words generic PIT dump absent, BOOT 67108864 size-GO, flash STOP pending same-session print-pit+photo", "PITGATE2-JUNK-DUMP389-PARSER-RC2-FLASH-STOP-UNCHANGED"),
]
THRESHOLDS = ["1488896", "1517568", "1533952", "1542144", "1564672"]
FIXED3 = ["scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py"]
OBSOLETE4 = ["scripts/test-guide35.py", "scripts/test-outcome4.py",
             "scripts/test-specx2.py", "scripts/test-guide33.py"]
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PITPARSE_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
TG_LINES = {
    527: "Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).",
    528: "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.",
    529: "BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.",
    530: "Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.",
}
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "PASS-L5", "67108864", "snapshot-or-absent",
    "boot-cause NONE", "device effect: none", "harness effect:", "device-gate effect:",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 2",
    "SHAFIX50-AUDIT.md", "SHAFIX50-HANGSYNTH30-FIXED-GUIDE43-L40-LIVE-GUARD",
    "LIVE-GUARD", "FIXED", "STOCK-READY.md:40 GUIDE42 L40 verbatim live",
    "STOCK-READY.md:40 GUIDE43 L40 verbatim live", "GUIDE43 L40 verbatim live",
    "need same-package CP+CSC files for 4-slot load", "SUPPLY-SOURCE-FOUND",
    "slot readiness 2/4", "CP-PRESENT: NO", "SLOT-ORDER-PROVEN",
    "No temporal slot order asserted.", "STOP-until-CP/CSC-supplied", "STOP until supplied",
    "scripts/test-hangsynth30.py", "RESULT PASS",
    "PITGATE2-AUDIT.md", "PITGATE2-JUNK-DUMP389-PARSER-RC2-FLASH-STOP-UNCHANGED",
    "size=389", "389 B junk", "Entry #", "BOOT-SIZE-NOT-FOUND", "exit 2",
    "parsed_int", "BOOT_bytes = parsed_int × F", PITPARSE_SHA,
    "APPLICABLE-4096", "PIT-BOOT-OVERSIZE", "measured-dump-governs",
    "Measured dump governs", "flash STOP unchanged if junk dump",
    "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
    "RELEASE29-AUDIT.md", "RELEASE29-AUDIT.md` is ABSENT",
    "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND", "GUIDE43-AUDIT.md",
    "Odin on Windows only", "#502", "NO-EVIDENCE",
    "no Windows boot attempt in this stock session",
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
    "Windows-boot DEVICE-GATE unchanged", "rollback STOP unchanged",
    "BOOT `67108864` size-GO all", "flash STOP pending", "device dump+photo",
    "device print-pit+photo", "web ≠ on-device dump", "web PIT is not a device dump",
    "BOOT_bytes=67108864", "16384×4096", "thresholds all size-GO", "8388608",
    "853c87ce", FD12_FD_SHA, "descriptor count 89 both methods", "desc 89",
    "BUILD PASS rc0", "img-alone ≠ PASS", "PRESENT-UNVERIFIED", "FD12BUILD-AUDIT.md", "sha+desc",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS", "L5 FD12 PASS",
    "335784", "56034", "6664",
    "no PIT dump on host", "BOOT block count UNKNOWN", "no device photo evidence",
    "MemoryBaseAddress=", "SEC era", "DXE era", "fit UNKNOWN", "+30720",
    "protocol order, not pure size order", "smallest first-flash candidate",
    "not immediate next flash", "R08→R11→R09",
    "OBSOLETE-BY-DESIGN", "FAIL-by-design",
    "scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py",
    "scripts/test-guide35.py", "scripts/test-outcome4.py",
    "scripts/test-specx2.py", "scripts/test-guide33.py",
    "LIVE-RESIDUALS-V33: 4", "CONFIRMED same as v32",
    "Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
    "Joint memmap interaction outside modelled margins",
    "DISK-RECLAIM-TOKEN", "HOLD-now reclaimable 0 B", "1366644356",
    "2026-12-12T20:26:37", "DF_FREE_NOW 8911900672", "+1469980672",
    "Download mode", "print-pit", "pit-parse", "PHOTO-INTAKE", BISECT_SHA,
    "heimdall detect", "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "BOOT upload successful", "no reboot command", "adb absent expected",
    "SPEC-CURRENT", "STALE: 0", "F = 4096",
    "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "user download same-package needed", "Samfrew fetched", "Samfw corroborates",
    "DL_CP_CSC_DXB1_COUNT=0", "50958440", "5853721210",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "BOOT_bytes = parsed_int × F", "PIT-BOOT-OVERSIZE",
               "fit UNKNOWN", "8388608", "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
               "web PIT is not a device dump", "BOOT `67108864` size-GO all",
               "flash STOP pending", "device dump+photo", "no PIT dump on host",
               "no device photo evidence", "MemoryBaseAddress=",
               "Measured dump governs", "PITGATE2-AUDIT.md", "PITGATE2 effect",
               "size=389", "389 B junk", "Entry #", "parsed_int", PITPARSE_SHA,
               "measured-dump-governs", "flash STOP unchanged if junk dump",
               "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
               "SHAFIX50", "GUIDE43 L40 verbatim live",
               "STOP-until-CP/CSC-supplied", "Odin on Windows only", "#502",
               "NO-EVIDENCE", "Windows-boot DEVICE-GATE", "flash STOP",
               "SUPPLY-SOURCE-FOUND", "CP-PRESENT: NO", "slot readiness 2/4"]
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
        if re.match(r"\| D33-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 2 and all("boot-cause none" in l.lower() for l in dlines),
        f"{label}: boot-cause NONE on every D33 row ({len(dlines)} rows)")
    req(len(dlines) == 2 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D33 row")
    req(len(dlines) == 2 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D33 row")
    req(len(dlines) == 2 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D33 row")
    req(len(dlines) == 2 and "SHAFIX50-AUDIT.md" in dlines[0]
        and "LIVE-GUARD" in dlines[0] and "FIXED" in dlines[0]
        and "STOCK-READY.md:40 GUIDE42 L40 verbatim live" in dlines[0]
        and "STOCK-READY.md:40 GUIDE43 L40 verbatim live" in dlines[0]
        and "need same-package CP+CSC files for 4-slot load" in dlines[0]
        and "slot readiness 2/4" in dlines[0] and "CP-PRESENT: NO" in dlines[0],
        f"{label}: D33-01 SHAFIX50 LIVE-GUARD FIXED GUIDE43 L40 token")
    req(len(dlines) == 2 and "PITGATE2-AUDIT.md" in dlines[1]
        and "size=389" in dlines[1] and "389 B junk" in dlines[1]
        and "Entry #" in dlines[1] and "BOOT-SIZE-NOT-FOUND" in dlines[1]
        and "parsed_int" in dlines[1] and PITPARSE_SHA in dlines[1]
        and "67108864" in dlines[1] and "APPLICABLE-4096" in dlines[1]
        and "PIT-BOOT-OVERSIZE" in dlines[1] and "measured-dump-governs" in dlines[1]
        and "flash STOP unchanged if junk dump" in dlines[1]
        and "Gate: image size must be ≤ BOOT size else STOP" in dlines[1],
        f"{label}: D33-02 PITGATE2 junk389 parser-rc2 STOP-unchanged token")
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
    req("no SHAFIX50 file" in text and "unchanged by SHAFIX50 /" in text,
        f"{label}: D33 rows add/remove no obsolete (obsolete set unchanged exact4)")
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
    req("CONFIRMED same as v32" in text, f"{label}: residuals confirm/no-reorder vs v32 token")
    req("LIVE-RESIDUALS-V33: 4" in text, f"{label}: LIVE-RESIDUALS-V33: 4 token")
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
        v32dt = [l for l in V32.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        same = dt == v32dt
        req(same, f"{label}: DT lines verbatim vs HANGSYNTH32 ({len(dt)}=={len(v32dt)})")
        if not same:
            for a, b in zip(dt, v32dt):
                if a != b:
                    print(f"  DT diff got: {a}\n  DT diff exp: {b}"); break
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH32 read ({e})")
    s6 = sec(text, "## 6.", "## 7.")
    for tok in ["Download mode", "print-pit", "pit-parse", "R08→R11→R09", "PHOTO-INTAKE",
                "heimdall detect", "Measured dump governs", "bisect", "adb absent expected",
                "SPEC-CURRENT", "67108864", "STOP-until-CP/CSC-supplied",
                "Odin on Windows only", "#502", "slot readiness 2/4",
                "STALE: 0", "rollback STOP unchanged", "STOCKSESS2-AUDIT.md",
                "no Windows boot attempt in this stock session", "SUPPLY-SOURCE-FOUND",
                "WEBSTOCK2-AUDIT.md", "GUIDE43-AUDIT.md", "SHAFIX50-AUDIT.md",
                "GUIDE43 L40 verbatim live", "PITGATE2-AUDIT.md", "size=389",
                "BOOT-SIZE-NOT-FOUND", "flash STOP unchanged if junk dump",
                "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
                "user download same-package needed", "unchanged in substance"]:
        req(tok in s6, f"{label}: §6 sequence token {tok!r} present")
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
        core = ("slot readiness 2/4" in sl[39] and "need same-package CP+CSC files for 4-slot load" in sl[39]
                and "No temporal slot order asserted." in sl[39] and "SUPPLY-SOURCE-FOUND" in sl[39]) if len(sl) >= 40 else False
        req(core, "STOCK-READY.md:40 GUIDE43 L40 core SUPPLY-SOURCE-FOUND tokens live")
        req(tok(STOCKREADY, "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP",
                "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP",
                "HOME_CSC", "SLOT-ORDER-PROVEN"),
            "STOCK-READY ≤BOOT gates L10/L37 + HOME_CSC tokens live")
    except OSError as e:
        req(False, f"STOCK-READY read ({e})")
    req(tok(FD12BUILD, FD12_FD_SHA, "89"), "FD12BUILD landed + FD sha/desc89 tokens live")
    req(tok(SHAFIX50, "LIVE-GUARD", "FIXED", "STOCK-READY.md:40 GUIDE43 L40 verbatim live",
            "STOCK-READY.md:40 GUIDE42 L40 verbatim live", "RESULT PASS"),
        "SHAFIX50 landed + LIVE-GUARD FIXED GUIDE43-L40 disposition tokens live")
    req(tok(HS30, "GUIDE43 L40 verbatim live", "GUIDE43/STOCK-READY", "SUPPLY-SOURCE-FOUND"),
        "test-hangsynth30.py GUIDE43 L40 live-guard pin live (SHAFIX50)")
    req(tok(PITGATE2, "size=389", "BOOT-SIZE-NOT-FOUND", PITPARSE_SHA,
            "measured-dump-governs", "Flash STOP unchanged", "67108864", "APPLICABLE-4096"),
        "PITGATE2 landed + junk389/parser/gate tokens live")
    try:
        if DUMP.is_file():
            data = DUMP.read_text(errors="replace")
            req(DUMP.stat().st_size == 389 and data.count("Entry #") == 0,
                f"live dump size=389 + 0 Entry # junk got size={DUMP.stat().st_size}")
        else:
            req(False, "live dump tmp/phase-flash-pit.txt present")
    except OSError as e:
        req(False, f"live dump stat ({e})")
    try:
        sha = hashlib.sha256(PITPARSE.read_bytes()).hexdigest()
        req(sha == PITPARSE_SHA, f"pit-parse.py sha256 live MATCH PITGATE2 got {sha[:8]}")
    except OSError as e:
        req(False, f"pit-parse.py read ({e})")
    req(tok(V32, "READINESS-CHAIN: PASS-L5", "67108864", "LIVE-RESIDUALS-V32: 4"),
        "HANGSYNTH32 base present + PASS-L5 tokens live")
    try:
        dl = Path.home() / "Downloads"
        names = os.listdir(dl) if dl.is_dir() else []
        dxb1 = [n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))]
        req(len(dxb1) == 0, f"live Downloads CP/CSC DXB1 count 0 got {len(dxb1)}")
    except OSError as e:
        req(False, f"live Downloads listdir ({e})")
    print(f"snapshot-only: SHAFIX50 lexists={os.path.lexists(SHAFIX50)} tmp-shafix50 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-shafix50')} "
          f"PITGATE2 lexists={os.path.lexists(PITGATE2)} tmp-pitgate2 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-pitgate2')} "
          f"RELEASE29 lexists={os.path.lexists(RELEASE29)} tmp-release29 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-release29')} "
          f"test-release29 lexists={os.path.lexists(ROOT / 'scripts' / 'test-release29.py')} "
          f"WEBSTOCK2 lexists={os.path.lexists(ROOT / 'WEBSTOCK2-AUDIT.md')} GUIDE43 lexists={os.path.lexists(ROOT / 'GUIDE43-AUDIT.md')}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH33-AUDIT.md"
        seeded = text.replace("PASS-L5", "PASS-L9")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped token PASS-L5 -> PASS-L9 in {seed} (flipped={flipped})")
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
