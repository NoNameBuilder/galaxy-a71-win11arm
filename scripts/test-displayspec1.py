#!/usr/bin/env python3
"""DISPLAYSPEC1 harness (STOP-SPEC-GAP branch). Stdlib only.

Asserts: DISPLAY1 G1 spec tokens (do-not-invent + USER-HARDWARE-INFO-NEEDED),
merged9 display state (GPU0 QCOM143A, _DOD {Zero} stub, CRS base/IRQ, no
MDP/DSI/PANEL child), audit gap tokens, NO patch file, live checker on a
scratch copy of merged9 (rc0, SUMMARY pass=74 fail=0 warn=38), repo merged9
hash unchanged, scratch self-cleaned.
--seed flips GAP-DOD-ID in a tmp copy of the audit -> token FAIL rc1 (expected).
Run: nice -n 10 python3 scripts/test-displayspec1.py [--seed]
"""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MERGED9 = ROOT / "acpi" / "merged9" / "a71-merged9.dsl"
AUDIT = ROOT / "DISPLAYSPEC1-AUDIT.md"
DISPLAY1 = ROOT / "DISPLAY1-AUDIT.md"
PATCH = ROOT / "patches" / "merged10-display-child.patch"
SCRATCH = ROOT / "tmp" / "phase-displayspec1"
AUDIT_TOKENS = [
    "DISPLAYSPEC-STOP-SPEC-GAP", "GAP-DOD-ID", "GAP-CHILD-HID",
    "GAP-DXKM-ONDEVICE", "USER-HARDWARE-INFO-NEEDED", "base=merged9",
    "combine-check-needed-with-gpu0-patch", "NOT-APPLIED",
    "SUMMARY pass=74 fail=0 warn=38", "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b",
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def audit_ok(path, label):
    text = path.read_text(errors="ignore")
    missing = [t for t in AUDIT_TOKENS if t not in text]
    print(f"{label} missing_tokens={missing}")
    return not missing


def main():
    seed = "--seed" in sys.argv
    failures = []

    def ok(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond:
            failures.append(msg)

    h0 = sha(MERGED9)
    print(f"merged9_before {MERGED9.stat().st_size} {h0}")
    ok(h0 == "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b",
       "merged9 hash == MERGED9-AUDIT recorded")

    d1 = DISPLAY1.read_text(errors="ignore")
    for tok in ["do **not** invent", "USER-HARDWARE-INFO-NEEDED", "0x24321",
                "valid A71 `_DOD` id", "Panel timings themselves are NOT missing"]:
        ok(tok in d1, f"DISPLAY1 spec token: {tok}")

    m9 = MERGED9.read_text(errors="ignore")
    for tok, label in [('"QCOM143A"', "GPU0 _HID QCOM143A"),
                       ("Name (_DOD, Package (0x01) { Zero })", "_DOD {Zero} stub present"),
                       ("0x0AE00000, 0x00151000", "GPU0 _CRS base+len"),
                       ("{ 0x73 }", "GPU0 IRQ 0x73"),
                       ("Device (MON0)", "MON0 child present")]:
        ok(tok in m9, label)
    for bad in ["Device (MDP0)", "Device (DSI0)", "Device (PANEL)",
                "Device (MDP)", "Device (DSI)"]:
        ok(bad not in m9, f"no invented child {bad}")
    ok("_BCL" not in m9, "no _BCL in merged9 (G4, out of G1 scope)")

    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        dst = SCRATCH / "a71-merged9.dsl"
        shutil.copyfile(MERGED9, dst)
        ok(sha(dst) == h0, "scratch copy hash == repo merged9")
        try:
            r = subprocess.run(
                ["nice", "-n", "10", "python3", "scripts/check-acpi.py", str(dst)],
                cwd=ROOT, capture_output=True, text=True, errors="replace", timeout=10)
            out = r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            ok(False, "checker timeout >10s on scratch copy")
            out = ""
        print(out)
        ok("SUMMARY pass=74 fail=0 warn=38" in out, "checker baseline 74/0/38 on scratch copy")
        ok("RESULT PASS" in out, "checker RESULT PASS")
        ok("_SB.GPU0" in out and "addr-dts" in out, "display-scope checker lines present (GPU0)")

        ok(not PATCH.exists(), "no patch file (STOP-SPEC-GAP: patches/merged10-display-child.patch absent)")
        if seed:
            flipped = SCRATCH / "DISPLAYSPEC1-AUDIT-seed.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace("GAP-DOD-ID", "GAP-DOD-SEEDFLIP"))
            ok(audit_ok(flipped, "seed-flipped audit"), "audit gap tokens (seeded copy, must FAIL)")
        else:
            ok(audit_ok(AUDIT, "audit"), "audit gap tokens present")
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        ok(not SCRATCH.exists(), "scratch absent after cleanup SCRATCH_ABSENT_OK")
        h1 = sha(MERGED9)
        print(f"merged9_after {MERGED9.stat().st_size} {h1}")
        ok(h1 == h0, "repo merged9 hash unchanged before/after")

    print("HARNESS " + ("FAIL" if failures else "PASS"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
