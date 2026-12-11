#!/usr/bin/env python3
"""test-release6.py — stdlib harness for RELEASE6-AUDIT.md (gate delta since RELEASE5).

Asserts: summary count tokens (closed-count token CLOSED-EVIDENCE-PRESENT: 0),
v0.2.0-alpha-absent tag token, CHAIN token as found (READINESS-CHAIN: BLOCKED-L2),
gate rows G1..G7 sequential, per-row delta/verdict counts derived from the table
matching summary tokens, verbatim RELEASE5 evidence tokens,
FEEDHASH/FEEDRESTORE6/FEEDRESTORE7/GENFW2 tokens, L1-L5 chain tokens, plus live
rechecks (feeds listdir + symlink lexists/readlink, board sha, GenFw/GenFds via
expected path, L4/L5 absent, git tag list v0.1.0-alpha only).
--seed flips CHAIN token in a tmp copy (must FAIL rc1); production audit
untouched (sha256 before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE6-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release6"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")

EXPECTED_VERDICTS = {
    "G1": "BLOCKED-SNAPSHOT",
    "G2": "STILL-BLOCKED",
    "G3": "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
    "G4": "BLOCKED-SNAPSHOT",
    "G5": "STILL-BLOCKED",
    "G6": "STILL-BLOCKED",
    "G7": "STILL-BLOCKED",
}

TOKENS = [
    "GATE-CRITERIA: 7",
    "HOST-GATES-CHECKED: 5",
    "CLOSED-EVIDENCE-PRESENT: 0",
    "STILL-BLOCKED: 4",
    "EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1",
    "DEVICE-SNAPSHOT-BLOCKED: 2",
    "PASS: 0 BLOCKED: 7",
    "CHANGED: 0",
    "UNCHANGED: 7",
    "BLOCKER-REFINED: 1",
    "READINESS-CHAIN: BLOCKED-L2",
    "CHAIN-STATE-CHANGED: 1",
    "c8772353a42a45680e0e2192825bd9189b33508e",
    "v0.1.0-alpha",
    "v0.2.0-alpha ABSENT",
    "v0.2.0-alpha-absent",
    "FEEDHASH_VERDICT=HASH-EXPLAINED",
    "mu_basecore-89034cbb",
    "BaseTools/Source/C/bin/GenFw` ABSENT",
    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
    "FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE",
    "FETCH_ATTEMPT=0",
    "c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c",
    "FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE",
    "SYMLINK_CREATED=1",
    "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191",
    "GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED",
    "FEEDRESTORE7-AUDIT.md` sibling | ABSENT at first check",
    "CHAIN-L1-FEED-NAME=PRESENT-SYMLINK",
    "CHAIN-L2-GENFW-BINARY=ABSENT",
    "CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK",
    "CHAIN-L4-R09-RETRY=ABSENT-BUILD",
    "CHAIN-L5-FD12=ABSENT-PASS",
    "lexists=True",
    "islink=True",
    "readlink=mu_basecore-89034cbb",
    "BLOCKED-L1",
    "D9-03",
    "COMPANION-FIELDS-REQUIRED-PENDING",
    # G1
    "Photo file + full transcription report (all visible lines, last line first); class letter recorded",
    "No photo received/transcribed, outcome class unrecorded",
    # G2
    "present + canonical script step line (grep token)",
    "script diff showing the step in the canonical file, not a tmp copy",
    "apply_patch windows-acpi",
    "apply_patch dwc3-host",
    "No hang-fix patch landed in canonical script",
    # G3
    "Build log + `sha256sum` of FD",
    "3145728 B class",
    "out/Mu-a71-boot*.img",
    "historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+",
    "NOT a hang-fix",
    # G4
    "Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded",
    "No DxeCore-pass photo with MemoryBaseAddress line",
    # G5
    "Edited docs in tree + their harnesses pass (tokens for new sha/order present)",
    # G6
    "Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern)",
    "117/187 pass, 70 fail, 198 glob",
    "delta note naming any baseline-vs-new difference",
    "803.2s",
    # G7
    "Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead",
    "STOCKAP-AUDIT.md",
    "5853721210",
    "e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00",
    "_meta_OS13",
    "stock AP is absent",
]


def live_checks(chk):
    exp = FEEDS / "mu_basecore-8f10084c"
    found = FEEDS / "mu_basecore-89034cbb"
    try:
        names = sorted(os.listdir(FEEDS))
    except OSError as e:
        chk(False, f"live feeds listdir ({e})")
        return
    chk("mu_basecore-8f10084c" in names and "mu_basecore-89034cbb" in names,
        f"live feeds listdir contains 8f10084c+89034cbb ({names})")
    chk(os.path.lexists(exp), "live L1 lexists=True")
    chk(exp.is_symlink(), "live L1 islink=True")
    try:
        chk(os.readlink(exp) == "mu_basecore-89034cbb",
            f"live L1 readlink=mu_basecore-89034cbb ({os.readlink(exp)!r})")
    except OSError as e:
        chk(False, f"live L1 readlink ({e})")
    chk(exp.is_dir() and found.is_dir(), "live L1/L3 isdir via expected+found")
    gf = exp / "BaseTools/Source/C/bin/GenFw"
    chk(os.path.lexists(gf) and gf.exists() and gf.stat().st_size == 335784,
        "live L2 GenFw bin PRESENT 335784B via expected")
    wrap = exp / "BaseTools/BinWrappers/PosixLike/GenFw"
    chk(wrap.exists() and wrap.stat().st_size == 43,
        "live L2 wrapper PRESENT 43B via expected")
    ffs = exp / "BaseTools/Source/Python/GenFds/FfsInfStatement.py"
    sec = exp / "BaseTools/Source/Python/GenFds/Section.py"
    chk(ffs.exists() and ffs.stat().st_size == 56034,
        "live L3 FfsInfStatement PRESENT-VIA-SYMLINK 56034B")
    chk(sec.exists() and sec.stat().st_size == 6664,
        "live L3 Section PRESENT-VIA-SYMLINK 6664B")
    chk(not os.path.lexists(ROOT / "out" / "Mu-a71-boot-r09rev.img"),
        "live L4 r09rev ABSENT-BUILD")
    out_names = os.listdir(ROOT / "out") if (ROOT / "out").exists() else []
    chk(not any("fd12" in n.lower() for n in out_names),
        "live L5 no fd12-named out file")
    if BOARD.exists():
        b = BOARD.read_bytes()
        chk(hashlib.sha256(b).hexdigest() ==
            "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
            and len(b) == 972,
            "live board sha e2485a67 size 972 (reverted)")
        chk(b.decode(errors="replace").count("schema_version = 2") == 0,
            "live board schema_version=2 count 0")
    else:
        chk(False, "live board exists")
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "tag", "-l", "v*"],
                           capture_output=True, text=True, timeout=20)
        chk(r.returncode == 0 and r.stdout.strip().splitlines() == ["v0.1.0-alpha"],
            f"live tag list v0.1.0-alpha only ({r.stdout.strip()!r})")
    except Exception as e:
        chk(False, f"live git tag -l ({e})")


def verify(text):
    fails = []

    def chk(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    def count_token(name):
        return re.findall(rf"^{re.escape(name)}: (\d+)$", text, flags=re.M)

    derived = {
        "CLOSED-EVIDENCE-PRESENT": "CLOSED-EVIDENCE-PRESENT",
        "STILL-BLOCKED": "STILL-BLOCKED",
        "EVIDENCE-FORM-UNPRODUCIBLE-HERE": "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
        "DEVICE-SNAPSHOT-BLOCKED": "BLOCKED-SNAPSHOT",
    }
    rows = re.findall(
        r"^\| (G\d) \|.*\| (UNCHANGED|CHANGED) \|.*\| ([A-Z][A-Z-]+) \|$",
        text, flags=re.M)
    ids = [r[0] for r in rows]
    expect_ids = [f"G{i}" for i in range(1, 8)]
    chk(ids == expect_ids, f"gate rows sequential {ids} == {expect_ids}")
    verdicts = {g: v for g, _, v in rows}
    chk(verdicts == EXPECTED_VERDICTS,
        f"per-gate verdicts {verdicts} == {EXPECTED_VERDICTS}")
    deltas = {g: d for g, d, _ in rows}
    chk(all(d == "UNCHANGED" for d in deltas.values()),
        f"per-gate deltas all UNCHANGED {deltas}")
    for name, verdict in derived.items():
        n = sum(1 for v in verdicts.values() if v == verdict)
        found = count_token(name)
        chk(bool(found) and all(x == str(n) for x in found),
            f"summary token {name}: derived {n} == tokens {found}")
    chk(count_token("GATE-CRITERIA") == ["7"], "GATE-CRITERIA: 7 token")
    chk(count_token("HOST-GATES-CHECKED") == ["5"], "HOST-GATES-CHECKED: 5 token")
    n_changed = sum(1 for d in deltas.values() if d == "CHANGED")
    n_unchanged = sum(1 for d in deltas.values() if d == "UNCHANGED")
    chk(count_token("CHANGED") == [str(n_changed)],
        f"CHANGED token derived {n_changed} == {count_token('CHANGED')}")
    chk(count_token("UNCHANGED") == [str(n_unchanged)],
        f"UNCHANGED token derived {n_unchanged} == {count_token('UNCHANGED')}")
    chk(re.findall(r"^READINESS-CHAIN: BLOCKED-L2$", text, flags=re.M) ==
        ["READINESS-CHAIN: BLOCKED-L2"],
        "CHAIN token summary line READINESS-CHAIN: BLOCKED-L2 exactly once")
    chk(not re.findall(r"^READINESS-CHAIN: BLOCKED-L1$", text, flags=re.M),
        "no summary line READINESS-CHAIN: BLOCKED-L1")
    sm = re.findall(r"PASS: (\d+) BLOCKED: (\d+)", text)
    chk(bool(sm) and all(p == "0" and b == "7" for p, b in sm),
        f"summary tokens all PASS: 0 BLOCKED: 7 (found {sm})")
    for tok in TOKENS:
        chk(tok in text, f"token {tok[:70]!r} present")
    live_checks(chk)
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seeded = text.replace("READINESS-CHAIN: BLOCKED-L2",
                              "READINESS-CHAIN: BLOCKED-L1", 1)
        flipped = seeded != text
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE6-AUDIT.md"
        seed.write_text(seeded)
        print(f"seed: flipped CHAIN token in {seed}")
        try:
            fails = verify(seed.read_text()) if flipped else [
                "seed flip READINESS-CHAIN: BLOCKED-L2 -> BLOCKED-L1 did not apply"]
            after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if after != before:
                fails.append("production audit changed during seed")
            if fails:
                print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
                return 1
            print("RESULT PASS (seed UNEXPECTED)")
            return 0
        finally:
            seed.unlink(missing_ok=True)
            try:
                TMP.rmdir()
            except OSError:
                pass
    fails = verify(text)
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
