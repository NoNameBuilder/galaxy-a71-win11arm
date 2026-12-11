#!/usr/bin/env python3
"""test-hangsynth11.py — stdlib harness for acpi/HANGSYNTH11-AUDIT.md.

Asserts: delta-row count vs token + sequential D11 numbering, old/new
verdict pairs, tokens (READINESS-CHAIN: BLOCKED-L5 as found,
GENFW_SIZE=335784 / 335784, FD12SPEC4 reconciliation tokens,
FD12SPEC3 S1/S2/S3 exact substrings + STOP NEGATIVE, R09 PASS-rule
FD sha + desc87 tokens, R26/GUIDE33 fold tokens, disk margin tokens,
RELEASE8 carried counts, L1..L5 link tokens, per-row boot-cause NONE
+ build effects), residual count + rank order, tree-leaf count
(TREE-LEAVES: 14 + DT-01..DT-14 ==14, DT lines verbatim vs
HANGSYNTH10 §4), live bounded checks (feeds listdir, symlink
lexists/readlink, HEAD via symlink, board sha/size, bin listdir names
incl GenFw + GenFw stat size, GenFds sizes, r08rev/r11rev names in
out listdir; R09FD4/r09rev/df PRINTED snapshot-only, not asserted —
heavy build in flight). --seed flips 335784 -> 335785 in a tmp copy
(must FAIL rc1).
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH11-AUDIT.md"
V10 = ROOT / "acpi" / "HANGSYNTH10-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth11"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
LINK = FEEDS / "mu_basecore-8f10084c"
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")

EXPECTED = [
    ("D11-01", "r09rev ABSENT-build", "BUILD-PASS-RC0"),
    ("D11-02", "FD12SPEC3-carried-only", "FD12SPEC4-RECONCILED-17"),
    ("D11-03", "9005957120 STATUS7-final", "LIVE-8846712832-MARGIN-1404792832"),
]
FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
FULL_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
BOARD_SHA = "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
READLINK_TOKEN = "mu_basecore-89034cbb"
BOARD_TOKEN = "e2485a67"
TOKENS = [
    "READINESS-CHAIN: BLOCKED-L5",
    "READINESS-CHAIN: BLOCKED-L4",
    "BLOCKED-L4",
    FD_SHA,
    IMG_SHA,
    "descriptor count 87 both methods",
    "BUILD PASS rc0",
    "S1/S2/S3 all absent",
    "fold R26 sha/size",
    "FIRED",
    "2026-12-12T01:36:17+02:00",
    "335784",
    "GENFW_SIZE=335784",
    "GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0",
    "MAKE_RC=0",
    "7f454c46",
    "mu_basecore-89034cbb",
    "mu_basecore-8f10084c",
    FULL_COMMIT,
    BOARD_SHA,
    BOARD_TOKEN,
    "FETCH_ATTEMPT=0",
    "TOKENS-RECONCILED: 17",
    "FD12SPEC4-RECONCILED-17",
    "YES-SYMLINK",
    "NAME-ONLY",
    "CONDITIONAL",
    "UNPROVEN",
    "UNAFFECTED",
    "SR2",
    "canonical-root",
    "FEED_GENFDS_FFS_OK",
    "B1 symlink-identity",
    "File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF",
    "Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf",
    "Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf",
    "STOP NEGATIVE",
    "VERDICT-A-IN-TREE-GENFDS",
    "FD sha + desc87",
    "desc87",
    "IN-FLIGHT",
    "R09FD4-AUDIT.md",
    "97978",
    "R26",
    "GUIDE33",
    "PASS branch",
    "FAIL-STOP branch",
    "7975952384",
    "534032384",
    "8846712832",
    "1404792832",
    "9005957120",
    "1564037120",
    "8143691776",
    "7441920000",
    "PASS: 0 BLOCKED: 7",
    "CHANGED: 0",
    "UNCHANGED: 7",
    "2026-12-12T01:34:59+02:00",
    "2026-12-12T01:34:45+02:00",
    "boot-cause NONE expected",
    "L1 exact-name dir PRESENT-SYMLINK",
    "L2 GenFw binary PRESENT",
    "L3 feed GenFds PRESENT-VIA-SYMLINK",
    "L4 R09 retry PASS",
    "L5 FD12 ABSENT-pass",
    "FfsInfStatement.py",
    "Section.py",
    "Trying to apply common rule",
    "is not same with file type",
    "56034",
    "6664",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "3145728",
    "**89**",
    "out/Mu-a71-boot12-fd12.img",
    "1564672",
    "words only",
    "SCMDIAG class-(a)",
]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze",
         "Live corruption", "Joint memmap interaction"]
LINKS = ["L1 exact-name dir PRESENT-SYMLINK", "L2 GenFw binary PRESENT",
         "L3 feed GenFds PRESENT-VIA-SYMLINK", "L4 R09 retry PASS",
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
        if re.match(r"\| D11-\d+ \|", line):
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
    req(len(dlines) == 3 and all("boot-cause NONE" in l for l in dlines),
        f"{label}: boot-cause NONE on every D11 row ({len(dlines)} rows)")
    req(len(dlines) == 3 and all("build effect" in l for l in dlines),
        f"{label}: build effect on every D11 row")

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")

    sec2 = text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in text else ""
    pos = [sec2.find(x) for x in LINKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos),
        f"{label}: chain L1..L5 order {pos}")

    req("LIVE-RESIDUALS-V11: 4" in text, f"{label}: LIVE-RESIDUALS-V11: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v10" in text, f"{label}: residuals confirm/no-reorder token")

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
        v10dt = [l for l in V10.read_text().splitlines()
                 if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v10dt, f"{label}: DT lines verbatim vs HANGSYNTH10 ({len(dt)}=={len(v10dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH10 read ({e})")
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
    for rel, sz in [("BaseTools/Source/Python/GenFds/FfsInfStatement.py", 56034),
                    ("BaseTools/Source/Python/GenFds/Section.py", 6664)]:
        p = LINK / rel
        req(p.is_file() and p.stat().st_size == sz, f"GenFds {rel} size {sz}")
    # Heavy sibling build in flight: state printed only, never asserted.
    try:
        outnames = sorted(os.listdir(ROOT / "out"))
    except OSError as e:
        outnames = []
        print(f"snapshot-only: out listdir err {e}")
    print(f"snapshot-only: R09FD4-AUDIT lexists={os.path.lexists(ROOT / 'R09FD4-AUDIT.md')} "
          f"r09rev-named={[n for n in outnames if 'r09' in n.lower()]}")
    req("Mu-a71-boot-r08rev.img" in outnames, "r08rev name in out listdir (names only)")
    req("Mu-a71-boot-r11rev.img" in outnames, "r11rev name in out listdir (names only)")
    try:
        v = os.statvfs(ROOT)
        free = v.f_bavail * v.f_frsize
        print(f"snapshot-only: DF_FREE {free} margin_vs_7441920000 {free - 7441920000}")
    except OSError as e:
        print(f"snapshot-only: df err {e}")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH11-AUDIT.md"
        seeded = text.replace("335784", "335785")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped token 335784 -> 335785 in {seed} (flipped={flipped})")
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
