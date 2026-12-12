#!/usr/bin/env python3
"""test-hangsynth37.py — stdlib harness for acpi/HANGSYNTH37-AUDIT.md.

Asserts: delta-row count vs token (1) + D37 numbering, old/new verdict
pair, per-row boot-cause NONE + harness/device-gate/device effect
(D37-01 GUIDE45 BISECT AP-present FIXED in place, 543L, flash STOP
unchanged, BISECT context stale CLOSED, TEST-GUIDE context carried),
tokens (PASS-L5, READINESS-CHAIN: PASS-L5, AP-PRESENT-form token as
quoted from GUIDE45 `stock AP present (`AP-PRESENT: YES`)`, meta AP
name, 5853721210, 67108864, FD12 sha+desc89; L5 PASS only with landed
FD12BUILD sha+desc — img-alone never suffices), TRIAGE2
fixed3/obsolete4 restated (obsolete exact4 unchanged), DEVICE-GATE
quotes + thresholds + BOOT 67108864 size-GO all / flash STOP pending
device dump+photo, residual confirm/no-reorder vs v36, tree 14
verbatim vs HANGSYNTH36 §5, §6 tokens, reclaim HOLD token.
Live: BISECT-PROTOCOL post-GUID45 form (543 lines, AP-present form,
stale absent, gate line), TEST-GUIDE non-meta carried, GUIDE45 +
DEVSESS3 landed tokens, PHONE-READY post-fold, FD12BUILD tokens,
RELEASE32/STATUS41 landed tokens (carried §0), PIT dump stat
389/0 Entry # + pit-parse.py sha256, Downloads CP/CSC DXB1 count 0.
--seed flips PASS-L5 -> PASS-L9 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth37.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH37-AUDIT.md"
V36 = ROOT / "acpi" / "HANGSYNTH36-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth37"
BISECT = ROOT / "BISECT-PROTOCOL.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
PHONE = ROOT / "PHONE-READY.md"
GUIDE45 = ROOT / "GUIDE45-AUDIT.md"
DEVSESS3 = ROOT / "DEVSESS3-AUDIT.md"
RELEASE32 = ROOT / "RELEASE32-AUDIT.md"
STATUS41 = ROOT / "STATUS41-AUDIT.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"
PITPARSE = ROOT / "scripts" / "pit-parse.py"
DUMP = ROOT / "tmp" / "phase-flash-pit.txt"

EXPECTED = [
    ("D37-01", "BISECT Safety present-locally-yet context stale STILL LIVE (DEVSESS3 D36-01, successor doc lane owns)", "GUIDE45-BISECT-AP-PRESENT-FIXED-INPLACE-543L-FLASH-STOP-UNCHANGED"),
]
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
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 1",
    "GUIDE45-AUDIT.md", "GUIDE45-BISECT-AP-PRESENT-FIXED-INPLACE-543L-FLASH-STOP-UNCHANGED",
    "Stale proven: BISECT Safety AP-absent wording",
    "Minimal in-place replacement of ONLY that wording (6 lines changed, 543 lines kept, BOOT gate/flash words untouched)",
    "No gate loosening", "DEVSESS3-AUDIT.md:91", "present locally yet",
    "BISECT context stale CLOSED", "TEST-GUIDE non-meta AP context CARRIED",
    AP_FORM, AP_META, "5853721210", "present locally now (5853721210 B)",
    "stock AP is absent", "Until it arrives", AP_NONMETA,
    "6 insertions / 6 deletions", "543 lines kept", GATE_LINE,
    "test-bisectproto.py", "FAIL doc token: stock AP filename",
    "FAIL doc token: stock AP absent warning",
    "flash STOP unchanged", "size=389", "389 B junk", "BOOT-SIZE-NOT-FOUND",
    "no `parsed_int`", PITPARSE_SHA, "APPLICABLE-4096", "PIT-BOOT-OVERSIZE",
    "RELEASE32-AUDIT.md", "PASS: 0 BLOCKED: 7", "CHANGED: 0", "BLOCKER-REFINED: 0",
    "READINESS-CHAIN: PRESENT-L1-L5", "STATUS41-AUDIT.md", "CLAIMS: 13",
    "CHANGED: 2", "UNCHANGED: 11", HEAD36,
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
    "LIVE-RESIDUALS-V37: 4", "CONFIRMED same as v36",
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
        if re.match(r"\| D37-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 1 and "boot-cause none" in dlines[0].lower(),
        f"{label}: boot-cause NONE on every D37 row ({len(dlines)} rows)")
    req(len(dlines) == 1 and "device effect: none" in dlines[0],
        f"{label}: device effect none on D37 row")
    req(len(dlines) == 1 and "harness effect:" in dlines[0],
        f"{label}: harness effect stated on D37 row")
    req(len(dlines) == 1 and "device-gate effect:" in dlines[0],
        f"{label}: device-gate effect stated on D37 row")
    row = dlines[0] if dlines else ""
    req("GUIDE45-AUDIT.md" in row and "Stale proven: BISECT Safety AP-absent wording" in row
        and "Minimal in-place replacement of ONLY that wording" in row
        and "No gate loosening" in row and "DEVSESS3-AUDIT.md:91" in row
        and AP_FORM in row and AP_META in row and "5853721210" in row
        and "present locally now (5853721210 B)" in row
        and "stock AP is absent" in row and "present locally yet" in row
        and "Until it arrives" in row and "6 insertions / 6 deletions" in row
        and "543 lines kept" in row and "BISECT context stale CLOSED" in row
        and "TEST-GUIDE non-meta AP context CARRIED" in row
        and "test-bisectproto.py" in row and "FAIL doc token: stock AP filename" in row
        and "flash STOP unchanged" in row and "size=389" in row
        and "BOOT-SIZE-NOT-FOUND" in row and PITPARSE_SHA in row
        and "67108864" in row,
        f"{label}: D37-01 GUIDE45 AP-present-form token")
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
    req("UNCHANGED by GUIDE45" in text or "unchanged by GUIDE45" in text,
        f"{label}: D37 adds/removes no obsolete (obsolete set unchanged exact4)")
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
    req("CONFIRMED same as v36" in text, f"{label}: residuals confirm/no-reorder vs v36 token")
    req("LIVE-RESIDUALS-V37: 4" in text, f"{label}: LIVE-RESIDUALS-V37: 4 token")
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
        v36dt = [l for l in V36.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        same = dt == v36dt
        req(same, f"{label}: DT lines verbatim vs HANGSYNTH36 ({len(dt)}=={len(v36dt)})")
        if not same:
            for a, b in zip(dt, v36dt):
                if a != b:
                    print(f"  DT diff got: {a}\n  DT diff exp: {b}"); break
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH36 read ({e})")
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
                "TEST-GUIDE context carried", "543 lines kept"]:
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
    req(tok(V36, "READINESS-CHAIN: PASS-L5", "67108864", "LIVE-RESIDUALS-V36: 4"),
        "HANGSYNTH36 base present + PASS-L5 tokens live")
    try:
        dl = Path.home() / "Downloads"
        names = os.listdir(dl) if dl.is_dir() else []
        dxb1 = [n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))]
        req(len(dxb1) == 0, f"live Downloads CP/CSC DXB1 count 0 got {len(dxb1)}")
    except OSError as e:
        req(False, f"live Downloads listdir ({e})")
    print(f"snapshot-only: GUIDE45 lexists={os.path.lexists(GUIDE45)} tmp-guide45 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-guide45')} "
          f"RELEASE32 lexists={os.path.lexists(RELEASE32)} tmp-release32 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-release32')} "
          f"STATUS41 lexists={os.path.lexists(STATUS41)} tmp-status41 lexists={os.path.lexists(ROOT / 'tmp' / 'phase-status41')} "
          f"BISECT size={BISECT.stat().st_size if BISECT.is_file() else '-'}B (snapshot-or-absent print only)")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH37-AUDIT.md"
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
