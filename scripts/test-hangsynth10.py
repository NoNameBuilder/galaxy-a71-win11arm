#!/usr/bin/env python3
"""test-hangsynth10.py — stdlib harness for acpi/HANGSYNTH10-AUDIT.md.

Asserts: delta-row count vs token + sequential D10 numbering, old/new
verdict pairs, tokens (readlink target token mu_basecore-89034cbb,
board token e2485a67, HEAD cfb93724... via symlink, FEEDRESTORE7
symlink/board, TMPRM4/DISKGUARD2 reclaim, GENFW3 make tokens, RELEASE7
at-its-snapshot BLOCKED-L2 wording, L1..L5 link tokens, per-row
boot-cause NONE + build effects), residual count + rank order,
tree-leaf count (TREE-LEAVES: 14 + DT-01..DT-14 ==14, DT lines verbatim
vs HANGSYNTH9 §4), live bounded checks (feeds listdir, symlink
lexists/readlink, HEAD via symlink, board sha/size, bin listdir names
incl GenFw + GenFw stat size, wrapper, GenFds sizes, r09rev/r08rev/
r11rev). --seed flips first verdict token in a tmp copy (must FAIL rc1).
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH10-AUDIT.md"
V9 = ROOT / "acpi" / "HANGSYNTH9-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth10"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
LINK = FEEDS / "mu_basecore-8f10084c"
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")

EXPECTED = [
    ("D10-01", "L1 exact-name dir ABSENT", "PRESENT-SYMLINK-L1-CLOSED"),
    ("D10-02", "COMPANION-FIELDS-REQUIRED-PENDING", "BOARD-REVERTED-SCHEMA1"),
    ("D10-03", "R1-R8 PRESENT 347161698B", "CACHE-RECLAIMED-R1-R8"),
    ("D10-04", "GENFW-PRODUCIBLE-SPEC-RECORDED", "GENFW-COMPILED-MAKE-RC0"),
]
FULL_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
BOARD_SHA = "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
READLINK_TOKEN = "mu_basecore-89034cbb"
BOARD_TOKEN = "e2485a67"
TOKENS = [
    READLINK_TOKEN,
    BOARD_TOKEN,
    BOARD_SHA,
    FULL_COMMIT,
    "mu_basecore-8f10084c",
    "FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE",
    "SYMLINK_CREATED=1",
    "FETCH_ATTEMPT=0",
    "PRESENT-SYMLINK-L1-CLOSED",
    "content commit-equal",
    "c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c",
    "schema_version = 2",
    "schema_version = 2 requires [board] soc_source and os_profile",
    "347161698",
    "336274761",
    "BUILD-NEEDED",
    "8671936512",
    "9040936960",
    "369000448",
    "lexists_after=False",
    "GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0",
    "GENFW-COMPILED-MAKE-RC0",
    "MAKE_RC=0",
    "GENFW_SIZE=335784",
    "335784",
    "7f454c46",
    "Finished building BaseTools C Tools with HOST_ARCH=X64",
    "0o100755",
    "BaseTools/Source/C/bin/GenFw",
    "READINESS-CHAIN: BLOCKED-L1",
    "READINESS-CHAIN: BLOCKED-L2",
    "READINESS-CHAIN: BLOCKED-L4",
    "RELEASE7",
    "2026-12-12T01:28:48+02:00",
    "2026-12-12T01:30:09+02:00",
    "GenFw done? YES",
    "MODE-A+symlink-name",
    "mu_basecore-8f10084c/BaseTools",
    "7441920000",
    "13989396480",
    "STOP NEGATIVE",
    "Gate 9",
    "boot-cause NONE expected",
    "L1 exact-name dir PRESENT-SYMLINK",
    "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK",
    "L4 R09 retry ABSENT-build",
    "L5 FD12 ABSENT-pass",
    "FfsInfStatement.py",
    "Section.py",
    "Trying to apply common rule",
    "is not same with file type",
    "56034",
    "6664",
    "43 B",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "ABSENT-build",
    "r09rev still ABSENT-build",
    "B1 completes only after feed restore + R09 retry PASS",
    "OUTCOME R26/SPLITSPEC",
    "no rank change without photo",
    "1564672",
    "words only",
    "chain links in order",
    "SCMDIAG class-(a)",
]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze",
         "Live corruption", "Joint memmap interaction"]
LINKS = ["L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
         "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry ABSENT-build",
         "L5 FD12 ABSENT-pass"]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    pairs = []
    dlines = []
    for line in text.splitlines():
        if re.match(r"\| D10-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4]))
            dlines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)),
            f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}")
        print(f"  expected: {EXPECTED}")
    req(len(dlines) == 4 and all("boot-cause NONE" in l for l in dlines),
        f"{label}: boot-cause NONE on every D10 row ({len(dlines)} rows)")
    req(len(dlines) == 4 and all("build effect" in l for l in dlines),
        f"{label}: build effect on every D10 row")

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")

    sec2 = text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in text else ""
    pos = [sec2.find(x) for x in LINKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos),
        f"{label}: chain L1..L5 order {pos}")

    req("LIVE-RESIDUALS-V10: 4" in text, f"{label}: LIVE-RESIDUALS-V10: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v9" in text, f"{label}: residuals confirm/no-reorder token")

    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14",
        f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)],
        f"{label}: tree-leaf count statement DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text,
        f"{label}: tree-leaf count statement verbatim")
    req("14 leaves unchanged" in text, f"{label}: 14 leaves unchanged token")
    dt = [l for l in text.splitlines() if re.match(r"\| DT-\d+ \|", l)]
    try:
        v9dt = [l for l in V9.read_text().splitlines()
                if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v9dt, f"{label}: DT lines verbatim vs HANGSYNTH9 ({len(dt)}=={len(v9dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH9 read ({e})")
    return fails


def live_check():
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  live: {msg}")
        if not cond:
            fails.append(msg)

    try:
        names = sorted(os.listdir(FEEDS))
    except OSError as e:
        req(False, f"feeds listdir ({e})")
        return fails
    req(names == ["mu_basecore-89034cbb", "mu_basecore-8f10084c"],
        f"feeds listdir 2 names {names}")
    req(os.path.lexists(LINK), "8f10084c lexists")
    req(os.path.islink(LINK), "8f10084c islink")
    rl = os.readlink(LINK) if os.path.islink(LINK) else ""
    req(rl == READLINK_TOKEN, f"readlink == {READLINK_TOKEN} ({rl!r})")
    req(os.path.isdir(LINK), "8f10084c isdir via symlink")
    try:
        head = (LINK / ".git" / "HEAD").read_text().strip()
    except OSError as e:
        head = f"<err {e}>"
    req(head == FULL_COMMIT, f"HEAD via symlink == full commit ({head[:40]}...)")
    try:
        b = BOARD.read_bytes()
        sha = hashlib.sha256(b).hexdigest()
    except OSError as e:
        req(False, f"board read ({e})")
        b, sha = b"", ""
    req(len(b) == 972, f"board size 972 ({len(b)})")
    req(sha == BOARD_SHA, f"board sha token {BOARD_TOKEN} full match ({sha[:8]}...)")
    req(sha[:8] == BOARD_TOKEN, f"board prefix token {BOARD_TOKEN}")
    req(b.count(b"schema_version") == 0, "board schema_version count 0")
    bindir = LINK / "BaseTools/Source/C/bin"
    try:
        binnames = sorted(os.listdir(bindir))
    except OSError as e:
        binnames = []
        req(False, f"bin listdir ({e})")
    req("GenFw" in binnames, f"bin listdir names include GenFw ({binnames})")
    genfw = bindir / "GenFw"
    req(os.path.lexists(genfw), "bin/GenFw lexists via expected path")
    try:
        gsize = genfw.stat().st_size
    except OSError:
        gsize = -1
    req(gsize == 335784, f"GenFw size stat 335784 (GENFW3 token) ({gsize})")
    wrap = LINK / "BaseTools/BinWrappers/PosixLike/GenFw"
    req(wrap.is_file() and wrap.stat().st_size == 43, "wrapper 43 B present")
    for rel, sz in [("BaseTools/Source/Python/GenFds/FfsInfStatement.py", 56034),
                    ("BaseTools/Source/Python/GenFds/Section.py", 6664)]:
        p = LINK / rel
        req(p.is_file() and p.stat().st_size == sz, f"GenFds {rel} size {sz}")
    req(not os.path.lexists(ROOT / "out/Mu-a71-boot-r09rev.img"),
        "r09rev lexists False")
    for img in ["Mu-a71-boot-r08rev.img", "Mu-a71-boot-r11rev.img"]:
        p = ROOT / "out" / img
        req(p.is_file() and p.stat().st_size == 1564672, f"{img} 1564672 B")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH10-AUDIT.md"
        seeded = text.replace("| PRESENT-SYMLINK-L1-CLOSED |",
                              "| PRESENT-SYMLINK-L1-OPEN |", 1)
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped first verdict token in {seed} (flipped={flipped})")
        fails = check(seeded, "seed")
        try:
            seed.unlink()
        except OSError:
            pass
        try:
            TMP.rmdir()
        except OSError:
            pass
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
            return 1
        print("RESULT PASS (seed UNEXPECTED)")
        return 0
    fails = check(text, "audit")
    fails += live_check()
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
