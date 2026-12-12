#!/usr/bin/env python3
"""test-hangsynth22.py — stdlib harness for acpi/HANGSYNTH22-AUDIT.md.

Asserts: delta-row count vs token (5) + sequential D22 numbering, old/new
verdict pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D22-01 GUIDE40 committed@HEAD git-show 527-530 + 67108864/APPLICABLE-4096;
D22-02 HEALTH36 PASS8 FAILSTATE4 4 GUIDE40-edge FAILs; D22-03 SHAFIX47 FIXED
guide39+safety1 census204 not-obsolete; D22-04 SHAFIX48 absent no-token
no-new-obsolete; D22-05 PUSH102 commit a26d8df 13 files), tokens (67108864,
PASS-L5, READINESS-CHAIN: PASS-L5, FD12 sha+desc89; L5 PASS only with landed
FD12BUILD sha+desc — img-alone never suffices), TRIAGE2 fixed3/obsolete4
restated, DEVICE-GATE quotes + thresholds + BOOT 67108864 size-GO all /
flash STOP print-pit+photo, residual confirm/no-reorder vs v21, tree 14
verbatim vs HANGSYNTH21 §5, §6 tokens, reclaim HOLD token.
Live: TEST-GUIDE :527-530 exact (working + git show HEAD:), GUIDE40@HEAD,
HEALTH36/SHAFIX47/PUSH102/FD12BUILD tokens; SHAFIX48 snapshot-or-absent print.
--seed flips 67108864 -> 67108865 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth22.py [--seed]
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH22-AUDIT.md"
V21 = ROOT / "acpi" / "HANGSYNTH21-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth22"
GUIDE40 = ROOT / "GUIDE40-AUDIT.md"
HEALTH36 = ROOT / "HEALTH36-AUDIT.md"
SHAFIX47 = ROOT / "SHAFIX47-AUDIT.md"
SHAFIX48 = ROOT / "SHAFIX48-AUDIT.md"
PUSH102 = ROOT / "PUSH102-AUDIT.md"
TESTGUIDE = ROOT / "TEST-GUIDE.md"
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D22-01", "GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED (v21 D21-01; living fold verified live, audit snapshot-or-absent then landed, no @HEAD commit verdict)", "GUIDE40-COMMITTED-AT-HEAD-TESTGUIDE527-530-APPLICABLE4096-GATE-STOP-UNCHANGED"),
    ("D22-02", "— (no HEALTH36 in v21; GUIDE40 fold carried live, edge FAILs predicted only)", "HEALTH36-PASS8-FAILSTATE4-GUIDE40EDGE"),
    ("D22-03", "— (no SHAFIX47 in v21; GUIDE40 predicted safety1 rc1 + guide39 rc1, SHAFIX follow-up needed)", "SHAFIX47-FIXED-GUIDE39-SAFETY1-CENSUS204-NOT-OBSOLETE"),
    ("D22-04", "— (no SHAFIX48 in v21)", "SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN"),
    ("D22-05", "— (no PUSH102 in v21; PUSH101 record folded in a26d8df subject at HEAD)", "PUSH102-LANDED-COMMIT-A26D8DF-13FILES-GUIDE40-IN-HEAD"),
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
    "GUIDE40-COMMITTED-AT-HEAD-TESTGUIDE527-530-APPLICABLE4096-GATE-STOP-UNCHANGED",
    "git show HEAD:TEST-GUIDE.md", "git show HEAD:GUIDE40-AUDIT.md",
    "a26d8dfe18f47f12c175bfd148b911990c722da1", "APPLICABLE-4096", "BOOT_bytes=67108864",
    "16384×4096", "type8 UFS sourced", "thresholds all size-GO",
    "BOOT `67108864` size-GO all", "flash STOP pending",
    "device print-pit+photo", "web ≠ on-device dump", "web PIT is not a device dump",
    "HEALTH36-AUDIT.md", "HEALTH36-PASS8-FAILSTATE4-GUIDE40EDGE",
    "PASS: 8", "FAIL-STATE: 4", "TOTAL: 12",
    "FAIL harnesses (4): scripts/test-guide39.py, scripts/test-safety1.py, scripts/test-status22.py, scripts/test-hangsynth20.py",
    "SHAFIX47-AUDIT.md", "SHAFIX47-FIXED-GUIDE39-SAFETY1-CENSUS204-NOT-OBSOLETE",
    "FIXED (live-guard, not OBSOLETE-BY-DESIGN)", "Census total: 204 lines",
    "SAFE-CONSISTENT: 204", "TEST-GUIDE.md: 86 token lines",
    "SHAFIX48-AUDIT.md", "SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN",
    "No new obsolete from SHAFIX48", "no new obsolete",
    "PUSH102-AUDIT.md", "PUSH102-LANDED-COMMIT-A26D8DF-13FILES-GUIDE40-IN-HEAD",
    "166750", "13 files",
    "boot-cause NONE", "device effect: none",
    "harness effect:", "device-gate effect:", "853c87ce", FD12_FD_SHA,
    "descriptor count 89 both methods", "desc 89", "BUILD PASS rc0",
    "img-alone ≠ PASS", "PRESENT-UNVERIFIED", "FD12BUILD-AUDIT.md", "sha+desc",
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
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "DELTA-ROWS: 5",
    "LIVE-RESIDUALS-V22: 4", "CONFIRMED same as v21",
    "Unmodelled photo text", "EL3 CNTVCR freeze", "Live corruption",
    "Joint memmap interaction outside modelled margins",
    "DISK-RECLAIM-TOKEN", "HOLD-now reclaimable 0 B", "1366644356",
    "2026-12-12T20:26:37", "DF_FREE_NOW 8911900672", "+1469980672",
    "Download mode", "print-pit", "pit-parse", "PHOTO-INTAKE",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "BOOT_bytes = parsed_int × F", "PIT-BOOT-OVERSIZE",
               "fit UNKNOWN", "8388608", "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
               "web PIT is not a device dump", "BOOT `67108864` size-GO all",
               "flash STOP pending", "device print-pit+photo",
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
        if re.match(r"\| D22-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 5 and all("boot-cause none" in l.lower() for l in dlines),
        f"{label}: boot-cause NONE on every D22 row ({len(dlines)} rows)")
    req(len(dlines) == 5 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D22 row")
    req(len(dlines) == 5 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D22 row")
    req(len(dlines) == 5 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D22 row")
    req(len(dlines) == 5 and "a26d8df" in dlines[0] and "67108864" in dlines[0]
        and "APPLICABLE-4096" in dlines[0] and "git show HEAD:TEST-GUIDE.md` rc0" in dlines[0],
        f"{label}: D22-01 GUIDE40@HEAD git-show / sourced-size token")
    req(len(dlines) == 5 and "PASS: 8" in dlines[1] and "FAIL-STATE: 4" in dlines[1]
        and "scripts/test-status22.py" in dlines[1] and "scripts/test-hangsynth20.py" in dlines[1],
        f"{label}: D22-02 HEALTH36 4 GUIDE40-edge FAIL token")
    req(len(dlines) == 5 and "FIXED (live-guard, not OBSOLETE-BY-DESIGN)" in dlines[2]
        and "Census total: 204 lines" in dlines[2] and "PASS rc0" in dlines[2],
        f"{label}: D22-03 SHAFIX47 FIXED guide39/safety1 census204 token")
    req(len(dlines) == 5 and "SHAFIX48-AUDIT.md` ABSENT" in dlines[3]
        and "NO new obsolete" in dlines[3] and "no obsolete token found" in dlines[3],
        f"{label}: D22-04 SHAFIX48 absent/no-token/no-new-obsolete token")
    req(len(dlines) == 5 and "a26d8dfe18f47f12c175bfd148b911990c722da1" in dlines[4]
        and "13 files" in dlines[4],
        f"{label}: D22-05 PUSH102 commit a26d8df token")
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
    req("CONFIRMED same as v21" in text, f"{label}: residuals confirm/no-reorder vs v21 token")
    req("LIVE-RESIDUALS-V22: 4" in text, f"{label}: LIVE-RESIDUALS-V22: 4 token")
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
        v21dt = [l for l in V21.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v21dt, f"{label}: DT lines verbatim vs HANGSYNTH21 ({len(dt)}=={len(v21dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH21 read ({e})")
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
    # GUIDE40 @HEAD via git show (read-only)
    try:
        r = subprocess.run(["git", "show", "HEAD:TEST-GUIDE.md"], capture_output=True, text=True, cwd=ROOT, timeout=30)
        hl = r.stdout.splitlines()
        req(r.returncode == 0 and all((hl[n - 1] if len(hl) >= n else "") == w for n, w in TG_LINES.items()),
            "git show HEAD:TEST-GUIDE.md :527-530 exact lines (GUIDE40@HEAD)")
        r2 = subprocess.run(["git", "show", "HEAD:GUIDE40-AUDIT.md"], capture_output=True, text=True, cwd=ROOT, timeout=30)
        req(r2.returncode == 0 and "APPLICABLE-4096" in r2.stdout and "67108864" in r2.stdout,
            "git show HEAD:GUIDE40-AUDIT.md rc0 APPLICABLE-4096/67108864 tokens")
    except Exception as e:
        req(False, f"git show HEAD check ({e})")
    req(tok(HEALTH36, "PASS: 8", "FAIL-STATE: 4",
            "FAIL harnesses (4): scripts/test-guide39.py, scripts/test-safety1.py, scripts/test-status22.py, scripts/test-hangsynth20.py"),
        "HEALTH36 landed + PASS8/FAILSTATE4 tokens live")
    if SHAFIX47.is_file():
        req(tok(SHAFIX47, "FIXED (live-guard, not OBSOLETE-BY-DESIGN)", "Census total: 204 lines"),
            "SHAFIX47 landed + FIXED/census204 tokens live")
    else:
        req(True, "SHAFIX47-AUDIT.md ABSENT at live check (snapshot-or-absent in audit)")
    req(tok(PUSH102, "a26d8dfe18f47f12c175bfd148b911990c722da1", "166750"),
        "PUSH102 landed + commit a26d8df/166750 tokens live")
    req(tok(FD12BUILD, FD12_FD_SHA, "89"),
        "FD12BUILD landed + FD sha/desc89 tokens live")
    req(tok(V21, "READINESS-CHAIN: PASS-L5", "APPLICABLE-4096", "67108864"),
        "HANGSYNTH21 base present + PASS-L5 tokens live")
    print(f"snapshot-only: SHAFIX48 lexists={os.path.lexists(SHAFIX48)} "
          f"test-shafix48 lexists={os.path.lexists(ROOT / 'scripts' / 'test-shafix48.py')} "
          f"SHAFIX47 lexists={os.path.lexists(SHAFIX47)} PUSH102 lexists={os.path.lexists(PUSH102)}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH22-AUDIT.md"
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
