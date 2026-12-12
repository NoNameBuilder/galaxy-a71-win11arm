#!/usr/bin/env python3
"""ACCFIX1 harness: audit tokens + patch applies clean to scratch + checker rc0 on patched copy.
Stdlib only. Checker internally runs iasl if installed (same as checker-before log); no direct iasl here.
Seed: --seed flips FIXED_DISCREPANCIES token in a tmp copy -> FAIL rc1.
Scratch: tmp/phase-accfix1/ only, self-cleaned."""
import pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ACCFIX1-AUDIT.md"
PATCH = ROOT / "patches" / "merged8-fixes.patch"
DSL = ROOT / "acpi" / "merged8" / "a71-merged8.dsl"
CHECKER = ROOT / "scripts" / "check-acpi.py"
SCRATCH = ROOT / "tmp" / "phase-accfix1"
WORK = SCRATCH / "harness-tree"
TOKENS = [
    "FIXED_DISCREPANCIES 3",
    "pass=74 fail=0 warn=45",
    "pass=74 fail=0 warn=38",
    "16357",
    "16327",
    "76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b",
    "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
    "4ad0b0854ee54999d592e3ee5471dfb8af6059220fbc60e374a47e619b61872f",
    "D1 LLC",
    "D2 BAME",
    "D3 QWLN",
]
DELETIONS = [
    "-                    Memory32Fixed (ReadWrite, 0x0C250000, 0x00000010)",
    "-                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x000000C7 }",
    "-                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x00000266 }",
]
REMOVED = ["0x0C250000, 0x00000010", "{ 0x000000C7 }", "{ 0x00000266 }"]

def cleanup_scratch():
    shutil.rmtree(WORK, ignore_errors=True)
    try:
        SCRATCH.rmdir()
    except OSError:
        pass

def check_tokens(text, label):
    missing = [t for t in TOKENS if t not in text]
    if missing:
        print(f"FAIL {label} missing tokens: {missing}")
        return False
    print(f"PASS tokens {label} ({len(TOKENS)} tokens)")
    return True

def main():
    seed = "--seed" in sys.argv[1:]
    audit_text = AUDIT.read_text(errors="ignore")
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        try:
            seed_path.write_text(audit_text.replace("FIXED_DISCREPANCIES 3", "FIXED_DISCREPANCIES 4"))
            ok = check_tokens(seed_path.read_text(errors="ignore"), "seed-audit")
            if ok:
                print("FAIL seed unexpectedly passed")
                return 0
            print("SEED_FAIL_OK expected rc1")
            return 1
        finally:
            seed_path.unlink(missing_ok=True)
            cleanup_scratch()

    if not check_tokens(audit_text, "ACCFIX1-AUDIT.md"):
        return 1
    if not PATCH.exists() or PATCH.stat().st_size == 0:
        print("FAIL patch missing/empty patches/merged8-fixes.patch")
        return 1
    patch_text = PATCH.read_text(errors="ignore")
    miss = [d for d in DELETIONS if d not in patch_text]
    if miss:
        print(f"FAIL patch deletion lines missing: {miss}")
        return 1
    print(f"PASS patch deletions ({len(DELETIONS)} hunks, {PATCH.stat().st_size}B)")

    # Apply patch clean to scratch copy.
    (WORK / "acpi" / "merged8").mkdir(parents=True, exist_ok=True)
    shutil.copy(DSL, WORK / "acpi" / "merged8" / "a71-merged8.dsl")
    try:
        r = subprocess.run(["patch", "-p1", "-d", str(WORK), "-i", str(PATCH)],
                           capture_output=True, text=True, timeout=30)
        print("patch rc", r.returncode, (r.stdout + r.stderr).strip().replace("\n", " ")[:200])
        if r.returncode != 0:
            print("FAIL patch apply rc!=0")
            return 1
        patched = WORK / "acpi" / "merged8" / "a71-merged8.dsl"
        text = patched.read_text(errors="ignore")
        present = [t for t in REMOVED if t in text]
        if present:
            print(f"FAIL patched copy still contains: {present}")
            return 1
        print("PASS patched copy resources absent")

        r = subprocess.run(["nice", "-n", "10", sys.executable, str(CHECKER), str(patched)],
                           capture_output=True, text=True, timeout=55)
        out = r.stdout + r.stderr
        summary = [l for l in out.splitlines() if l.startswith("SUMMARY")]
        print("checker rc", r.returncode, summary[:1])
        if r.returncode != 0 or "SUMMARY pass=74 fail=0 warn=38" not in out:
            print("FAIL checker on patched copy != rc0 pass=74 fail=0 warn=38")
            return 1
        print("PASS checker patched copy rc0 pass=74 fail=0 warn=38")
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup_scratch()

if __name__ == "__main__":
    sys.exit(main())
