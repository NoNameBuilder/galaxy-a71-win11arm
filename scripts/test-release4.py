#!/usr/bin/env python3
"""test-release4.py — stdlib harness for RELEASE4-AUDIT.md (host gates recheck).

Asserts: summary count tokens (closed-count token CLOSED-EVIDENCE-PRESENT: 0,
v0.2.0-alpha-absent tag token), gate rows G1..G7 sequential in the table,
per-row verdict counts derived from the table matching summary tokens,
verbatim RELEASE3 evidence tokens, sibling snapshot tokens.
--seed flips closed-count token in a tmp copy (must FAIL rc1);
production audit untouched (sha256 before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE4-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release4"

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
    "6e7197fe97d22d2fd2017609345b3bae710f7e97",
    "v0.1.0-alpha",
    "v0.2.0-alpha ABSENT",
    "v0.2.0-alpha-absent",
    "FEEDRESTORE4_VERDICT=PIN-MISMATCH",
    "FETCH_RC=0",
    "CLONE_RC=0",
    "mu_basecore-89034cbb",
    "mu_basecore-8f10084c` ABSENT",
    "d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f",
    # G1
    "Photo file + full transcription report (all visible lines, last line first); class letter recorded",
    "No photo received/transcribed, outcome class unrecorded",
    # G2
    "patches/<fix>.patch` present + canonical script step line (grep token)",
    "script diff showing the step in the canonical file, not a tmp copy",
    "scripts/fd-build-windows11.sh",
    "apply_patch windows-acpi",
    "apply_patch dwc3-host",
    "No hang-fix patch landed in canonical script; feed absent blocks FD12 path",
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


def verify(text):
    fails = []

    def chk(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    def count_token(name):
        m = re.findall(rf"^{re.escape(name)}: (\d+)$", text, flags=re.M)
        return m

    derived = {
        "CLOSED-EVIDENCE-PRESENT": "CLOSED-EVIDENCE-PRESENT",
        "STILL-BLOCKED": "STILL-BLOCKED",
        "EVIDENCE-FORM-UNPRODUCIBLE-HERE": "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
        "DEVICE-SNAPSHOT-BLOCKED": "BLOCKED-SNAPSHOT",
    }
    rows = re.findall(r"^\| (G\d) \|.*\| ([A-Z][A-Z-]+) \|$", text, flags=re.M)
    ids = [r[0] for r in rows]
    expect_ids = [f"G{i}" for i in range(1, 8)]
    chk(ids == expect_ids, f"gate rows sequential {ids} == {expect_ids}")
    verdicts = {g: v for g, v in rows}
    chk(verdicts == EXPECTED_VERDICTS,
        f"per-gate verdicts {verdicts} == {EXPECTED_VERDICTS}")
    for name, verdict in derived.items():
        n = sum(1 for v in verdicts.values() if v == verdict)
        found = count_token(name)
        chk(bool(found) and all(x == str(n) for x in found),
            f"summary token {name}: derived {n} == tokens {found}")
    chk(count_token("GATE-CRITERIA") == ["7"], "GATE-CRITERIA: 7 token")
    chk(count_token("HOST-GATES-CHECKED") == ["5"], "HOST-GATES-CHECKED: 5 token")
    sm = re.findall(r"PASS: (\d+) BLOCKED: (\d+)", text)
    chk(bool(sm) and all(p == "0" and b == "7" for p, b in sm),
        f"summary tokens all PASS: 0 BLOCKED: 7 (found {sm})")
    for tok in TOKENS:
        chk(tok in text, f"token {tok[:70]!r} present")
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seeded = text.replace("CLOSED-EVIDENCE-PRESENT: 0",
                              "CLOSED-EVIDENCE-PRESENT: 1", 1)
        flipped = seeded != text
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE4-AUDIT.md"
        seed.write_text(seeded)
        print(f"seed: flipped closed-count token in {seed}")
        try:
            fails = verify(seed.read_text()) if flipped else [
                "seed flip CLOSED-EVIDENCE-PRESENT: 0 -> 1 did not apply"]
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
