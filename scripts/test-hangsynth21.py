#!/usr/bin/env python3
"""test-hangsynth21.py — stdlib harness for acpi/HANGSYNTH21-AUDIT.md.

Asserts: delta-row count vs token (3) + sequential D21 numbering, old/new
verdict pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D21-01 GUIDE40 snapshot-or-absent TEST-GUIDE:527-530 live lines +
67108864/APPLICABLE-4096 sourced + flash STOP; D21-02 WEBPIT3 in
DEVICE-GATE BOOT 67108864 sourced size-GO STOP pending dump;
D21-03 RELEASE19 landed PASS0 BLOCKED7 CHANGED0), tokens
(67108864 token, APPLICABLE-4096 token, PASS-L5 token, READINESS-CHAIN: PASS-L5, 16384,
1517568, 1564672, FD12 FD sha 853c87ce..., desc 89; L5 PASS only with landed
FD12BUILD sha+desc — img-alone never suffices), TRIAGE2 fixed3/obsolete4
restated, DEVICE-GATE quotes + thresholds, residual confirm/no-reorder vs
v20, tree 14 verbatim vs HANGSYNTH20 §5, §6 tokens, reclaim HOLD token.
Live: TEST-GUIDE :527-530 exact, GUIDE40 snapshot-or-absent,
WEBPIT3/RELEASE19/FD12BUILD tokens live.
--seed flips 67108864 -> 67108865 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth21.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH21-AUDIT.md"
V20 = ROOT / "acpi" / "HANGSYNTH20-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth21"
GUIDE40 = ROOT / "GUIDE40-AUDIT.md"
WEBPIT2 = ROOT / "WEBPIT2-AUDIT.md"
WEBPIT3 = ROOT / "WEBPIT3-AUDIT.md"
RELEASE19 = ROOT / "RELEASE19-AUDIT.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D21-01", "GUIDE39-LANDED-TESTGUIDE527-530-GATE-STOP-UNCHANGED (v20 D20-01; `FACTOR-CONFLICT` no-pick wording at `TEST-GUIDE.md:527-530`)", "GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED"),
    ("D21-02", "WEBPIT3-LANDED-APPLICABLE-4096-GATE-STOP-REGARDLESS (v20 D20-02; verdict folded, both candidates carried in §3)", "WEBPIT3-DEVICE-GATE-BOOT-67108864-SOURCED-SIZEGO-STOP-PENDING-DUMP"),
    ("D21-03", "— (no RELEASE19 in v20; RELEASE18 `PASS: 0 BLOCKED: 7` carried at v20 D20-03)", "RELEASE19-LANDED-PASS0-BLOCKED7-CHANGED0"),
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
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "PASS-L5", "8388608", "67108864", "16384",
    "TEST-GUIDE.md:527-530", "GUIDE40-AUDIT.md", "snapshot-or-absent",
    "GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED",
    "WEBPIT3-DEVICE-GATE-BOOT-67108864-SOURCED-SIZEGO-STOP-PENDING-DUMP", "WEBPIT3-AUDIT.md",
    "APPLICABLE-4096", "BOOT_bytes=67108864", "16384×4096", "type8 UFS sourced",
    "thresholds all size-GO", "Flash STOP pending same-session device print-pit unchanged",
    "STOP pending same-session print-pit regardless",
    "Device Type `8`", "UFS 2.1", "103435", "6823936", "65544192",
    "RELEASE19-LANDED-PASS0-BLOCKED7-CHANGED0", "RELEASE19-AUDIT.md",
    "PASS: 0 BLOCKED: 7", "CHANGED: 0", "BLOCKER-REFINED: 2", "READINESS-CHAIN: PRESENT-L1-L5",
    "boot-cause NONE", "device effect: none",
    "harness effect:", "device-gate effect:", "web ≠ on-device dump",
    "web PIT is not a device dump", "853c87ce", FD12_FD_SHA,
    "descriptor count 89 both methods", "desc 89", "BUILD PASS rc0",
    "img-alone ≠ PASS", "PRESENT-UNVERIFIED", "FD12BUILD-AUDIT.md", "sha+desc",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS", "L5 FD12 PASS",
    "335784", "56034", "6664", "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
    "BOOT_bytes = parsed_int × F", "BOOT-SIZE-NOT-FOUND", "Exit: 0 found, 2 not found",
    "exit 2", "no PIT dump on host", "BOOT block count UNKNOWN",
    "no device photo evidence", "MemoryBaseAddress=", "SEC era", "DXE era",
    "PIT-BOOT-OVERSIZE", "fit UNKNOWN", "+30720", "protocol order, not pure size order",
    "smallest first-flash candidate", "not immediate next flash", "R08→R11→R09",
    "OBSOLETE-BY-DESIGN", "FAIL-by-design",
    "scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py",
    "scripts/test-guide35.py", "scripts/test-outcome4.py",
    "scripts/test-specx2.py", "scripts/test-guide33.py",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 3",
    "LIVE-RESIDUALS-V21: 4", "CONFIRMED same as v20",
    "Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
    "Joint memmap interaction outside modelled margins",
    "DISK-RECLAIM-TOKEN", "HOLD-now reclaimable 0 B", "1366644356",
    "2026-12-12T20:26:37", "DF_FREE_NOW 8911900672", "+1469980672",
    "Download mode", "print-pit", "pit-parse", "PHOTO-INTAKE",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "BOOT_bytes = parsed_int × F", "PIT-BOOT-OVERSIZE",
               "fit UNKNOWN", "8388608", "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
               "web PIT is not a device dump", "STOP pending same-session print-pit regardless",
               "Flash STOP pending same-session device", "print-pit unchanged",
               "no PIT dump on host", "no device photo evidence", "MemoryBaseAddress="]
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
        if re.match(r"\| D21-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 3 and all("boot-cause none" in l.lower() for l in dlines),
        f"{label}: boot-cause NONE on every D21 row ({len(dlines)} rows)")
    req(len(dlines) == 3 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D21 row")
    req(len(dlines) == 3 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D21 row")
    req(len(dlines) == 3 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D21 row")
    req(len(dlines) == 3 and "67108864" in dlines[0] and "APPLICABLE-4096" in dlines[0]
        and "TEST-GUIDE.md:527-530" in dlines[0] and "GUIDE40-AUDIT.md` ABSENT" in dlines[0],
        f"{label}: D21-01 GUIDE40 snapshot-or-absent 527-530 / sourced-size token")
    req(len(dlines) == 3 and "APPLICABLE-4096" in dlines[1]
        and "67108864" in dlines[1] and "8388608" in dlines[1]
        and "stays STOP pending" in dlines[1] and "web \u2260 on-device dump" in dlines[1]
        and "BOOT size now sourced" in dlines[1] and "thresholds all size-GO" in dlines[1],
        f"{label}: D21-02 WEBPIT3 DEVICE-GATE BOOT 67108864 sourced / gate STOP")
    req(len(dlines) == 3 and "RELEASE19-AUDIT.md` PRESENT" in dlines[2]
        and "PASS: 0 BLOCKED: 7" in dlines[2] and "BLOCKER-REFINED: 2" in dlines[2],
        f"{label}: D21-03 RELEASE19 landed PASS0 BLOCKED7 token")
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    fixed, obsolete = [], []
    for line in text.splitlines():
        mm = re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|", line)
        if mm:
            (fixed if mm.group(2).strip().startswith("FIXED") else
             obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed == FIXED3, f"{label}: TRIAGE2 fixed exact3 {fixed}")
    req(obsolete == OBSOLETE4, f"{label}: TRIAGE2 obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN") >= 4, f"{label}: OBSOLETE-BY-DESIGN token repeated")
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
    req("CONFIRMED same as v20" in text, f"{label}: residuals confirm/no-reorder vs v20 token")
    req("LIVE-RESIDUALS-V21: 4" in text, f"{label}: LIVE-RESIDUALS-V21: 4 token")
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
        v20dt = [l for l in V20.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v20dt, f"{label}: DT lines verbatim vs HANGSYNTH20 ({len(dt)}=={len(v20dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH20 read ({e})")
    s6 = sec(text, "## 6.", "## 7.")
    for tok in ["Download mode", "print-pit", "pit-parse", "R08→R11→R09", "PHOTO-INTAKE"]:
        req(tok in s6, f"{label}: §6 sequence token {tok!r} present")
    # reclaim HOLD token one line in §3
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
    if GUIDE40.is_file():
        req(tok(GUIDE40, "APPLICABLE-4096", "67108864", "8388608"),
            "GUIDE40 landed + applicable-4096 tokens live")
    else:
        req(True, "GUIDE40-AUDIT.md ABSENT at snapshot (TEST-GUIDE fold live-checked above)")
    req(tok(WEBPIT3, "APPLICABLE-4096", "67108864", "8388608", "16384", "UFS 2.1"),
        "WEBPIT3 landed + APPLICABLE-4096/arithmetic tokens live")
    req(tok(RELEASE19, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "BLOCKER-REFINED: 2"),
        "RELEASE19 landed + PASS0 BLOCKED7/CHANGED0 tokens live")
    req(tok(FD12BUILD, FD12_FD_SHA, "89"),
        "FD12BUILD landed + FD sha/desc89 tokens live")
    req(tok(V20, "READINESS-CHAIN: PASS-L5", "APPLICABLE-4096", "67108864"),
        "HANGSYNTH20 base present + PASS-L5 tokens live")
    print(f"snapshot-only: GUIDE40 lexists={os.path.lexists(GUIDE40)} "
          f"WEBPIT3 lexists={os.path.lexists(WEBPIT3)} "
          f"RELEASE19 lexists={os.path.lexists(RELEASE19)} size={RELEASE19.stat().st_size if RELEASE19.exists() else 0}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH21-AUDIT.md"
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
