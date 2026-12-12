#!/usr/bin/env python3
"""test-hangsynth38.py — stdlib harness for acpi/HANGSYNTH38-AUDIT.md.

Asserts: delta-row count vs token (3) + D38 numbering, old/new verdict
pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D38-01 BISECT3 SPEC-CURRENT 0 stale, D38-02 SHAFIX52 bisectproto
LIVE-GUARD FIXED 53/0, D38-03 SHAFIX53 status41 ALREADY-RESOLVED
NO EDIT rc0; flash STOP unchanged every row, TEST-GUIDE context carried),
tokens (PASS-L5, READINESS-CHAIN: PASS-L5, AP-PRESENT: YES,
AP-PRESENT-form token as quoted from GUIDE45 `stock AP present (`AP-PRESENT: YES`)`, meta AP
name, 5853721210, 67108864, FD12 sha+desc89; L5 PASS only with landed
FD12BUILD sha+desc — img-alone never suffices), TRIAGE2
fixed3/obsolete4 restated (obsolete exact4 unchanged), DEVICE-GATE
quotes + thresholds + BOOT 67108864 size-GO all / flash STOP pending
device dump+photo, residual confirm/no-reorder vs v37, tree 14
verbatim vs HANGSYNTH37 §5, §6 tokens, reclaim HOLD token.
Live: BISECT-PROTOCOL post-GUID45 form (543 lines, AP-present form,
stale absent, gate line), TEST-GUIDE non-meta carried, GUIDE45 +
DEVSESS3 landed tokens, BISECT3 + SHAFIX52/53 landed tokens,
PHONE-READY post-fold, FD12BUILD tokens,
RELEASE33 landed tokens (carried §0), PIT dump stat
389/0 Entry # + pit-parse.py sha256, Downloads CP/CSC DXB1 count 0.
--seed flips PASS-L5 -> PASS-L9 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth38.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH38-AUDIT.md"
V37 = ROOT / "acpi" / "HANGSYNTH37-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth38"
BISECT = ROOT / "BISECT-PROTOCOL.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
PHONE = ROOT / "PHONE-READY.md"
GUIDE45 = ROOT / "GUIDE45-AUDIT.md"
DEVSESS3 = ROOT / "DEVSESS3-AUDIT.md"
RELEASE32 = ROOT / "RELEASE32-AUDIT.md"
STATUS41 = ROOT / "STATUS41-AUDIT.md"
BISECT3 = ROOT / "BISECT3-AUDIT.md"
SHAFIX52 = ROOT / "SHAFIX52-AUDIT.md"
SHAFIX53 = ROOT / "SHAFIX53-AUDIT.md"
RELEASE33 = ROOT / "RELEASE33-AUDIT.md"
BISECTPROTO = ROOT / "scripts" / "test-bisectproto.py"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"
PITPARSE = ROOT / "scripts" / "pit-parse.py"
DUMP = ROOT / "tmp" / "phase-flash-pit.txt"

EXPECTED = [
    ("D38-01", "BISECT context stale CLOSED by GUIDE45 D37-01 with no BISECT revalidation verdict since DEVSESS3 quote", "BISECT3-SPEC-CURRENT-0-STALE-543L-FLASH-STOP-UNCHANGED"),
    ("D38-02", "test-bisectproto rc1 post GUIDE45 exactly 2 stale AP asserts (GUIDE45 D37-01, harness not edited then)", "SHAFIX52-BISECTPROTO-LIVE-GUARD-FIXED-53/0-FLASH-STOP-UNCHANGED"),
    ("D38-03", "HEALTH60 test-status41 rc1 FAIL missing audit token 7091c6ea at its turn (transient in-flight STATUS41 race)", "SHAFIX53-STATUS41-ALREADY-RESOLVED-NO-EDIT-RC0-FLASH-STOP-UNCHANGED"),
]
HEAD3E = "3e1bd6fa3311565dfdea996cb86f5771c17e11ce"
BISECT_DOC_SHA = "6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585"
BISECTPROTO_SHA = "3525dc0cfea0046ebd2af01fce6f9e60383819f113979c45077a5cce6a3a0a7b"
STATUS41_SHA = "0387611a76d8da23ef4e9644b26e9ad5bc86256c2b1c31c906aa2379af6e0106"
TOK7091 = "7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23"
HEAD36 = "d588535fab70649c2aecb8de506a7b6cf8a80d44"
THRESHOLDS = ["1488896", "1517568", "1533952", "1542144", "1564672"]
FIXED3 = ["scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py"]
OBSOLETE4 = ["scripts/test-guide35.py", "scripts/test-outcome4.py",
             "scripts/test-specx2.py", "scripts/test-guide33.py"]
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PITPARSE_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_FORM = "stock AP present (`AP-PRESENT: YES`)"
GATE_LINE = "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "PASS-L5", "67108864", "snapshot-or-absent",
    "boot-cause NONE", "device effect: none", "harness effect:", "device-gate effect:",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 3",
    "GUIDE45-AUDIT.md", "GUIDE45-BISECT-AP-PRESENT-FIXED-INPLACE-543L-FLASH-STOP-UNCHANGED",
    "BISECT3-AUDIT.md", "BISECT3-SPEC-CURRENT-0-STALE-543L-FLASH-STOP-UNCHANGED",
    "SPEC-CURRENT", "0 stale tokens", HEAD3E, "Execution stays STOP", "spec-current ≠ flash GO",
    "SHAFIX52-AUDIT.md", "SHAFIX52-BISECTPROTO-LIVE-GUARD-FIXED-53/0-FLASH-STOP-UNCHANGED",
    "LIVE-GUARD → FIXED", "RESULT passes=53 fails=0", "RESULT passes=50 fails=2",
    "stock AP present warning (GUIDE45)", "stock AP filename (GUIDE45 meta)",
    "SHAFIX53-AUDIT.md", "SHAFIX53-STATUS41-ALREADY-RESOLVED-NO-EDIT-RC0-FLASH-STOP-UNCHANGED",
    "ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH60 turn) → NO EDIT", TOK7091,
    "TRANSIENT-RACE", STATUS41_SHA, BISECTPROTO_SHA, BISECT_DOC_SHA, "AP-PRESENT: YES",
    "GUIDE45-BISECT-AP-PRESENT-FIXED", "543 lines", "6 lines changed",
    "No gate loosening", "DEVSESS3-AUDIT.md:91", "present locally yet",
    "BISECT context stale CLOSED", "TEST-GUIDE context carried",
    AP_FORM, AP_META, "5853721210", "present locally now (5853721210 B)",
    "stock AP is absent", "Until it arrives", "non-meta AP name",
    "543 lines kept", GATE_LINE,
    "test-bisectproto.py", "FAIL doc token: stock AP filename",
    "FAIL doc token: stock AP absent warning",
    "flash STOP unchanged", "size=389", "389 B junk", "BOOT-SIZE-NOT-FOUND",
    "no `parsed_int`", PITPARSE_SHA, "APPLICABLE-4096", "PIT-BOOT-OVERSIZE",
    "PASS: 0 BLOCKED: 7", "CHANGED: 0", "BLOCKER-REFINED: 0",
    "READINESS-CHAIN: PRESENT-L1-L5", "STATUS41-AUDIT.md",
    "CHANGED: 2", HEAD36,
    "SPEC-CURRENT", "RUNBOOK-CURRENT", "STALE list: empty",
    "SUPPLY-SOURCE-FOUND", CP_TOK, "slot readiness 2/4", "CP-PRESENT: NO",
    "STOP-until-CP/CSC-supplied", "Odin on Windows only", "#502", "NO-EVIDENCE",
    "BOOT `67108864` size-GO all", "flash STOP pending", "device print-pit+photo",
    "BOOT_bytes = parsed_int × F", "BOOT_bytes=67108864", "16384×4096",
    "8388608", FD12_FD_SHA, "descriptor count 89", "img-alone ≠ PASS",
    "PRESENT-UNVERIFIED", "FD12BUILD-AUDIT.md",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS", "L5 FD12 PASS",
    "335784", "56034", "6664",
    "no PIT dump on host", "no device photo evidence", "MemoryBaseAddress=",
    "fit UNKNOWN", "+30720", "protocol order, not pure size order",
    "OBSOLETE-BY-DESIGN", "FAIL-by-design",
    "scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py",
    "scripts/test-guide35.py", "scripts/test-outcome4.py",
    "scripts/test-specx2.py", "scripts/test-guide33.py",
    "LIVE-RESIDUALS-V38: 4", "CONFIRMED same as v37",
    "RELEASE33-AUDIT.md", "BLOCKER-REFINED: 1", "CHAIN-STATE-CHANGED: 0",
    "Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
    "Joint memmap interaction outside modelled margins",
    "DISK-RECLAIM-TOKEN", "HOLD-now reclaimable 0 B", "1366644356",
    "Download mode", "print-pit", "pit-parse", "PHOTO-INTAKE", BISECT_SHA,
    "heimdall detect", "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "BOOT upload successful", "no reboot command", "adb absent expected",
    "STALE: 0", "F = 4096", "user download same-package needed",
    "DL_CP_CSC_DXB1_COUNT=0", "50958440", "measured-dump-governs",
    "Measured dump governs", "flash STOP unchanged if junk dump",
    "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
    "web PIT is not a device dump", "thresholds all size-GO",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "BOOT_bytes = parsed_int × F", "PIT-BOOT-OVERSIZE",
               "fit UNKNOWN", "8388608", "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
               "web PIT is not a device dump", "BOOT `67108864` size-GO all",
               "flash STOP pending", "device dump+photo", "device print-pit+photo",
               "no PIT dump on host", "no device photo evidence", "MemoryBaseAddress=",
               "Measured dump governs", "measured-dump-governs", "size=389", "389 B junk",
               "parsed_int", PITPARSE_SHA, "flash STOP unchanged if junk dump",
               "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
               "GUIDE45", AP_FORM, AP_META, "5853721210", "543 lines kept",
               "No gate loosening", "TEST-GUIDE", "context carried",
               "DEVSESS3", "SPEC-CURRENT", "PHONEREADY3", "RUNBOOK-CURRENT",
               "RELEASE32", "BLOCKER-REFINED: 0", "STATUS41", "CHANGED: 2",
               "BISECT3", "SPEC-CURRENT", "0 stale tokens", "spec-current ≠ flash GO",
               "SHAFIX52", "LIVE-GUARD → FIXED", "passes=53",
               "SHAFIX53", "ALREADY-RESOLVED", "TRANSIENT-RACE", TOK7091, STATUS41_SHA,
               "RELEASE33", "BLOCKER-REFINED: 1", "PRESENT-L1-L5", "CHAIN-STATE-CHANGED: 0",
               "STOP-until-CP/CSC-supplied", "Odin on Windows only", "#502",
               "NO-EVIDENCE", "CP-PRESENT: NO", "slot readiness 2/4"]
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
        if re.match(r"\| D38-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 3 and all("boot-cause none" in d.lower() for d in dlines),
        f"{label}: boot-cause NONE on every D38 row ({len(dlines)} rows)")
    req(len(dlines) == 3 and all("device effect: none" in d for d in dlines),
        f"{label}: device effect none on D38 rows")
    req(len(dlines) == 3 and all("harness effect:" in d for d in dlines),
        f"{label}: harness effect stated on D38 rows")
    req(len(dlines) == 3 and all("device-gate effect:" in d for d in dlines),
        f"{label}: device-gate effect stated on D38 rows")
    row = dlines[0] if dlines else ""
    req("BISECT3-AUDIT.md" in row and "SPEC-CURRENT" in row and "0 stale tokens" in row
        and HEAD3E in row and "Execution stays STOP" in row and "spec-current ≠ flash GO" in row
        and "STILL LIVE" in row and "present locally yet" in row and "RESOLVED" in row
        and AP_FORM in row and "AP-PRESENT: YES" in row and AP_META in row and "5853721210" in row
        and BISECT_DOC_SHA in row and GATE_LINE in row and "543" in row
        and "TEST-GUIDE" in row and "context carried" in row
        and "test-bisectproto.py" in row and "passes=53" in row
        and "flash STOP unchanged" in row and "size=389" in row
        and "BOOT-SIZE-NOT-FOUND" in row and PITPARSE_SHA in row
        and "67108864" in row,
        f"{label}: D38-01 BISECT3 SPEC-CURRENT token")
    row2 = dlines[1] if len(dlines) > 1 else ""
    req("SHAFIX52-AUDIT.md" in row2 and "LIVE-GUARD" in row2 and "FIXED" in row2
        and "FAIL doc token: stock AP filename" in row2
        and "FAIL doc token: stock AP absent warning" in row2
        and "RESULT passes=50 fails=2" in row2 and "RESULT passes=53 fails=0" in row2
        and "stock AP present warning (GUIDE45)" in row2 and AP_FORM in row2
        and "present locally now (5853721210 B)" in row2 and BISECTPROTO_SHA in row2
        and "flash STOP unchanged" in row2 and "boot-cause NONE" in row2,
        f"{label}: D38-02 SHAFIX52 bisectproto FIXED token")
    row3 = dlines[2] if len(dlines) > 2 else ""
    req("SHAFIX53-AUDIT.md" in row3 and "ALREADY-RESOLVED" in row3 and "NO EDIT" in row3
        and "TRANSIENT-RACE" in row3 and TOK7091 in row3 and STATUS41_SHA in row3
        and "FAIL missing audit token" in row3 and "RESULT PASS" in row3
        and "test-status41.py" in row3 and "flash STOP unchanged" in row3
        and "boot-cause NONE" in row3,
        f"{label}: D38-03 SHAFIX53 status41 NO-EDIT token")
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
    req(("unchanged by BISECT3" in text or "Unchanged" in text) and "exact 4" in text,
        f"{label}: D38 adds/removes no obsolete (obsolete set unchanged exact4)")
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
    req("CONFIRMED same as v37" in text, f"{label}: residuals confirm/no-reorder vs v37 token")
    req("LIVE-RESIDUALS-V38: 4" in text, f"{label}: LIVE-RESIDUALS-V38: 4 token")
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
        v36dt = [l for l in V37.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        same = dt == v36dt
        req(same, f"{label}: DT lines verbatim vs HANGSYNTH37 ({len(dt)}=={len(v36dt)})")
        if not same:
            for a, b in zip(dt, v36dt):
                if a != b:
                    print(f"  DT diff got: {a}\n  DT diff exp: {b}"); break
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH37 read ({e})")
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
                "RUNBOOK-STALE", "PHONEREADY2-AUDIT.md", "rows 1-8, 11 CURRENT",
                "runbook-currency words only", "flash STOP unchanged",
                CP_TOK, "user download same-package needed", "unchanged in substance",
                "GUIDE44-AUDIT.md", "PHONE-READY.md:48-52", "52 lines kept",
                "AP-PRESENT: YES", "SHAFIX51-AUDIT.md", "LIVE-GUARD", "FIXED",
                "passes=100", "test-phoneready2.py",
                "DEVSESS3-AUDIT.md", HEAD36, "0 stale", "present locally yet",
                "successor doc lane owns", "PHONEREADY3-AUDIT.md", "RUNBOOK-CURRENT",
                "STALE list empty", ":1-47",
                "GUIDE45-AUDIT.md", AP_FORM, AP_META, "5853721210",
                "TEST-GUIDE context carried", "543 lines kept",
                "BISECT3-AUDIT.md", "SPEC-CURRENT", "0 stale", "spec-current ≠ flash GO",
                "SHAFIX52-AUDIT.md", "passes=53", "test-bisectproto.py",
                "SHAFIX53-AUDIT.md", "ALREADY-RESOLVED", "NO EDIT", "test-status41.py"]:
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
        b = BISECT.read_text(errors="replace")
        bl = b.splitlines()
        req(len(bl) == 543 and b.count(AP_FORM) == 1 and b.count(AP_META) == 1
            and b.count("locally now (5853721210 B)") == 1
            and b.count("stock AP is absent") == 0 and b.count("present locally yet") == 0
            and b.count("Until it arrives") == 0 and b.count(AP_NONMETA) == 0
            and GATE_LINE in b
            and len(bl) >= 62 and bl[61].startswith("- **BOOT overwrite risk — stock AP present"),
            "BISECT-PROTOCOL post-GUID45 live (543 lines, AP-PRESENT form, stale 0, gate present)")
    except OSError as e:
        req(False, f"BISECT read ({e})")
    try:
        tg = TESTGUIDE.read_text(errors="replace")
        req(tg.count(AP_NONMETA) == 1 and tg.count("_meta_OS13") == 0,
            "TEST-GUIDE non-meta AP context carried live (not GUIDE45 scope)")
    except OSError as e:
        req(False, f"TEST-GUIDE read ({e})")
    req(tok(GUIDE45, "Stale proven: BISECT Safety AP-absent wording", AP_FORM,
            "543 lines kept", "No gate loosening", "6 insertions / 6 deletions",
            AP_META, "5853721210", "present locally yet", "test-bisectproto.py"),
        "GUIDE45 landed + BISECT AP-present fix tokens live")
    req(tok(DEVSESS3, "SPEC-CURRENT", "0 stale", HEAD36,
            "present locally yet", "successor doc lane owns"),
        "DEVSESS3 landed + SPEC-CURRENT context-flag tokens live (carried)")
    req(tok(RELEASE32, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7",
            "BLOCKER-REFINED: 0", "READINESS-CHAIN: PRESENT-L1-L5",
            "67108864", "BOOT-SIZE-NOT-FOUND"),
        "RELEASE32 landed + gate tokens live (carried §0)")
    req(tok(STATUS41, "CLAIMS: 13", "CHANGED: 2", "UNCHANGED: 11",
            "READINESS-CHAIN: PASS-L5", "PASS: 0 BLOCKED: 7"),
        "STATUS41 landed + claim/chain tokens live (carried §0)")
    req(tok(BISECT3, "SPEC-CURRENT", "0 stale tokens", HEAD3E, "AP-PRESENT: YES",
            "543 lines", GATE_LINE, "RESULT passes=53 fails=0", "BOOT-SIZE-NOT-FOUND"),
        "BISECT3 landed + SPEC-CURRENT tokens live")
    req(tok(SHAFIX52, "LIVE-GUARD", "FIXED", "RESULT passes=53 fails=0",
            "FAIL doc token: stock AP filename", "FAIL doc token: stock AP absent warning",
            "stock AP present warning (GUIDE45)"),
        "SHAFIX52 landed + bisectproto FIXED tokens live")
    req(tok(SHAFIX53, "ALREADY-RESOLVED", "TRANSIENT-RACE", "NO EDIT", "RESULT PASS",
            TOK7091, STATUS41_SHA),
        "SHAFIX53 landed + status41 NO-EDIT tokens live")
    req(tok(RELEASE33, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7",
            "BLOCKER-REFINED: 1", "READINESS-CHAIN: PRESENT-L1-L5",
            "CHAIN-STATE-CHANGED: 0"),
        "RELEASE33 landed + gate tokens live (carried §0)")
    try:
        sha2 = hashlib.sha256(BISECTPROTO.read_bytes()).hexdigest()
        req(sha2 == BISECTPROTO_SHA, f"test-bisectproto.py sha256 live MATCH SHAFIX52 got {sha2[:8]}")
    except OSError as e:
        req(False, f"test-bisectproto.py read ({e})")
    try:
        sha3 = hashlib.sha256((ROOT / "scripts" / "test-status41.py").read_bytes()).hexdigest()
        req(sha3 == STATUS41_SHA, f"test-status41.py sha256 live MATCH SHAFIX53 untouched got {sha3[:8]}")
    except OSError as e:
        req(False, f"test-status41.py read ({e})")
    req(tok(FD12BUILD, FD12_FD_SHA, "89"), "FD12BUILD landed + FD sha/desc89 tokens live")
    try:
        ptxt = PHONE.read_text(errors="replace")
        psha = hashlib.sha256(PHONE.read_bytes()).hexdigest()
        req(len(ptxt.splitlines()) == 52 and psha == PHONE_SHA
            and "SUPPLY-SOURCE-FOUND" in ptxt and "AP-PRESENT: YES" in ptxt
            and "It is not present locally yet" not in ptxt
            and ptxt.count("67108864") == 0,
            "PHONE-READY post-GUID44 live (52 lines, sha, SUPPLY present, stale absent)")
    except OSError as e:
        req(False, f"PHONE-READY read ({e})")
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
    req(tok(V37, "READINESS-CHAIN: PASS-L5", "67108864", "LIVE-RESIDUALS-V37: 4"),
        "HANGSYNTH37 base present + PASS-L5 tokens live")
    try:
        dl = Path.home() / "Downloads"
        names = os.listdir(dl) if dl.is_dir() else []
        dxb1 = [n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))]
        req(len(dxb1) == 0, f"live Downloads CP/CSC DXB1 count 0 got {len(dxb1)}")
    except OSError as e:
        req(False, f"live Downloads listdir ({e})")
    print(f"snapshot-only: BISECT3 lexists={os.path.lexists(BISECT3)} tmp-bisect3 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-bisect3')} "
          f"SHAFIX52 lexists={os.path.lexists(SHAFIX52)} tmp-shafix52 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-shafix52')} "
          f"SHAFIX53 lexists={os.path.lexists(SHAFIX53)} tmp-shafix53 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-shafix53')} "
          f"RELEASE33 lexists={os.path.lexists(RELEASE33)} tmp-release33 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-release33')} "
          f"BISECT size={BISECT.stat().st_size if BISECT.is_file() else '-'}B (snapshot-or-absent print only)")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH38-AUDIT.md"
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
    main_exit = main()
    sys.exit(main_exit)
