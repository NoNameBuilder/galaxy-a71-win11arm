#!/usr/bin/env python3
"""test-hangsynth13.py — stdlib harness for acpi/HANGSYNTH13-AUDIT.md.

Asserts: delta-row count vs token + sequential D13 numbering, old/new
verdict pairs, per-row boot-cause NONE + build effect, tokens (10cd638f...,
36a8fc07..., FD12 FD sha 853c87ce..., fd12 img sha 5b82dc20..., desc 87/89,
07 APPLY, STOP-v2 absent, chain PASS-L5-as-found + was BLOCKED-L5, L1..L5
with L5 PASS; an L5 PASS claim requires landed FD12BUILD-AUDIT.md
sha+desc tokens quoted here — img-alone never suffices), GUIDE36 tokens,
disk tokens, PIT gate, post-FD12 branch words, residual rank order
(confirm/no-reorder vs v12), tree 14 verbatim vs HANGSYNTH12, live bounded
checks (symlink, board, GenFw 335784, GenFds sizes, r08/r09/r11/boot12-fd12
names+sizes in out/). DF printed snapshot-only.
--seed flips 10cd638f -> 10cd638e in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth13.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH13-AUDIT.md"
V12 = ROOT / "acpi" / "HANGSYNTH12-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth13"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
LINK = FEEDS / "mu_basecore-8f10084c"
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D13-01", "FD12-CANONICAL-PENDING-IN-FLIGHT at v12 (audit ABSENT, no fd12 img in `out/` listdir) / RELEASE11 L5 PRESENT-UNVERIFIED at its inventory", "FD12BUILD-PASS-L5-CLOSED"),
    ("D13-02", "ORDER-FIX-D1-D4-FOLDIN-SPEC at v12 (GUIDE35 spec-only, living docs still pending-build wording)", "GUIDE36-FOLDIN-APPLIED"),
    ("D13-03", "— arrived since v12 (no disk row at v12; ASSETS7/RELEASE11/FD12BUILD-B1 snapshots since)", "DISK-GATE-PASS-SOURCED"),
]
R09_FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
R09_IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
FD12_FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
FD12_IMG_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
FULL_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
BOARD_SHA = "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
TOKENS = [
    "READINESS-CHAIN: PASS-L5", "READINESS-CHAIN: BLOCKED-L5", "PASS-L5",
    "10cd638f", R09_IMG_SHA, "36a8fc07", R09_FD_SHA,
    "853c87ce", FD12_FD_SHA, "5b82dc20", FD12_IMG_SHA,
    "descriptor count 89 both methods", "desc 89", "descriptor count 87 both methods", "desc 87",
    "BUILD PASS rc0", "STOP-v2 absent", "S1/S2/S3 all absent",
    "FD12BUILD-PASS-L5-CLOSED", "GUIDE36-FOLDIN-APPLIED", "DISK-GATE-PASS-SOURCED",
    "FD12BUILD-AUDIT.md", "sha+desc", "img-alone ≠ PASS", "PRESENT-UNVERIFIED",
    "207 memmap-fwregions APPLY", "R09-applied", "DXE Heap Upper", "WLAN",
    "GUIDE36-AUDIT.md", "GUIDE35", "GUIDE34", "DRIFT-SKIP: none", "O1 O2 O4 O5 O6 O7 B1 T1 P1",
    "PHOTO-INTAKE.md:48", "R08→R11→R09",
    "DF_FREE 7927463936", "7441920000", "485543936", "8616783872", "7946612736",
    "934130335", "boot12-fd12-absent", "landed-by-rerun",
    "1564672", "1533952", "+30720", "BOOT", "PIT-AUDIT.md", "pit-parse", "OVERSIZE FLAG",
    "FAIL → STOP token class", "STOP NEGATIVE", "device flash",
    "335784", "GENFW_SIZE=335784",
    "mu_basecore-89034cbb", "mu_basecore-8f10084c", FULL_COMMIT, BOARD_SHA,
    "FETCH_ATTEMPT=0", "56034", "6664", "3145728",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
    "L5 FD12 PASS", "boot-cause NONE",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "CONFIRMED same as v12",
    "Mu-a71-boot12-fd12.img", "Mu-a71-boot-r09rev.img",
    "File Type 'PE32' of File ScmDxe.efi",
    "RELEASE11-AUDIT.md", "ASSETS7-AUDIT.md", "CHAIN-L5-FD12=PRESENT-UNVERIFIED",
]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze",
         "Live corruption", "Joint memmap interaction"]
LINKS = ["L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
         "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
         "L5 FD12 PASS"]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    pairs, dlines = [], []
    for line in text.splitlines():
        if re.match(r"\| D13-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 3 and all("boot-cause NONE" in l for l in dlines),
        f"{label}: boot-cause NONE on every D13 row ({len(dlines)} rows)")
    req(len(dlines) == 3 and all("build effect" in l for l in dlines),
        f"{label}: build effect on every D13 row")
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
    sec2 = text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in text else ""
    pos = [sec2.find(x) for x in LINKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos), f"{label}: chain L1..L5 order {pos}")
    req("LIVE-RESIDUALS-V13: 4" in text, f"{label}: LIVE-RESIDUALS-V13: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v12" in text, f"{label}: residuals confirm/no-reorder token")
    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14", f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)], f"{label}: DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,
        f"{label}: tree-leaf count statement verbatim")
    dt = [l for l in text.splitlines() if re.match(r"\| DT-\d+ \|", l)]
    try:
        v12dt = [l for l in V12.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v12dt, f"{label}: DT lines verbatim vs HANGSYNTH12 ({len(dt)}=={len(v12dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH12 read ({e})")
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
    for n in ["Mu-a71-boot-r08rev.img", "Mu-a71-boot-r09rev.img",
              "Mu-a71-boot-r11rev.img", "Mu-a71-boot12-fd12.img"]:
        p = ROOT / "out" / n
        req(n in outnames and p.stat().st_size == 1564672, f"{n} name+size 1564672 in out listdir")
    bld = ROOT / "logs" / "phase-fd12build-build.log"
    bsz = bld.stat().st_size if bld.exists() else -1
    try:
        v = os.statvfs(ROOT); df = v.f_bavail * v.f_frsize
    except OSError:
        df = -1
    print(f"snapshot-only: FD12BUILD-AUDIT lexists={os.path.lexists(FD12BUILD)} "
          f"fd12build-build-log-size={bsz} tmp_fd12build={os.path.lexists(ROOT/'tmp'/'phase-fd12build')} "
          f"DF_FREE_LIVE={df} gate=7441920000")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH13-AUDIT.md"
        seeded = text.replace("10cd638f", "10cd638e")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped token 10cd638f -> 10cd638e in {seed} (flipped={flipped})")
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
