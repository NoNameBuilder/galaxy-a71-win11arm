#!/usr/bin/env python3
"""test-release8.py — stdlib harness for RELEASE8-AUDIT.md (gate delta since RELEASE7).

Asserts: summary count tokens (closed-count token CLOSED-EVIDENCE-PRESENT: 0),
v0.2.0-alpha-absent tag token, CHAIN token as found (READINESS-CHAIN: BLOCKED-L4),
gate rows G1..G7 sequential, per-row delta/verdict counts derived from the table
matching summary tokens, verbatim RELEASE7 evidence tokens,
GENFW3/STATUS6/R09FD4-snapshot tokens, L1-L5 chain tokens
(335784 token, L4 token as found), plus live rechecks (feeds listdir count 2 +
symlink lexists/readlink, HEAD via expected, board sha, GenFw/GenFds via
expected path, L4 r09rev present in out/ listdir (live 1564672B sha
10cd638f per R09FD4-AUDIT.md; audit snapshot ABSENT-BUILD token unchanged),
L5 absent, git tag list).
--seed flips L4 token in a tmp copy (must FAIL rc1); production audit
untouched (sha256 before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE8-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release8"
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
    "BLOCKER-REFINED: 0",
    "READINESS-CHAIN: BLOCKED-L4",
    "CHAIN-STATE-CHANGED: 0",
    "4d903151c80664a52c03a27ea4cd289f67d14fad",
    "v0.1.0-alpha",
    "v0.2.0-alpha ABSENT",
    "v0.2.0-alpha-absent",
    # feed / board (L1)
    "readlink=mu_basecore-89034cbb",
    "['mu_basecore-89034cbb', 'mu_basecore-8f10084c']",
    "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191",
    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
    "lexists=True",
    "islink=True",
    # GENFW3 sibling (now PRESENT; 335784 token)
    "GENFW3-AUDIT.md` sibling | PRESENT at inventory snapshot",
    "GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0",
    "MAKE_RC=0",
    "GENFW_SIZE=335784",
    "335784",
    "7f454c46",
    "Finished building BaseTools C Tools with HOST_ARCH=X64",
    "eeda65d8ec6396a04e6a6f1c8f59003e3b9a6ca52226e45ed69b5b4e46dff958",
    "2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd",
    # STATUS6 sibling snapshot-or-absent
    "STATUS6-AUDIT.md` sibling | PRESENT at inventory snapshot",
    "CLAIMS: 12",
    # R09FD4 sibling snapshot-or-absent (live tokens state only)
    "R09FD4-AUDIT.md` sibling | ABSENT at inventory snapshot",
    "build in flight/heavy",
    "out/Mu-a71-boot-r09rev.img",
    "lexists=False",
    # DISKGUARD2 volatile margin (snapshot-only)
    "7441920000",
    "DF_FREE 9009967104",
    # chain L1-L5, L2 335784 token + L4 token as found
    "CHAIN-L1-FEED-NAME=PRESENT-SYMLINK",
    "CHAIN-L2-GENFW-BINARY=PRESENT",
    "CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK",
    "CHAIN-L4-R09-RETRY=ABSENT-BUILD",
    "CHAIN-L5-FD12=ABSENT-PASS",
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
    "G3 stays blocked until R09 PASS",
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


def head_via(p):
    h = (p / ".git" / "HEAD").read_text(errors="replace").strip()
    if h.startswith("ref:"):
        return (p / ".git" / h[4:].strip()).read_text(errors="replace").strip()
    return h


def live_checks(chk):
    exp = FEEDS / "mu_basecore-8f10084c"
    found = FEEDS / "mu_basecore-89034cbb"
    try:
        names = sorted(os.listdir(FEEDS))
    except OSError as e:
        chk(False, f"live feeds listdir ({e})")
        return
    chk(names == ["mu_basecore-89034cbb", "mu_basecore-8f10084c"],
        f"live feeds listdir count 2 mu+symlink only ({names})")
    chk(os.path.lexists(exp), "live L1 lexists=True")
    chk(exp.is_symlink(), "live L1 islink=True")
    try:
        chk(os.readlink(exp) == "mu_basecore-89034cbb",
            f"live L1 readlink=mu_basecore-89034cbb ({os.readlink(exp)!r})")
    except OSError as e:
        chk(False, f"live L1 readlink ({e})")
    chk(exp.is_dir() and found.is_dir(), "live L1 resolves isdir via expected+found")
    try:
        chk(head_via(exp) == "cfb93724a06ff86ff5ba971413368a7809ee42a5",
            f"live L1 HEAD via expected ({head_via(exp)!r})")
    except Exception as e:
        chk(False, f"live L1 HEAD via expected ({e})")
    binp = exp / "BaseTools/Source/C/bin"
    try:
        bin_names = sorted(os.listdir(binp)) if binp.is_dir() else None
    except OSError as e:
        bin_names = f"ERR {e}"
    print(f"info live L2 bin listdir via expected: {bin_names!r}")
    gf = binp / "GenFw"
    live_gf_ok = os.path.lexists(gf) and gf.exists() and gf.stat().st_size == 335784
    chk(live_gf_ok, "live L2 GenFw bin PRESENT 335784B via expected (token as found)")
    if live_gf_ok:
        st = gf.stat()
        chk(bool(st.st_mode & 0o111), "live L2 GenFw exec bit set")
        try:
            magic = gf.read_bytes()[:4]
            chk(magic == b"\x7fELF" and magic.hex() == "7f454c46",
                f"live L2 GenFw ELF magic 7f454c46 ({magic.hex()!r})")
        except Exception as e:
            chk(False, f"live L2 GenFw magic ({e})")
    chk(isinstance(bin_names, list) and "GenFw" in bin_names,
        f"live L2 bin listdir contains GenFw ({bin_names!r})")
    wrap = exp / "BaseTools/BinWrappers/PosixLike/GenFw"
    chk(wrap.exists() and wrap.stat().st_size == 43,
        "live L2 wrapper PRESENT 43B via expected")
    ffs = exp / "BaseTools/Source/Python/GenFds/FfsInfStatement.py"
    sec = exp / "BaseTools/Source/Python/GenFds/Section.py"
    chk(ffs.exists() and ffs.stat().st_size == 56034,
        "live L3 FfsInfStatement PRESENT-VIA-SYMLINK 56034B via expected")
    chk(sec.exists() and sec.stat().st_size == 6664,
        "live L3 Section PRESENT-VIA-SYMLINK 6664B via expected")
    out_names = os.listdir(ROOT / "out") if (ROOT / "out").exists() else []
    print(f"info live out listdir r09-named: {[n for n in out_names if 'r09' in n.lower()]!r}")
    r09 = ROOT / "out" / "Mu-a71-boot-r09rev.img"
    chk(r09.exists() and r09.stat().st_size == 1564672
        and hashlib.sha256(r09.read_bytes()).hexdigest()
        == "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
        "live L4 r09rev PRESENT 1564672B sha 10cd638f (R09FD4-AUDIT.md live token)")
    chk(any("r09" in n.lower() for n in out_names),
        "live L4 r09-named out file in listdir")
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
        u = shutil.disk_usage(ROOT)
        print(f"info DF_FREE_LIVE {u.free} margin_vs_7441920000 {u.free - 7441920000} (volatile, printed not asserted)")
    except Exception as e:
        print(f"info DF_FREE_LIVE ERR {e} (volatile, printed not asserted)")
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
        seeded = text.replace("CHAIN-L4-R09-RETRY=ABSENT-BUILD",
                              "CHAIN-L4-R09-RETRY=PRESENT-BUILD")
        flipped = seeded != text
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE8-AUDIT.md"
        seed.write_text(seeded)
        print(f"seed: flipped L4 token in {seed}")
        try:
            fails = verify(seed.read_text()) if flipped else [
                "seed flip CHAIN-L4-R09-RETRY=ABSENT-BUILD -> =PRESENT-BUILD did not apply"]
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
