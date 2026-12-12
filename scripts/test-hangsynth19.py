#!/usr/bin/env python3
"""test-hangsynth19.py — stdlib harness for acpi/HANGSYNTH19-AUDIT.md.

Asserts: delta-row count vs token (4) + sequential D19 numbering, old/new
verdict pairs, per-row boot-cause NONE + harness/device-gate/device effect
(D19-01 WEBPIT2 FACTOR-CONFLICT, oversize size-only GO under both 512/4096
factors, gate unchanged web != on-device dump; D19-02 RELEASE16
PASS: 0 BLOCKED: 7 BLOCKER-REFINED: 1 unchanged; D19-03 TMPRECLAIM1
reclaim HOLD guard-spec + DISK-RECLAIM-TOKEN; D19-04 STATUS20
CLAIMS: 13 CHANGED: 2), tokens (16384 token, PASS-L5 token, 8388608/
67108864 arithmetic, 1517568, 1564672, PASS-L5 chain token, DF_FREE_NOW
8911900672 / gate 7441920000 / margin +1469980672, FD12 FD sha 853c87ce...,
desc 89/87, L1..L5 with L5 PASS; an L5 PASS claim requires landed
FD12BUILD-AUDIT.md sha+desc tokens quoted here — img-alone never suffices),
TRIAGE2 fixed-vs-obsolete table restated (exact fixed 3 / exact obsolete 4,
health sweeps expect OBSOLETE set FAIL-by-design), DEVICE-GATE quotes +
blockers (pit-parse exit-2, oversize 1564672>1533952 fit UNKNOWN, no PIT
dump on host, no device photo evidence, MemoryBaseAddress, SEC 1-line vs
DXE 47-line), PITGATE1 arithmetic BOOT_bytes = parsed_int x F +
PIT-BOOT-OVERSIZE + G2-NOT-LANDED + thresholds one line each
(pristine1488896/bisect1517568/boot10 1533952/seclog1542144/1564672-group
in §3b order), §6 sequence tokens, residual rank order (confirm/no-reorder
vs v18), tree 14 verbatim vs HANGSYNTH18 §5 (+ HANGSYNTH17 §5), live bounded
checks (symlink, board, GenFw 335784, GenFds sizes, pristine/bisect/seclog/
boot10/r08/r11/r09/boot12-fd12 names+sizes, ASSETS10 DF token + landed
WEBPIT2/RELEASE16/TMPRECLAIM1/STATUS20 key tokens; live DF snapshot-only,
not asserted).
--seed flips FACTOR-CONFLICT -> FACTOR-PROVEN in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth19.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH19-AUDIT.md"
V18 = ROOT / "acpi" / "HANGSYNTH18-AUDIT.md"
V17 = ROOT / "acpi" / "HANGSYNTH17-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth19"
WEBPIT2 = ROOT / "WEBPIT2-AUDIT.md"
RELEASE16 = ROOT / "RELEASE16-AUDIT.md"
TMPRECLAIM1 = ROOT / "TMPRECLAIM1-AUDIT.md"
STATUS20 = ROOT / "STATUS20-AUDIT.md"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
LINK = FEEDS / "mu_basecore-8f10084c"
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"
ASSETS10 = ROOT / "ASSETS10-AUDIT.md"

EXPECTED = [
    ("D19-01", "WEBPIT1-LANDED-NO-EVIDENCE-OVERSIZE-UNKNOWN-OPEN (v18 D18-02)", "WEBPIT2-LANDED-FACTOR-CONFLICT-GATE-UNCHANGED"),
    ("D19-02", "— (no RELEASE16 in v18; RELEASE15 PASS: 0 BLOCKED: 7 carried)", "RELEASE16-LANDED-PASS0-BLOCKED7-BLOCKER-REFINED1"),
    ("D19-03", "— (no TMPRECLAIM1 in v18; DISKGROWTH1 reclaim candidates words-only carried)", "TMPRECLAIM1-LANDED-RECLAIM-HOLD-GUARDSPEC"),
    ("D19-04", "— (no STATUS20 in v18; STATUS19 CLAIMS: 13 CHANGED: 1 carried)", "STATUS20-LANDED-CLAIMS13-CHANGED2-UNCHANGED11"),
]
THRESHOLDS = ["BOOT_bytes ≥ 1488896", "BOOT_bytes ≥ 1517568", "BOOT_bytes ≥ 1533952",
              "BOOT_bytes ≥ 1542144", "BOOT_bytes ≥ 1564672"]
CAND_ORDER = ["Mu-a71-boot-pristine.img", "Mu-a71-boot-bisect.img", "Mu-a71-boot10.img",
              "Mu-a71-boot-seclog.img", "Mu-a71-boot12-fd12.img"]
FIXED3 = ["scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py"]
OBSOLETE4 = ["scripts/test-guide35.py", "scripts/test-outcome4.py",
             "scripts/test-specx2.py", "scripts/test-guide33.py"]
R09_FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
R09_IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
FD12_IMG_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
FULL_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
BOARD_SHA = "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "PASS-L5", "16384",
    "853c87ce", FD12_FD_SHA, "5b82dc20", FD12_IMG_SHA,
    "10cd638f", R09_IMG_SHA, "36a8fc07", R09_FD_SHA,
    "descriptor count 89 both methods", "desc 89",
    "descriptor count 87 both methods", "87 desc",
    "BUILD PASS rc0", "STOP-v2 S1/S2/S3 absent",
    "207 memmap-fwregions APPLY", "R09-applied", "Upper 0 absent", "WLAN",
    "FD12BUILD-AUDIT.md", "sha+desc", "img-alone ≠ PASS", "PRESENT-UNVERIFIED",
    "GUIDE37-FOLDIN-APPLIED", "RELEASE12-G3-STILL-BLOCKED-REFINED",
    "TRIAGE2-AUDIT.md", "OBSOLETE-BY-DESIGN",
    "FAIL-by-design", "FAIL-STATE-by-design",
    "scripts/test-guide36.py", "scripts/test-guide34.py", "scripts/test-photoform4.py",
    "scripts/test-guide35.py", "scripts/test-outcome4.py",
    "scripts/test-specx2.py", "scripts/test-guide33.py",
    "RESULT passes=28 fails=0", "RESULT passes=21 fails=0",
    "SHAFIX42-AUDIT.md", "cacbb7ad",
    "DECISION-ROWS: 27", "R27",
    "BOOT_bytes = parsed_int × F", "GO* iff", "smallest first-flash candidate",
    "protocol order, not pure size order", "device-gate effect:",
    "WEBPIT2-LANDED-FACTOR-CONFLICT-GATE-UNCHANGED", "WEBPIT2-AUDIT.md",
    "FACTOR-CONFLICT", "FACTOR-PROVEN", "NO-EVIDENCE",
    "16384 * 512 = 8388608", "16384 * 4096 = 67108864",
    "16384*512 = 8388608", "16384*4096 = 67108864",
    "8388608", "67108864", "6823936", "65544192", "6899712", "65619968",
    "web ≠ on-device dump", "Gate rule unchanged", "gate still PIT-dump device evidence",
    "SM-A715F_PIT.zip", "A71_EUR_OPEN.pit", "103435", "Block Count",
    "SM-A716S", "SM-A716B", "17972985",
    "PIT assumes that a unit size of block is 512 bytes",
    "RELEASE16-LANDED-PASS0-BLOCKED7-BLOCKER-REFINED1", "RELEASE16-AUDIT.md",
    "PASS: 0 BLOCKED: 7", "BLOCKER-REFINED: 1", "READINESS-CHAIN: PRESENT-L1-L5",
    "TMPRECLAIM1-LANDED-RECLAIM-HOLD-GUARDSPEC", "TMPRECLAIM1-AUDIT.md",
    "DISK-RECLAIM-TOKEN", "DF_FREE_NOW 8911900672", "8911900672",
    "7441920000", "+1469980672", "8911900672-7441920000=1469980672",
    "929689528", "430722241", "6232587", "1360411769", "1366644356",
    "929689528+430722241=1360411769", "1360411769+6232587=1366644356",
    "2026-12-12T20:26:37", "2026-12-12T21:56:52", "2026-12-12T20:26:51",
    "HOLD", "GUARDSPEC", "reclaimable now 0", "stockxbl", "4194304", "coordinator-approved",
    "STATUS20-LANDED-CLAIMS13-CHANGED2-UNCHANGED11", "STATUS20-AUDIT.md",
    "CLAIMS: 13", "8908914688", "+1466994688", "c674b55",
    "c674b55fb20da3011b0b362d5526584d2ff22cdb",
    "PIT-BOOT-OVERSIZE", "G2-NOT-LANDED", "1488896", "1517568", "1542144",
    "Mu-a71-boot-pristine.img", "Mu-a71-boot-bisect.img", "Mu-a71-boot-seclog.img",
    "DEVICE-GATE", "BOOT-SIZE-NOT-FOUND", "exit 2", "Exit: 0 found, 2 not found",
    "no PIT dump on host", "no usable PIT dump on host", "BOOT block count UNKNOWN",
    "no device photo evidence", "DF_FREE 8556138496", "8556138496", "+1114218496",
    "OVERSIZE FLAG", "oversize_flag=True", "1564672", "1533952", "+30720",
    "fit UNKNOWN", "margin = BOOT_bytes − 1533952", "PIT-AUDIT.md", "pit-parse", "PITGATE1",
    "MemoryBaseAddress=", "earliest full-pass proof",
    "1-line `Exception at` only = SEC era", "~47-line dump ending ASSERT = DXE era",
    "Stage 3 late flash candidate", "not immediate next flash",
    "flash-gated-on-B1-photo-sequence", "R08→R11→R09",
    "335784", "GENFW_SIZE=335784",
    "mu_basecore-89034cbb", "mu_basecore-8f10084c", FULL_COMMIT, BOARD_SHA,
    "FETCH_ATTEMPT=0", "56034", "6664", "3145728",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
    "L5 FD12 PASS", "boot-cause NONE", "device effect: none", "harness effect:",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "CONFIRMED same as v18", "LIVE-RESIDUALS-V19: 4",
    "Mu-a71-boot12-fd12.img", "Mu-a71-boot-r09rev.img", "Mu-a71-boot10.img",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "Exit: 0 found, 2 not found", "exit 2",
               "no PIT dump on host", "BOOT block count UNKNOWN",
               "no device photo evidence", "PITGATE1", "BOOT_bytes = parsed_int × F",
               "OVERSIZE FLAG", "1564672", "1533952", "fit UNKNOWN",
               "MemoryBaseAddress=", "SEC era", "DXE era",
               "Stage 3 late flash candidate", "R08→R11→R09",
               "FACTOR-CONFLICT", "16384", "8388608", "67108864",
               "web ≠ on-device dump", "6823936", "65544192",
               "DISK-RECLAIM-TOKEN", "1366644356", "2026-12-12T20:26:37"]
SEQ_TOKENS = ["Download mode", "print-pit", "pit-parse", "R08→R11→R09",
              "PHOTO-INTAKE", "not immediate next flash", "main-agent/user only"]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze",
         "Live corruption", "Joint memmap interaction"]
LINKS = ["L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
         "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
         "L5 FD12 PASS"]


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
        if re.match(r"\| D19-\d+ \|", line):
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
        f"{label}: boot-cause NONE on every D19 row ({len(dlines)} rows)")
    req(len(dlines) == 4 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D19 row")
    req(len(dlines) == 4 and all("harness effect:" in l for l in dlines),
        f"{label}: harness effect stated on every D19 row")
    req(len(dlines) == 4 and all("device-gate effect:" in l for l in dlines),
        f"{label}: device-gate effect stated on every D19 row")
    req(len(dlines) == 4 and "FACTOR-CONFLICT" in dlines[0] and "16384" in dlines[0]
        and "8388608" in dlines[0] and "67108864" in dlines[0]
        and "web ≠ on-device dump" in dlines[0],
        f"{label}: D19-01 WEBPIT2 FACTOR-CONFLICT / 16384 / both-factor arithmetic / gate-unchanged")
    req(len(dlines) == 4 and "PASS: 0 BLOCKED: 7" in dlines[1] and "BLOCKER-REFINED: 1" in dlines[1],
        f"{label}: D19-02 RELEASE16 PASS0 BLOCKED7 BLOCKER-REFINED1 token")
    req(len(dlines) == 4 and "1366644356" in dlines[2] and "HOLD" in dlines[2]
        and "2026-12-12T20:26:37" in dlines[2],
        f"{label}: D19-03 TMPRECLAIM1 HOLD / conditional total / crossing token")
    req(len(dlines) == 4 and "CLAIMS: 13" in dlines[3] and "8908914688" in dlines[3],
        f"{label}: D19-04 STATUS20 CLAIMS13 disk token")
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
    s3b = sec(text, "### 3b.", "### 3c.")
    pos = [s3b.find(x) for x in CAND_ORDER]
    req(all(p >= 0 for p in pos) and pos == sorted(pos),
        f"{label}: §3b candidate order pristine>bisect>boot10>seclog>1564672grp {pos}")
    req(s3b.count("1564672") >= 3 and "PIT-BOOT-OVERSIZE" in s3b,
        f"{label}: §3b 1564672-group STOP/PIT-BOOT-OVERSIZE tokens")
    req("LIVE-RESIDUALS-V19: 4" in text, f"{label}: LIVE-RESIDUALS-V19: 4 token")
    s4 = sec(text, "## 4.", "## 5.")
    pos = [s4.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v18" in text, f"{label}: residuals confirm/no-reorder vs v18 token")
    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14", f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)], f"{label}: DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,
        f"{label}: tree-leaf count statement verbatim")
    dt = [l for l in text.splitlines() if re.match(r"\| DT-\d+ \|", l)]
    try:
        v18dt = [l for l in V18.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v18dt, f"{label}: DT lines verbatim vs HANGSYNTH18 ({len(dt)}=={len(v18dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH18 read ({e})")
    try:
        v17dt = [l for l in V17.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v17dt, f"{label}: DT lines verbatim vs HANGSYNTH17 ({len(dt)}=={len(v17dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH17 read ({e})")
    s6 = sec(text, "## 6.", "## 7.")
    for tok in SEQ_TOKENS:
        req(tok in s6, f"{label}: §6 sequence token {tok[:50]!r} present")
    return fails


def live_check():
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  live: {msg}")
        if not cond:
            fails.append(msg)

    try:
        names = sorted(os.listdir(FEEDS))
        req(names == ["mu_basecore-89034cbb", "mu_basecore-8f10084c"], f"feeds listdir 2 names {names}")
    except OSError as e:
        req(False, f"feeds listdir ({e})"); return fails
    req(os.path.islink(LINK) and os.readlink(LINK) == "mu_basecore-89034cbb", "symlink readlink token")
    req(os.path.isdir(LINK), "8f10084c isdir via symlink")
    try:
        head = (LINK / ".git" / "HEAD").read_text().strip()
    except OSError as e:
        head = f"<err {e}>"
    req(head == FULL_COMMIT, f"HEAD via symlink == full commit ({head[:40]}...)")
    try:
        b = BOARD.read_bytes(); sha = hashlib.sha256(b).hexdigest()
    except OSError as e:
        req(False, f"board read ({e})"); b, sha = b"", ""
    req(len(b) == 972 and sha == BOARD_SHA and b.count(b"schema_version") == 0,
        f"board size/sha/schema0 ({len(b)}/{sha[:8]})")
    genfw = LINK / "BaseTools/Source/C/bin/GenFw"
    try:
        gsize = genfw.stat().st_size
    except OSError:
        gsize = -1
    req(gsize == 335784, f"GenFw size stat 335784 ({gsize})")
    for rel, sz in [("BaseTools/Source/Python/GenFds/FfsInfStatement.py", 56034),
                    ("BaseTools/Source/Python/GenFds/Section.py", 6664)]:
        p = LINK / rel
        req(p.is_file() and p.stat().st_size == sz, f"GenFds {rel} size {sz}")
    try:
        outnames = sorted(os.listdir(ROOT / "out"))
    except OSError as e:
        outnames = []; print(f"snapshot-only: out listdir err {e}")
    for n, sz in [("Mu-a71-boot-pristine.img", 1488896), ("Mu-a71-boot-bisect.img", 1517568),
                  ("Mu-a71-boot10.img", 1533952), ("Mu-a71-boot-seclog.img", 1542144),
                  ("Mu-a71-boot-r08rev.img", 1564672), ("Mu-a71-boot-r11rev.img", 1564672),
                  ("Mu-a71-boot-r09rev.img", 1564672), ("Mu-a71-boot12-fd12.img", 1564672)]:
        p = ROOT / "out" / n
        try:
            actual = p.stat().st_size
        except OSError:
            actual = -1
        req(n in outnames and actual == sz, f"{n} name+size {sz} in out listdir ({actual})")
    try:
        a10 = ASSETS10.read_text(errors="replace")
    except OSError:
        a10 = ""
    req("DF_FREE 8556138496" in a10 and "7441920000" in a10,
        "ASSETS10 present + DF_FREE 8556138496 / gate tokens live")
    req((ROOT / "PITGATE1-AUDIT.md").is_file(), "PITGATE1-AUDIT present (folded v16)")

    def tok(path, *toks):
        try:
            t = path.read_text(errors="replace")
        except OSError:
            t = ""
        return all(x in t for x in toks)

    req(tok(WEBPIT2, "FACTOR-CONFLICT", "8388608", "67108864", "16384"),
        "WEBPIT2 landed + FACTOR-CONFLICT/arithmetic/16384 tokens live")
    req(tok(RELEASE16, "PASS: 0 BLOCKED: 7", "BLOCKER-REFINED: 1"),
        "RELEASE16 landed + PASS0 BLOCKED7/BLOCKER-REFINED1 tokens live")
    req(tok(TMPRECLAIM1, "929689528", "1366644356", "2026-12-12T20:26:37", "HOLD"),
        "TMPRECLAIM1 landed + HOLD/crossing/total tokens live")
    req(tok(STATUS20, "CLAIMS: 13", "CHANGED: 2", "8908914688", "c674b55"),
        "STATUS20 landed + CLAIMS13/CHANGED2 tokens live")
    try:
        v = os.statvfs(ROOT); df = v.f_bavail * v.f_frsize
    except OSError:
        df = -1
    print(f"snapshot-only: WEBPIT2 lexists={os.path.lexists(WEBPIT2)} "
          f"RELEASE16 lexists={os.path.lexists(RELEASE16)} "
          f"TMPRECLAIM1 lexists={os.path.lexists(TMPRECLAIM1)} "
          f"STATUS20 lexists={os.path.lexists(STATUS20)} DF_FREE_LIVE={df}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH19-AUDIT.md"
        seeded = text.replace("FACTOR-CONFLICT", "FACTOR-PROVEN")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped token FACTOR-CONFLICT -> FACTOR-PROVEN in {seed} (flipped={flipped})")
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
