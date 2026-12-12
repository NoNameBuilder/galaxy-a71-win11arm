#!/usr/bin/env python3
"""test-hangsynth36.py — stdlib harness for acpi/HANGSYNTH36-AUDIT.md.

Asserts: delta-row count vs token (2) + D36 numbering, old/new verdict
pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D36-01 DEVSESS3 SPEC-CURRENT at HEAD d588535 flash STOP unchanged,
stale context quoted; D36-02 PHONEREADY3 RUNBOOK-CURRENT flash STOP
unchanged), tokens
(PASS-L5, READINESS-CHAIN: PASS-L5, SUPPLY-SOURCE-FOUND, 67108864,
FD12 sha+desc89; L5 PASS only with landed FD12BUILD sha+desc —
img-alone never suffices), TRIAGE2 fixed3/obsolete4 restated
(obsolete exact4 unchanged), DEVICE-GATE quotes + thresholds +
BOOT 67108864 size-GO all / flash STOP pending device dump+photo,
residual confirm/no-reorder vs v35, tree 14 verbatim vs
HANGSYNTH35 §5, §6 tokens, reclaim HOLD token.
Live: TEST-GUIDE :527-530 exact (working file only, no git),
GUIDE43/STOCK-READY L40 core + 42 lines, FD12BUILD tokens,
SHAFIX50 + test-hangsynth30.py GUIDE43-L40 tokens (carried),
PITGATE2 tokens + dump stat 389/0 Entry # + pit-parse.py sha256
(carried), PHONEREADY2 landed tokens (carried), GUIDE44 landed +
PHONE-READY post-fold (52 lines, sha, SUPPLY present, stale absent),
DEVSESS3 landed (SPEC-CURRENT HEAD d588535), PHONEREADY3 landed
(RUNBOOK-CURRENT), SHAFIX51 landed + test-phoneready2.py post-fix sha,
RELEASE31 landed tokens (carried §0), RELEASE30 landed tokens
(carried); Downloads CP/CSC DXB1 count 0 live.
--seed flips PASS-L5 -> PASS-L9 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth36.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH36-AUDIT.md"
V35 = ROOT / "acpi" / "HANGSYNTH35-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth36"
SHAFIX50 = ROOT / "SHAFIX50-AUDIT.md"
SHAFIX51 = ROOT / "SHAFIX51-AUDIT.md"
HS30 = ROOT / "scripts" / "test-hangsynth30.py"
PR2_HARNESS = ROOT / "scripts" / "test-phoneready2.py"
PITGATE2 = ROOT / "PITGATE2-AUDIT.md"
PHONEREADY2 = ROOT / "PHONEREADY2-AUDIT.md"
GUIDE44 = ROOT / "GUIDE44-AUDIT.md"
PHONE = ROOT / "PHONE-READY.md"
RELEASE30 = ROOT / "RELEASE30-AUDIT.md"
RELEASE31 = ROOT / "RELEASE31-AUDIT.md"
DEVSESS3 = ROOT / "DEVSESS3-AUDIT.md"
PHONEREADY3 = ROOT / "PHONEREADY3-AUDIT.md"
PITPARSE = ROOT / "scripts" / "pit-parse.py"
DUMP = ROOT / "tmp" / "phase-flash-pit.txt"
STOCKREADY = ROOT / "STOCK-READY.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D36-01", "DEVSESS1 spec SPEC-CURRENT at DEVSESS2 HEAD b6042383062a6455b8b85cbc05b0f2b918824f1a only (no revalidation at HEAD d588535)", "DEVSESS3-SPEC-CURRENT-HEAD-D588535-FLASH-STOP-UNCHANGED"),
    ("D36-02", "PHONE-READY step 7 RUNBOOK-STALE(list) S1/S2 at PHONEREADY2 freeze, GUIDE44-folded in place (:48-52, 52 lines) but not re-validated RUNBOOK-CURRENT", "PHONEREADY3-RUNBOOK-CURRENT-52L-FLASH-STOP-UNCHANGED"),
]
HEAD36 = "d588535fab70649c2aecb8de506a7b6cf8a80d44"
PARENT36 = "7c05f151f2e9d278df7400ed230eb3ccae8faa78"
HEAD2 = "b6042383062a6455b8b85cbc05b0f2b918824f1a"
THRESHOLDS = ["1488896", "1517568", "1533952", "1542144", "1564672"]
FIXED3 = ["scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py"]
OBSOLETE4 = ["scripts/test-guide35.py", "scripts/test-outcome4.py",
             "scripts/test-specx2.py", "scripts/test-guide33.py"]
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PITPARSE_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
PR2_SHA = "7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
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
    "GUIDE44-AUDIT.md", "GUIDE44-PHONE-S1S2-FIXED-INPLACE-52L-FLASH-STOP-UNCHANGED",
    "DEVSESS3-AUDIT.md", "DEVSESS3-SPEC-CURRENT-HEAD-D588535-FLASH-STOP-UNCHANGED",
    "0 stale DEVSESS1 core tokens", HEAD36, PARENT36, HEAD2,
    "spec-currency words only", "PHONE-READY.md` only", ":1-47` byte-unchanged",
    "present locally yet", "BISECT-PROTOCOL.md:68-69", "context stale",
    "successor doc lane owns the BISECT Safety fold", "does not flip `SPEC-CURRENT`",
    "adb absent expected", "F = 4096", "mtime_ns=1797012606081462440",
    "PHONEREADY3-AUDIT.md", "PHONEREADY3-RUNBOOK-CURRENT-52L-FLASH-STOP-UNCHANGED",
    "RUNBOOK-CURRENT — no STALE token found", "STALE list: empty",
    "runbook-currency words only", "RELEASE31-AUDIT.md", "BLOCKER-REFINED: 1",
    "G5-only", "counted once at G5", "HANGSYNTH35-AUDIT.md",
    "PHONE-READY.md:48-52", "S1+S2 folded in place", "52 lines kept",
    "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)",
    CP_TOK, CSC_TOK, HOME_TOK, AP_META,
    "It is present locally now (5853721210 B)", "It is not present locally yet",
    "_meta_OS13", "AP-PRESENT: YES", "5853721210", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO",
    "lines <=52 (got 52)", PHONE_SHA, "No gate loosening", "runbook-currency words only",
    "rows 1-8, 11 CURRENT", "blue SM-A715F Download Mode",
    "BOOT raw_token=", "parsed_int", "BOOT-SIZE-NOT-FOUND", "exit 2",
    "Gate: img size must be ≤ BOOT size else STOP — do not flash.",
    "flash STOP unchanged", "SUPPLY-SOURCE-FOUND",
    "slot readiness 2/4", "CP-PRESENT: NO", "SLOT-ORDER-PROVEN",
    "No temporal slot order asserted.", "STOP-until-CP/CSC-supplied", "STOP until supplied",
    "STOCK-READY.md:40 GUIDE43 L40 verbatim live", "GUIDE43 L40 verbatim live",
    "PITGATE2-AUDIT.md", "size=389", "389 B junk",
    "BOOT_bytes = parsed_int × F", PITPARSE_SHA,
    "APPLICABLE-4096", "PIT-BOOT-OVERSIZE", "measured-dump-governs",
    "Measured dump governs", "flash STOP unchanged if junk dump",
    "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
    "SHAFIX51-AUDIT.md", "SHAFIX51-LIVE-GUARD-FIXED-PHONEREADY2-100PASS",
    "LIVE-GUARD → FIXED", "OBSOLETE-BY-DESIGN considered, rejected",
    "passes=85 fails=4", "passes=100 fails=0", "OVERALL PASS", PR2_SHA,
    "count >=1 (GUIDE44 present)", "AP_NONMETA not in phone", "AP_META",
    "scripts/test-phoneready2.py", "232 → 244 lines",
    "RELEASE30-AUDIT.md", "PASS: 0 BLOCKED: 7", "CHANGED: 0", "BLOCKER-REFINED: 0",
    "READINESS-CHAIN: PRESENT-L1-L5", "CHAIN-STATE-CHANGED: 0", "UNCHANGED: 7",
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
    "LIVE-RESIDUALS-V36: 4", "CONFIRMED same as v35",
    "Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
    "Joint memmap interaction outside modelled margins",
    "DISK-RECLAIM-TOKEN", "HOLD-now reclaimable 0 B", "1366644356",
    "2026-12-12T20:26:37", "DF_FREE_NOW 8911900672", "+1469980672",
    "Download mode", "print-pit", "pit-parse", "PHOTO-INTAKE", BISECT_SHA,
    "heimdall detect", "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "BOOT upload successful", "no reboot command", "adb absent expected",
    "SPEC-CURRENT", "STALE: 0", "F = 4096",
    "user download same-package needed", "Samfrew fetched", "Samfw corroborates",
    "DL_CP_CSC_DXB1_COUNT=0", "50958440",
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
               "GUIDE44", "PHONE-READY.md:48-52", "SUPPLY-SOURCE-FOUND",
               "AP-PRESENT: YES", "flash STOP unchanged",
               "SHAFIX51", "test-phoneready2.py", "passes=100",
               "DEVSESS3", "SPEC-CURRENT", HEAD36[:8], "0 stale",
               "present locally yet", "successor doc lane owns",
               "PHONEREADY3", "RUNBOOK-CURRENT", "STALE list: empty",
               "RELEASE31", "BLOCKER-REFINED: 1", "CHANGED: 0",
               "RELEASE30",
               "STOP-until-CP/CSC-supplied", "Odin on Windows only", "#502",
               "NO-EVIDENCE", "Windows-boot DEVICE-GATE", "flash STOP",
               "CP-PRESENT: NO", "slot readiness 2/4"]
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
        if re.match(r"\| D36-\d+ \|", line):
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
        f"{label}: boot-cause NONE on every D36 row ({len(dlines)} rows)")
    req(len(dlines) == 2 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D35 row")
    req(len(dlines) == 2 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D35 row")
    req(len(dlines) == 2 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D35 row")
    req(len(dlines) == 2 and "DEVSESS3-AUDIT.md" in dlines[0]
        and "SPEC-CURRENT: 0 stale DEVSESS1 core tokens" in dlines[0]
        and HEAD36 in dlines[0] and PARENT36 in dlines[0] and HEAD2 in dlines[0]
        and "PHONE-READY.md` only" in dlines[0] and ":1-47` byte-unchanged" in dlines[0]
        and "spec-currency words only" in dlines[0]
        and "It is not present locally yet" in dlines[0]
        and "present locally yet**" in dlines[0] and "BISECT-PROTOCOL.md:68-69" in dlines[0]
        and "context stale" in dlines[0] and "successor doc lane owns" in dlines[0]
        and "does not flip `SPEC-CURRENT`" in dlines[0]
        and "adb absent expected" in dlines[0] and "F = 4096" in dlines[0]
        and "67108864" in dlines[0] and "1517568" in dlines[0]
        and "size=389" in dlines[0] and "BOOT-SIZE-NOT-FOUND" in dlines[0]
        and "mtime_ns=1797012606081462440" in dlines[0]
        and PITPARSE_SHA in dlines[0] and "flash STOP unchanged" in dlines[0],
        f"{label}: D36-01 DEVSESS3 SPEC-CURRENT stale-quoted token")
    req(len(dlines) == 2 and "PHONEREADY3-AUDIT.md" in dlines[1]
        and "RUNBOOK-CURRENT — no STALE token found" in dlines[1]
        and "STALE list: empty" in dlines[1]
        and PARENT36 in dlines[1] and PHONE_SHA in dlines[1]
        and "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)" in dlines[1]
        and CP_TOK in dlines[1] and CSC_TOK in dlines[1] and HOME_TOK in dlines[1]
        and "It is present locally now (5853721210 B)" in dlines[1]
        and "It is not present locally yet" in dlines[1] and "_meta_OS13" in dlines[1]
        and "AP-PRESENT: YES" in dlines[1] and "5853721210" in dlines[1]
        and "CP-PRESENT: NO" in dlines[1] and "slot readiness 2/4" in dlines[1]
        and "runbook-currency words only" in dlines[1]
        and "lines <=52 (got 52)" in dlines[1]
        and "size=389" in dlines[1] and "BOOT-SIZE-NOT-FOUND" in dlines[1]
        and "67108864" in dlines[1] and PITPARSE_SHA in dlines[1]
        and "flash STOP unchanged" in dlines[1]
        and "Gate: img size must be ≤ BOOT size else STOP" in dlines[1],
        f"{label}: D36-02 PHONEREADY3 RUNBOOK-CURRENT token")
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
    req("no DEVSESS3 file" in text and "unchanged by DEVSESS3 /" in text,
        f"{label}: D36 rows add/remove no obsolete (obsolete set unchanged exact4)")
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
    req("CONFIRMED same as v35" in text, f"{label}: residuals confirm/no-reorder vs v35 token")
    req("LIVE-RESIDUALS-V36: 4" in text, f"{label}: LIVE-RESIDUALS-V36: 4 token")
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
        v34dt = [l for l in V35.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        same = dt == v34dt
        req(same, f"{label}: DT lines verbatim vs HANGSYNTH35 ({len(dt)}=={len(v34dt)})")
        if not same:
            for a, b in zip(dt, v34dt):
                if a != b:
                    print(f"  DT diff got: {a}\n  DT diff exp: {b}"); break
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH35 read ({e})")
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
                "STALE list empty", ":1-47"]:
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
        "SHAFIX50 landed + LIVE-GUARD FIXED GUIDE43-L40 disposition tokens live (carried)")
    req(tok(HS30, "GUIDE43 L40 verbatim live", "GUIDE43/STOCK-READY", "SUPPLY-SOURCE-FOUND"),
        "test-hangsynth30.py GUIDE43 L40 live-guard pin live (carried)")
    req(tok(PITGATE2, "size=389", "BOOT-SIZE-NOT-FOUND", PITPARSE_SHA,
            "measured-dump-governs", "Flash STOP unchanged", "67108864", "APPLICABLE-4096"),
        "PITGATE2 landed + junk389/parser/gate tokens live (carried)")
    req(tok(PHONEREADY2, "RUNBOOK-STALE", "67108864", "BOOT-SIZE-NOT-FOUND",
            "lines <=52 (got 52)", "SUPPLY-SOURCE-FOUND",
            CP_TOK, "It is not present locally yet", "_meta_OS13", "AP-PRESENT: YES",
            "5853721210", "slot readiness 2/4", "CP-PRESENT: NO"),
        "PHONEREADY2 landed + RUNBOOK-STALE S1/S2 tokens live (carried)")
    req(tok(GUIDE44, "S1+S2 folded in place", ":48-52", "SUPPLY-SOURCE-FOUND", CP_TOK,
            CSC_TOK, HOME_TOK, "AP-PRESENT: YES", AP_META, "5853721210",
            "lines <=52 (got 52)", PHONE_SHA,
            "Post fails are exactly its stale live asserts"),
        "GUIDE44 landed + S1/S2 in-place fold tokens live")
    try:
        ptxt = PHONE.read_text(errors="replace")
        psha = hashlib.sha256(PHONE.read_bytes()).hexdigest()
        req(len(ptxt.splitlines()) == 52 and psha == PHONE_SHA
            and "SUPPLY-SOURCE-FOUND" in ptxt and CP_TOK in ptxt
            and "AP-PRESENT: YES" in ptxt and AP_META in ptxt
            and "It is present locally now (5853721210 B)" in ptxt
            and "It is not present locally yet" not in ptxt
            and AP_NONMETA not in ptxt
            and "CP-PRESENT: NO" in ptxt and "slot readiness 2/4" in ptxt
            and ptxt.count("67108864") == 0,
            "PHONE-READY post-GUID44 live (52 lines, sha, SUPPLY present, stale absent)")
    except OSError as e:
        req(False, f"PHONE-READY read ({e})")
    req(tok(SHAFIX51, "LIVE-GUARD → FIXED", "OBSOLETE-BY-DESIGN considered, rejected",
            "passes=85 fails=4", "passes=100 fails=0", PR2_SHA,
            "count >=1 (GUIDE44 present)"),
        "SHAFIX51 landed + LIVE-GUARD FIXED passes=100 disposition tokens live")
    try:
        pr2sha = hashlib.sha256(PR2_HARNESS.read_bytes()).hexdigest()
        req(pr2sha == PR2_SHA and tok(PR2_HARNESS, "GUIDE44 present", "AP_NONMETA not in phone",
                "SUPPLY-SOURCE-FOUND", "AP-PRESENT: YES"),
            f"test-phoneready2.py post-fix sha + GUIDE44 live-guard tokens live got {pr2sha[:8]}")
    except OSError as e:
        req(False, f"test-phoneready2.py read ({e})")
    req(tok(RELEASE30, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "BLOCKER-REFINED: 0",
            "UNCHANGED: 7", "READINESS-CHAIN: PRESENT-L1-L5"),
        "RELEASE30 landed + gate tokens live (carried §0)")
    req(tok(DEVSESS3, "SPEC-CURRENT", "0 stale", HEAD36, PARENT36, HEAD2,
            "RUNBOOK-CURRENT", "67108864", "BOOT-SIZE-NOT-FOUND",
            "PIT-BOOT-OVERSIZE", "APPLICABLE-4096", PITPARSE_SHA,
            "present locally yet", "successor doc lane owns"),
        "DEVSESS3 landed + SPEC-CURRENT HEAD d588535 stale-quoted tokens live")
    req(tok(PHONEREADY3, "RUNBOOK-CURRENT", "no STALE token found", "STALE list: empty",
            "lines <=52 (got 52)", PHONE_SHA, "SUPPLY-SOURCE-FOUND", CP_TOK,
            "AP-PRESENT: YES", AP_META, "It is not present locally yet",
            "SPEC-CURRENT", "size=389", "BOOT-SIZE-NOT-FOUND"),
        "PHONEREADY3 landed + RUNBOOK-CURRENT tokens live")
    req(tok(RELEASE31, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7",
            "BLOCKER-REFINED: 1", "READINESS-CHAIN: PRESENT-L1-L5", "CHAIN-STATE-CHANGED: 0",
            "67108864", "BOOT-SIZE-NOT-FOUND"),
        "RELEASE31 landed + gate tokens live (carried §0)")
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
    req(tok(V35, "READINESS-CHAIN: PASS-L5", "67108864", "LIVE-RESIDUALS-V35: 4"),
        "HANGSYNTH35 base present + PASS-L5 tokens live")
    try:
        dl = Path.home() / "Downloads"
        names = os.listdir(dl) if dl.is_dir() else []
        dxb1 = [n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))]
        req(len(dxb1) == 0, f"live Downloads CP/CSC DXB1 count 0 got {len(dxb1)}")
    except OSError as e:
        req(False, f"live Downloads listdir ({e})")
    print(f"snapshot-only: GUIDE44 lexists={os.path.lexists(GUIDE44)} tmp-guide44 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-guide44')} "
          f"SHAFIX51 lexists={os.path.lexists(SHAFIX51)} tmp-shafix51 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-shafix51')} "
          f"RELEASE30 lexists={os.path.lexists(RELEASE30)} tmp-release30 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-release30')} "
          f"DEVSESS3 lexists={os.path.lexists(DEVSESS3)} tmp-devsess3 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-devsess3')} "
          f"PHONEREADY3 lexists={os.path.lexists(PHONEREADY3)} tmp-phoneready3 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-phoneready3')} "
          f"RELEASE31 lexists={os.path.lexists(RELEASE31)} tmp-release31 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-release31')} "
          f"PHONE-READY size={PHONE.stat().st_size if PHONE.is_file() else '-'}B (snapshot-or-absent print only)")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH36-AUDIT.md"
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
