#!/usr/bin/env python3
"""test-hangsynth14.py — stdlib harness for acpi/HANGSYNTH14-AUDIT.md.

Asserts: delta-row count vs token + sequential D14 numbering, old/new
verdict pairs, per-row boot-cause NONE + device effect, tokens (FD12 FD
sha 853c87ce..., FD12 img sha 5b82dc20..., desc 89/87, chain PASS-L5,
L1..L5 with L5 PASS; an L5 PASS claim requires landed FD12BUILD-AUDIT.md
sha+desc tokens quoted here — img-alone never suffices), GUIDE37/
RELEASE12 snapshot tokens, DEVICE-GATE quotes (pit-parse exit-2, oversize
1564672>1533952 fit UNKNOWN, MemoryBaseAddress, SEC 1-line vs DXE 47-line),
§6 sequence tokens, residual rank order (confirm/no-reorder vs v13),
tree 14 verbatim vs HANGSYNTH13 §5, live bounded checks (symlink, board,
GenFw 335784, GenFds sizes, r08/r11/r09/boot12-fd12/boot10 names+sizes).
GUIDE37/RELEASE12 presence + DF printed snapshot-only, not asserted.
--seed flips 853c87ce -> 853c87cf in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth14.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH14-AUDIT.md"
V13 = ROOT / "acpi" / "HANGSYNTH13-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth14"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
LINK = FEEDS / "mu_basecore-8f10084c"
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D14-01", "GUIDE37-AUDIT.md ABSENT at v13 snapshot (FD12 present wording not yet in living docs, v13 §5)", "GUIDE37-FOLDIN-APPLIED"),
    ("D14-02", "RELEASE12-AUDIT.md ABSENT at v13 snapshot; carried G3 EVIDENCE-FORM-UNPRODUCIBLE-HERE / L5 PRESENT-UNVERIFIED from RELEASE11 (v13 §0)", "RELEASE12-G3-STILL-BLOCKED-REFINED"),
]
R09_FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
R09_IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
FD12_IMG_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
FULL_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
BOARD_SHA = "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "PASS-L5",
    "853c87ce", FD12_FD_SHA, "5b82dc20", FD12_IMG_SHA,
    "10cd638f", R09_IMG_SHA, "36a8fc07", R09_FD_SHA,
    "descriptor count 89 both methods", "desc 89",
    "descriptor count 87 both methods", "desc 87",
    "BUILD PASS rc0", "STOP-v2 S1/S2/S3 absent",
    "207 memmap-fwregions APPLY", "R09-applied", "Upper 0 absent", "WLAN",
    "FD12BUILD-AUDIT.md", "sha+desc", "img-alone ≠ PASS", "PRESENT-UNVERIFIED",
    "GUIDE37-AUDIT.md", "GUIDE37-FOLDIN-APPLIED", "tmp/phase-guide37",
    "R27", "DECISION-ROWS: 27", "DRIFT-SKIP: none",
    "RELEASE12-AUDIT.md", "RELEASE12-G3-STILL-BLOCKED-REFINED",
    "G2-NOT-LANDED", "PIT-BOOT-OVERSIZE", "BLOCKER-REFINED: 2",
    "READINESS-CHAIN: PRESENT-L1-L5", "CHAIN-L5=PASS-BUILD",
    "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
    "RELEASE11-AUDIT.md", "CHAIN-L5-FD12=PRESENT-UNVERIFIED",
    "DEVICE-GATE", "BOOT-SIZE-NOT-FOUND", "exit 2", "Exit: 0 found, 2 not found",
    "OVERSIZE FLAG", "oversize_flag=True", "1564672", "1533952", "+30720",
    "fit UNKNOWN", "margin = BOOT_bytes − 1533952", "PIT-AUDIT.md", "pit-parse",
    "MemoryBaseAddress=", "earliest full-pass proof",
    "1-line `Exception at` only = SEC era", "~47-line dump ending ASSERT = DXE era",
    "Stage 3 late flash candidate", "not immediate next flash",
    "flash-gated-on-B1-photo-sequence", "R08→R11→R09",
    "335784", "GENFW_SIZE=335784",
    "mu_basecore-89034cbb", "mu_basecore-8f10084c", FULL_COMMIT, BOARD_SHA,
    "FETCH_ATTEMPT=0", "56034", "6664", "3145728",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
    "L5 FD12 PASS", "boot-cause NONE", "device effect: none",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "CONFIRMED same as v13",
    "Mu-a71-boot12-fd12.img", "Mu-a71-boot-r09rev.img", "Mu-a71-boot10.img",
]
GATE_TOKENS = ["BOOT-SIZE-NOT-FOUND", "Exit: 0 found, 2 not found", "exit 2",
               "OVERSIZE FLAG", "1564672", "1533952", "fit UNKNOWN",
               "MemoryBaseAddress=", "SEC era", "DXE era",
               "Stage 3 late flash candidate", "R08→R11→R09"]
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
        if re.match(r"\| D14-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 2 and all("boot-cause NONE" in l for l in dlines),
        f"{label}: boot-cause NONE on every D14 row ({len(dlines)} rows)")
    req(len(dlines) == 2 and all("device effect: none" in l for l in dlines),
        f"{label}: device effect none on every D14 row")
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    # L5 PASS rule (binding): PASS only with landed FD12BUILD sha+desc quoted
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
    req("LIVE-RESIDUALS-V14: 4" in text, f"{label}: LIVE-RESIDUALS-V14: 4 token")
    s4 = sec(text, "## 4.", "## 5.")
    pos = [s4.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v13" in text, f"{label}: residuals confirm/no-reorder token")
    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14", f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)], f"{label}: DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,
        f"{label}: tree-leaf count statement verbatim")
    dt = [l for l in text.splitlines() if re.match(r"\| DT-\d+ \|", l)]
    try:
        v13dt = [l for l in V13.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v13dt, f"{label}: DT lines verbatim vs HANGSYNTH13 ({len(dt)}=={len(v13dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH13 read ({e})")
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
    for n, sz in [("Mu-a71-boot-r08rev.img", 1564672), ("Mu-a71-boot-r11rev.img", 1564672),
                  ("Mu-a71-boot-r09rev.img", 1564672), ("Mu-a71-boot12-fd12.img", 1564672),
                  ("Mu-a71-boot10.img", 1533952)]:
        p = ROOT / "out" / n
        try:
            actual = p.stat().st_size
        except OSError:
            actual = -1
        req(n in outnames and actual == sz, f"{n} name+size {sz} in out listdir ({actual})")
    try:
        v = os.statvfs(ROOT); df = v.f_bavail * v.f_frsize
    except OSError:
        df = -1
    print(f"snapshot-only: GUIDE37-AUDIT lexists={os.path.lexists(ROOT/'GUIDE37-AUDIT.md')} "
          f"RELEASE12-AUDIT lexists={os.path.lexists(ROOT/'RELEASE12-AUDIT.md')} "
          f"tmp_guide37={os.path.lexists(ROOT/'tmp'/'phase-guide37')} "
          f"tmp_release12={os.path.lexists(ROOT/'tmp'/'phase-release12')} DF_FREE_LIVE={df}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH14-AUDIT.md"
        seeded = text.replace("853c87ce", "853c87cf")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped token 853c87ce -> 853c87cf in {seed} (flipped={flipped})")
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
