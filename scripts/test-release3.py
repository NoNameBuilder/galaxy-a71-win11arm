#!/usr/bin/env python3
"""test-release3.py — stdlib harness for RELEASE3-AUDIT.md (G1-G7 delta).

Asserts: summary token PASS: 0 BLOCKED: 7 (all occurrences), gate ids
G1..G7 sequential sections, per-gate field labels, owner column
sequence/derived counts (host-only 5, device/photo-dependent 2),
verbatim gate/evidence tokens, sibling snapshot tokens.
--seed flips summary blocked-count token in a tmp copy (must FAIL rc1);
production audit untouched (sha256 before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE3-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release3"

EXPECTED_OWNERS = [
    "device-session",  # G1
    "build-lane",      # G2
    "build-lane",      # G3
    "device-session",  # G4
    "doc-lane",        # G5
    "build-lane",      # G6
    "doc-lane",        # G7
]

TOKENS = [
    "GATE-CRITERIA: 7",
    "PASS: 0 BLOCKED: 7",
    "BLOCKED: 7",
    "d857df486d82f6c7fa3ccec4c6ffbb844a864b5d",
    "v0.1.0-alpha",
    "FEEDTOML-AUDIT.md` sibling | PRESENT",
    "FEEDTOML_VERDICT=A71-ABSENT",
    "FETCH_ATTEMPT=0",
    "410 entries",
    "FEEDWEB3-AUDIT.md` sibling | PRESENT",
    "FEEDWEB3_VERDICT=GENERIC-ONLY",
    "STATUS1-AUDIT.md` sibling | ABSENT at first bounded check",
    "PRESENT at recheck 2026-12-12T01:12:11+02:00",
    "project status synthesis (report only)",
    # G1
    "Device photo text identified: full-screen photo transcribed",
    "Photo file + full transcription report (all visible lines, last line first); class letter recorded",
    "No photo received/transcribed, outcome class unrecorded",
    # G2
    "Fix patch landed in canonical fd-build script",
    "scripts/fd-build-windows11.sh",
    "apply_patch",
    "patches/<fix>.patch` present + canonical script step line (grep token)",
    "No hang-fix patch landed in canonical script; feed absent blocks FD12 path",
    # G3
    "FD12+ built, sha recorded",
    "Build log + `sha256sum` of FD",
    "3145728 B class",
    "out/Mu-a71-boot*.img",
    "No FD12+ FD/img built, no FD12+ sha recorded",
    "Feed restore prerequisite (before any FD12 rebuild)",
    # G4
    "Device boot passes DxeCore on photo",
    "MemoryBaseAddress",
    "Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded",
    "No DxeCore-pass photo with MemoryBaseAddress line",
    # G5
    "TEST-GUIDE.md` and `BISECT-PROTOCOL.md` updated",
    "Edited docs in tree + their harnesses pass (tokens for new sha/order present)",
    "Guides lack FD12+ wording and retain stale absent-AP wording",
    # G6
    "Harness sweep, no-new-fails delta",
    "Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern)",
    "117/187 pass, 70 fail, 198 glob",
    "Gate-time sweep + no-new-fails delta not recorded",
    # G7
    "Stock recovery path documented (STOCKAP snapshot-or-absent)",
    "STOCKAP-AUDIT.md",
    "Documented path in both guides + snapshot state stated",
    "if AP has arrived by gate time, record its size+sha256 instead",
    "Guides unciting + stale absent/old-name; AP size+sha not recorded in guides",
    # summary / tag quote / form token
    "Host-only closable: 5",
    "Device/photo-dependent: 2",
    "FORM-UNSPECIFIED-IN-GATE gates: 0",
    "UNSPECIFIED",
    "`git tag v0.2.0-alpha` at the release-audit commit (lightweight,",
]


def verify(text):
    fails = []

    def chk(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    sm = re.findall(r"PASS: (\d+) BLOCKED: (\d+)", text)
    chk(bool(sm) and all(p == "0" and b == "7" for p, b in sm),
        f"summary tokens all PASS: 0 BLOCKED: 7 (found {sm})")
    chk("BLOCKED: 7" in text, "token 'BLOCKED: 7' present")

    heads = re.findall(r"^### (G\d)$", text, flags=re.M)
    expect_ids = [f"G{i}" for i in range(1, 8)]
    chk(heads == expect_ids, f"gate ids sequential {heads} == {expect_ids}")
    for gid in expect_ids:
        chk(gid in text, f"gate id {gid} in audit")

    sections = re.split(r"^### (G\d)$", text, flags=re.M)
    # re.split with group: [pre, id1, body1, id2, body2, ...]
    bodies = {}
    for i in range(1, len(sections) - 1, 2):
        bodies[sections[i]] = sections[i + 1]
    chk(sorted(bodies) == expect_ids, "all gate sections parsed")
    for gid in expect_ids:
        body = bodies.get(gid, "")
        for label in ("Gate text verbatim:", "Current blocker:",
                      "Exact unblock evidence required:",
                      "Owner lane type:", "Dependency order note:"):
            chk(label in body, f"{gid}: field {label!r} present")
        chk("BLOCKED" in body, f"{gid}: current blocker BLOCKED token")

    owners = re.findall(r"^- Owner lane type: (\S+)$", text, flags=re.M)
    chk(owners == EXPECTED_OWNERS,
        f"owner column {owners} == {EXPECTED_OWNERS}")
    device = owners.count("device-session")
    host = owners.count("build-lane") + owners.count("doc-lane")
    chk(device == 2, f"device/photo-dependent derived count {device} == 2")
    chk(host == 5, f"host-only closable derived count {host} == 5")
    chk(device + host == 7, "owner-derived counts sum to 7")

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
        seeded = text.replace("BLOCKED: 7", "BLOCKED: 6", 1)
        flipped = seeded != text
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE3-AUDIT.md"
        seed.write_text(seeded)
        print(f"seed: flipped BLOCKED count token in {seed}")
        try:
            fails = verify(seed.read_text()) if flipped else [
                "seed flip BLOCKED: 7 -> BLOCKED: 6 did not apply"]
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
