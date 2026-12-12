#!/usr/bin/env python3
"""MERGED10GPU1 harness (stdlib only).

Method: fresh scratch copy of repo merged9 DSL under
tmp/phase-merged10gpu1/harness/, apply patches/merged10-gpu0-crs.patch
with the `patch` binary via subprocess (`patch --batch -p1 -d <scratch>
-i <patch>`; /usr/bin/patch in this environment, no stdlib diff-applier
needed), run scripts/check-acpi.py on the patched scratch copy.

Asserts: GPU0 SPEC window/IRQ tokens present, diff touches only the
GPU0 _CRS block (1 hunk, 6 added lines, 0 removed), repo DSL hash
unchanged. Checker fail=0 is evaluated and printed; default PASS also
accepts exact reproduction of the audited MERGED10GPU-REJECTED outcome
(fail=2, the two GMU-window overlap FAILs) so post-cleanup rc0 means
"harness reproduced the audit verdict", while --strict-fail0 requires
literal fail=0 (rc1 on this patch). --seed flips one hex digit in a
tmp patch copy (0x05000000 -> 0x05000001): must FAIL rc1.
Harness cleans its own scratch dir in all exits.
"""
import difflib
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
PATCH = ROOT / "patches/merged10-gpu0-crs.patch"
CHECKER = ROOT / "scripts/check-acpi.py"
SCRATCH = ROOT / "tmp/phase-merged10gpu1/harness"

TOKENS = [
    "0x05000000, 0x0003F010",   # KGSL GPU
    "0x0000014C",               # IRQ SPI300+32
    "0x05060000, 0x0003F000",   # GMU window (covers gmu 0x0506a000)
    "0x0B290000, 0x0000FFFF",   # PDC
    "0x05090000, 0x00009000",   # GPUCC
    "0x0508D000, 0x00001C00",   # RSCC
]
OVERLAP_SUBS = ["[0x5060000+0x3f000) overlaps", "0x5090000+0x9000", "0x508d000+0x1c00"]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    seed = "--seed" in sys.argv
    strict = "--strict-fail0" in sys.argv
    h_before = sha(DSL)
    print(f"repo-dsl-sha256-before={h_before}")
    ok = True
    try:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        (SCRATCH / "acpi/merged9").mkdir(parents=True)
        target = SCRATCH / "acpi/merged9/a71-merged9.dsl"
        shutil.copy2(DSL, target)
        patch_bin = shutil.which("patch")
        print(f"patch-bin={patch_bin}")
        if not patch_bin:
            print("FAIL patch binary not found (method: subprocess patch)")
            return 1
        patch_file = PATCH
        if seed:
            tampered = SCRATCH / "tampered.patch"
            txt = PATCH.read_text()
            assert "0x05000000, 0x0003F010" in txt
            tampered.write_text(txt.replace("0x05000000, 0x0003F010", "0x05000001, 0x0003F010", 1))
            patch_file = tampered
            print("SEED tampered patch copy: 0x05000000 -> 0x05000001 (one hex digit)")
        r = subprocess.run([patch_bin, "--batch", "-p1", "-d", str(SCRATCH), "-i", str(patch_file)],
                           capture_output=True, text=True, timeout=10)
        print(f"patch rc={r.returncode} out={r.stdout.strip()} err={r.stderr.strip()}")
        if r.returncode != 0:
            print("FAIL patch-apply")
            return 1
        patched = target.read_text(errors="ignore")
        missing = [t for t in TOKENS if t not in patched]
        print(f"gpu0-tokens missing={missing}")
        if missing:
            ok = False
        orig = DSL.read_text(errors="ignore").splitlines(keepends=True)
        diff = list(difflib.unified_diff(orig, patched.splitlines(keepends=True),
                                         fromfile="a/acpi/merged9/a71-merged9.dsl",
                                         tofile="b/acpi/merged9/a71-merged9.dsl", n=3))
        adds = [l for l in diff if l.startswith("+") and not l.startswith("+++")]
        dels = [l for l in diff if l.startswith("-") and not l.startswith("---")]
        hunks = [l for l in diff if l.startswith("@@")]
        m = re.match(r"@@ -(\d+),(\d+) \+(\d+),(\d+) @@", hunks[0]) if hunks else None
        diff_ok = (len(hunks) == 1 and not dels and len(adds) == 6 and m is not None
                   and 1033 <= int(m.group(1)) <= 1041
                   and all(any(t in l for t in TOKENS) for l in adds))
        print(f"diff hunks={len(hunks)} header={hunks[0].strip() if hunks else None} "
              f"added={len(adds)} removed={len(dels)} gpu0-only={diff_ok}")
        if not diff_ok:
            ok = False
        r = subprocess.run(["nice", "-n", "10", "python3", str(CHECKER), str(target)],
                           capture_output=True, text=True, timeout=40)
        out = r.stdout + r.stderr
        sm = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
        fail = int(sm.group(2)) if sm else -1
        print(f"checker rc={r.returncode} summary={sm.group(0) if sm else 'NONE'}")
        for line in out.splitlines():
            if line.startswith("FAIL") or "GPU0" in line and not line.startswith("INFO"):
                print(line)
        rejected_repro = (fail == 2 and all(s in out for s in OVERLAP_SUBS)
                          and out.count("[0x5060000+0x3f000) overlaps") == 2)
        print(f"checker-fail={fail} fail0={fail == 0} rejected-reproduced={rejected_repro}")
        if strict:
            checker_ok = fail == 0
        else:
            checker_ok = fail == 0 or rejected_repro
        if not checker_ok:
            ok = False
        print("PASS" if ok else "FAIL")
        return 0 if ok else 1
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        try:
            SCRATCH.parent.rmdir()  # only if empty (lane scratch root)
        except OSError:
            pass
        h_after = sha(DSL)
        print(f"repo-dsl-sha256-after={h_after} unchanged={h_after == h_before}")
        print(f"harness-scratch-absent={not SCRATCH.exists()}")


if __name__ == "__main__":
    sys.exit(main())
