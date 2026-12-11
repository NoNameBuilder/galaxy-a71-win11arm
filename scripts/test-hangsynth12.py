#!/usr/bin/env python3
"""test-hangsynth12.py — stdlib harness for acpi/HANGSYNTH12-AUDIT.md.

Asserts: delta-row count vs token + sequential D12 numbering, old/new
verdict pairs, per-row boot-cause NONE + build effect, tokens (FD sha
36a8fc07..., img sha, desc 87, STOP-v2 absent, BUILD_RC=0, chain
BLOCKED-L5-or-as-found, L1..L5 with L5 IN-FLIGHT-PENDING; an L5 PASS
claim requires landed FD12BUILD-AUDIT.md sha+desc tokens), GUIDE34
D1-D4 + GUIDE35 spec tokens, PIT gate (1564672>1533952, +30720, BOOT
unknown), photo decision words, residual rank order (confirm/no-reorder),
tree 14 verbatim vs HANGSYNTH11, live bounded checks (symlink, board,
GenFw 335784, GenFds sizes, r08/r09/r11 names+sizes in out/).
FD12BUILD state printed snapshot-only, not asserted (build in flight).
--seed flips 36a8fc07 -> 36a8fc08 in a tmp copy (must FAIL rc1).
Run: nice -n 10 python3 scripts/test-hangsynth12.py [--seed]
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH12-AUDIT.md"
V11 = ROOT / "acpi" / "HANGSYNTH11-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth12"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
LINK = FEEDS / "mu_basecore-8f10084c"
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")
FD12BUILD = ROOT / "FD12BUILD-AUDIT.md"

EXPECTED = [
    ("D12-01", "ABSENT-build at v10 / landed-mid-lane PASS at v11", "L4-CLOSED-R09REV-PASS"),
    ("D12-02", "partial at v10 (r08rev/r11rev only, r09rev ABSENT-build) / stocked at v11", "B1-SPLITS-COMPLETE"),
    ("D12-03", "L5 ABSENT-pass, FD12SPEC4 rows 11/16 UNPROVEN at v11", "FD12-CANONICAL-PENDING-IN-FLIGHT"),
    ("D12-04", "diagnostic/flash order conflated + r09rev pending-build wording at v10/v11", "ORDER-FIX-D1-D4-FOLDIN-SPEC"),
]
FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
FULL_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
BOARD_SHA = "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
TOKENS = [
    "READINESS-CHAIN: BLOCKED-L5", "READINESS-CHAIN: BLOCKED-L4", "BLOCKED-L5",
    "36a8fc07", FD_SHA, IMG_SHA, "descriptor count 87 both methods", "desc 87",
    "BUILD PASS rc0", "STOP-v2 absent", "S1/S2/S3 all absent", "BUILD_RC=0",
    "L4-CLOSED-R09REV-PASS", "B1-SPLITS-COMPLETE", "r08/r09/r11",
    "FD12-CANONICAL-PENDING-IN-FLIGHT", "IN-FLIGHT-PENDING",
    "FD12BUILD-AUDIT.md", "sha+desc", "ORDER-FIX-D1-D4-FOLDIN-SPEC",
    "GUIDE34-AUDIT.md", "GUIDE35-AUDIT.md", "D1–D4", "R08→R11→R09",
    "1564672", "1533952", "+30720", "BOOT", "PIT-AUDIT.md", "pit-parse",
    "pending-build", "flashable asset", "335784", "GENFW_SIZE=335784",
    "mu_basecore-89034cbb", "mu_basecore-8f10084c", FULL_COMMIT, BOARD_SHA,
    "FETCH_ATTEMPT=0", "56034", "6664", "3145728",
    "L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
    "L5 FD12 IN-FLIGHT-PENDING", "boot-cause NONE",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2", "CONFIRMED same as v11",
    "STOP NEGATIVE", "Mu-a71-boot12-fd12.img",
    "File Type 'PE32' of File ScmDxe.efi",
]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze",
         "Live corruption", "Joint memmap interaction"]
LINKS = ["L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
         "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
         "L5 FD12 IN-FLIGHT-PENDING"]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    pairs, dlines = [], []
    for line in text.splitlines():
        if re.match(r"\| D12-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4])); dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)), f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}\n  expected: {EXPECTED}")
    req(len(dlines) == 4 and all("boot-cause NONE" in l for l in dlines),
        f"{label}: boot-cause NONE on every D12 row ({len(dlines)} rows)")
    req(len(dlines) == 4 and all("build effect" in l for l in dlines),
        f"{label}: build effect on every D12 row")
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    # BLOCKED-L5-or-as-found + L5 PASS rule (binding)
    if "| L5 FD12 PASS |" in text:
        ok = False
        if FD12BUILD.is_file():
            t = FD12BUILD.read_text(errors="replace")
            ok = bool(re.search(r"\b[0-9a-f]{64}\b", t) and re.search(r"(descriptor|desc)\D{0,20}\d+", t, re.I))
        req(ok, f"{label}: L5 PASS only with FD12BUILD audit sha+desc tokens")
    else:
        req("READINESS-CHAIN: BLOCKED-L5" in text and "L5 FD12 IN-FLIGHT-PENDING" in text,
            f"{label}: BLOCKED-L5 as found (no L5 PASS claim)")
    sec2 = text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in text else ""
    pos = [sec2.find(x) for x in LINKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos), f"{label}: chain L1..L5 order {pos}")
    req("LIVE-RESIDUALS-V12: 4" in text, f"{label}: LIVE-RESIDUALS-V12: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v11" in text, f"{label}: residuals confirm/no-reorder token")
    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14", f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)], f"{label}: DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,
        f"{label}: tree-leaf count statement verbatim")
    dt = [l for l in text.splitlines() if re.match(r"\| DT-\d+ \|", l)]
    try:
        v11dt = [l for l in V11.read_text().splitlines() if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v11dt, f"{label}: DT lines verbatim vs HANGSYNTH11 ({len(dt)}=={len(v11dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH11 read ({e})")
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
    for n in ["Mu-a71-boot-r08rev.img", "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img"]:
        p = ROOT / "out" / n
        req(n in outnames and p.stat().st_size == 1564672, f"{n} name+size 1564672 in out listdir")
    bld = ROOT / "logs" / "phase-fd12build-build.log"
    bsz = bld.stat().st_size if bld.exists() else -1
    print(f"snapshot-only: FD12BUILD-AUDIT lexists={os.path.lexists(FD12BUILD)} "
          f"fd12build-build-log-size={bsz} tmp_fd12build={os.path.lexists(ROOT/'tmp'/'phase-fd12build')} "
          f"fd12img={'Mu-a71-boot12-fd12.img' in outnames}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH12-AUDIT.md"
        seeded = text.replace("36a8fc07", "36a8fc08")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped token 36a8fc07 -> 36a8fc08 in {seed} (flipped={flipped})")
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
