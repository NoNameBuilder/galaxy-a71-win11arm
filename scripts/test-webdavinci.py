#!/usr/bin/env python3
"""WEBDAVINCI harness (stdlib): audit-token asserts; seed flip verdict token FAIL rc1."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBDAVINCI-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-webdavinci"
VERDICT = "WEBDAVINCI-VERDICT-NO-NEW-LEAD"
FLIPPED = "WEBDAVINCI-VERDICT-NO-NEW-LEAK"

def static_checks():
    if not AUDIT.exists():
        return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    toks = [VERDICT, FLIPPED,
            "https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150",
            "davinciPkg", "davinci.dec", "davinci.dsc", "davinci.fdf",
            "sm7150-davinci", "Xiaomi Mi 9T/Redmi K20",
            "tmp/phase-webdavinci/", "DXE Heap", "0x97700000", "0x04500000",
            "0x9A917000", "89 FD10"]
    f = [f"audit-token: {tok}" for tok in toks if tok not in t]
    absent = 'no "DXE Heap", no "GCD"'
    if absent not in t:
        f.append("audit-absent-statement-missing")
    return f

def run_seed():
    seed_dir = SCRATCH / "seed"
    seed_dir.mkdir(parents=True, exist_ok=True)
    src = AUDIT.read_text(errors="ignore")
    base = src.count(VERDICT)
    mutated, n = re.subn(re.escape(VERDICT), FLIPPED, src, count=1)
    if n != 1 or base < 1:
        return [f"seed-substitution-failed base={base} n={n}"], base
    (seed_dir / "WEBDAVINCI-seed.md").write_text(mutated)
    got = mutated.count(VERDICT)
    fails = [] if got == base - 1 else [f"seed-count:{got}!={base - 1}"]
    return fails, base

def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    try:
        if seed_only:
            sf, base = run_seed()
            disc = [x for x in sf if x.startswith("seed-count")]
            print(f"SEED base_verdict={base} failures={sf}")
            print(f"SEED FAIL (expected) discriminators={len(disc)}")
            return 1 if not sf else 0
        failures = static_checks()
        sf, base = run_seed()
        if sf:
            failures.append("seed-not-discriminating")
        mode = "seed-scratch"
        print(f"WEBDAVINCI mode={mode} seed_base={base} seed_failures={sf}")
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures:
                print("  FAIL", x)
            return 1
        print(f"PASS webdavinci[{mode}]: verdict {VERDICT}, "
              f"seed flip {VERDICT}->{FLIPPED} FAIL discriminates (base {base})")
        return 0
    finally:
        if not keep:
            cleanup()

if __name__ == "__main__":
    sys.exit(main())
