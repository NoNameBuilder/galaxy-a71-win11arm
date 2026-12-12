#!/usr/bin/env python3
"""test-hangsynth23.py — stdlib harness for acpi/HANGSYNTH23-AUDIT.md.

Asserts: delta-row count vs token (4) + sequential D23 numbering, old/new
verdict pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D23-01 SHAFIX48 FIXED status22 live-guard; D23-02 SHAFIX48 FIXED
hangsynth20 live-guard, both not OBSOLETE-BY-DESIGN; D23-03 HEALTH37
PASS12 FAILSTATE0 TOTAL12 all-4-edges-PASS; D23-04 RELEASE20 PASS0
BLOCKED7 CHANGED0 UNCHANGED7), tokens (67108864, PASS-L5,
READINESS-CHAIN: PASS-L5, FD12 sha+desc89; L5 PASS only with landed
FD12BUILD sha+desc — img-alone never suffices), TRIAGE2 fixed3/obsolete4
restated (obsolete exact4 unchanged by SHAFIX48), DEVICE-GATE quotes +
thresholds + BOOT 67108864 size-GO all / flash STOP pending device
dump+photo, residual confirm/no-reorder vs v22, tree 14 verbatim vs
HANGSYNTH22 §5, §6 tokens, reclaim HOLD token.
Live: TEST-GUIDE :527-530 exact (working + git show HEAD:), SHAFIX48 /
HEALTH37 / RELEASE20 / FD12BUILD tokens; HEALTH37 snapshot-or-absent print.
--seed flips 67108864 -> 67108865 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth23.py [--seed]
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH23-AUDIT.md"
V22 = ROOT / "acpi" / "HANGSYNTH22-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth23"
SHAFIX48 = ROOT / "SHAFIX48-AUDIT.md"
HEALTH37 = ROOT / "HEALTH37-AUDIT.md"
RELEASE20 = ROOT / "RELEASE20-AUDIT.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D23-01", "SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN (v22 D22-04)", "SHAFIX48-FIXED-STATUS22-LIVEGUARD-NOT-OBSOLETE"),
    ("D23-02", "SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN (v22 D22-04)", "SHAFIX48-FIXED-HANGSYNTH20-LIVEGUARD-NOT-OBSOLETE"),
    ("D23-03", "— (no HEALTH37 in v22; HEALTH36 PASS8 FAILSTATE4 GUIDE40-edge at v22 D22-02, SHAFIX47 fixed 2 edges D22-03, SHAFIX48 edges D23-01/D23-02 here)", "HEALTH37-PASS12-FAILSTATE0-TOTAL12-ALL4EDGES-PASS"),
    ("D23-04", "— (no RELEASE20 in v22; RELEASE19 PASS0 BLOCKED7 CHANGED0 carried at v22 base)", "RELEASE20-PASS0-BLOCKED7-CHANGED0-UNCHANGED7"),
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
    "TEST-GUIDE.md:527-530", "snapshot-or-absent", "boot-cause NONE",
    "device effect: none", "harness effect:", "device-gate effect:",
    "SHAFIX48-AUDIT.md", "SHAFIX48-FIXED-STATUS22-LIVEGUARD-NOT-OBSOLETE",
    "SHAFIX48-FIXED-HANGSYNTH20-LIVEGUARD-NOT-OBSOLETE",
    "LIVE-GUARD (both)", "OBSOLETE-BY-DESIGN considered, rejected",
    "scripts/test-status22.py", "scripts/test-hangsynth20.py",
    "16384×4096=67108864", "APPLICABLE-4096", "TG_LINES[527]",
    "size-GO under BOTH factors", "16384×512=8388608",
    "HEALTH37-AUDIT.md", "HEALTH37-PASS12-FAILSTATE0-TOTAL12-ALL4EDGES-PASS",
    "PASS: 12", "FAIL-STATE: 0", "TOTAL: 12", "FAIL harnesses (0): (none)",
    "PASS +4, FAIL-STATE −4, TOTAL ±0",
    "RELEASE20-AUDIT.md", "RELEASE20-PASS0-BLOCKED7-CHANGED0-UNCHANGED7",
    "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7", "BLOCKER-REFINED: 0",
    "STILL-BLOCKED: 4", "EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1",
    "DEVICE-SNAPSHOT-BLOCKED: 2", "READINESS-CHAIN: PRESENT-L1-L5",
    "CHAIN-STATE-CHANGED: 0", "GATE-CRITERIA: 7",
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
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 4",
    "LIVE-RESIDUALS-V23: 4", "CONFIRMED same as v22",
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
        if re.match(r"\| D23-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 4 and all("boot-cause none" in l.lower() for l in dlines),
        f"{label}: boot-cause NONE on every D23 row ({len(dlines)} rows)")
    req(len(dlines) == 4 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D23 row")
    req(len(dlines) == 4 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D23 row")
    req(len(dlines) == 4 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D23 row")
    req(len(dlines) == 4 and "LIVE-GUARD (both)" in dlines[0]
        and "16384×4096=67108864" in dlines[0] and "APPLICABLE-4096" in dlines[0]
        and "RESULT FAIL (4 fails)" in dlines[0],
        f"{label}: D23-01 SHAFIX48 FIXED status22 live-guard token")
    req(len(dlines) == 4 and "LIVE-GUARD (both)" in dlines[1]
        and "TG_LINES[527]" in dlines[1] and "RESULT FAIL: 3 checks failed" in dlines[1],
        f"{label}: D23-02 SHAFIX48 FIXED hangsynth20 live-guard token")
    req(len(dlines) == 4 and "PASS: 12" in dlines[2] and "FAIL-STATE: 0" in dlines[2]
        and "TOTAL: 12" in dlines[2] and "scripts/test-status22.py" in dlines[2]
        and "scripts/test-hangsynth20.py" in dlines[2],
        f"{label}: D23-03 HEALTH37 PASS12/FAILSTATE0 all-edges-PASS token")
    req(len(dlines) == 4 and "PASS: 0 BLOCKED: 7" in dlines[3] and "CHANGED: 0" in dlines[3]
        and "UNCHANGED: 7" in dlines[3] and "BLOCKER-REFINED: 0" in dlines[3],
        f"{label}: D23-04 RELEASE20 PASS0/BLOCKED7/CHANGED0 token")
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
    req("scripts/test-status22.py` FIXED" in text and "scripts/test-hangsynth20.py`" in text
        and "both its files FIXED not OBSOLETE-BY-DESIGN" in text,
        f"{label}: SHAFIX48 both-FIXED-not-obsolete token (obsolete set unchanged)")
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
    req("CONFIRMED same as v22" in text, f"{label}: residuals confirm/no-reorder vs v22 token")
    req("LIVE-RESIDUALS-V23: 4" in text, f"{label}: LIVE-RESIDUALS-V23: 4 token")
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
        v22dt = [l for l in V22.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v22dt, f"{label}: DT lines verbatim vs HANGSYNTH22 ({len(dt)}=={len(v22dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH22 read ({e})")
    s6 = sec(text, "## 6.", "## 7.")
    for tok in ["Download mode", "print-pit", "pit-parse", "R08→R11→R09", "PHOTO-INTAKE"]:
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
    # GUIDE40 fold @HEAD via git show (read-only)
    try:
        r = subprocess.run(["git", "show", "HEAD:TEST-GUIDE.md"], capture_output=True, text=True, cwd=ROOT, timeout=30)
        hl = r.stdout.splitlines()
        req(r.returncode == 0 and all((hl[n - 1] if len(hl) >= n else "") == w for n, w in TG_LINES.items()),
            "git show HEAD:TEST-GUIDE.md :527-530 exact lines (GUIDE40@HEAD)")
    except Exception as e:
        req(False, f"git show HEAD check ({e})")
    req(tok(SHAFIX48, "LIVE-GUARD (both)", "OBSOLETE-BY-DESIGN considered, rejected",
            "16384×4096=67108864", "APPLICABLE-4096"),
        "SHAFIX48 landed + both-FIXED live-guard tokens live")
    if HEALTH37.is_file():
        req(tok(HEALTH37, "PASS: 12", "FAIL-STATE: 0", "TOTAL: 12",
                "FAIL harnesses (0): (none)"),
            "HEALTH37 landed + PASS12/FAILSTATE0/TOTAL12 tokens live")
    else:
        req(True, "HEALTH37-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    req(tok(RELEASE20, "PASS: 0 BLOCKED: 7", "CHANGED: 0", "UNCHANGED: 7",
            "BLOCKER-REFINED: 0"),
        "RELEASE20 landed + PASS0/BLOCKED7/CHANGED0 tokens live")
    req(tok(FD12BUILD, FD12_FD_SHA, "89"),
        "FD12BUILD landed + FD sha/desc89 tokens live")
    req(tok(V22, "READINESS-CHAIN: PASS-L5", "67108864"),
        "HANGSYNTH22 base present + PASS-L5 tokens live")
    print(f"snapshot-only: HEALTH37 lexists={os.path.lexists(HEALTH37)} "
          f"test-health37 lexists={os.path.lexists(ROOT / 'scripts' / 'test-health37.py')} "
          f"SHAFIX48 lexists={os.path.lexists(SHAFIX48)} RELEASE20 lexists={os.path.lexists(RELEASE20)}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH23-AUDIT.md"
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
