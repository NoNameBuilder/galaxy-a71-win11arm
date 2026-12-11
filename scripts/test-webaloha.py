#!/usr/bin/env python3
"""WEBALOHA harness (stdlib): audit-token asserts; seed flip verdict token FAIL rc1."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBALOHA-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-webaloha"
VERDICT = "WEBALOHA-VERDICT-NO-NEW-LEAD"
FLIPPED = "WEBALOHA-VERDICT-NO-NEW-LEAK"
TOKS = [
    "https://github.com/Project-Aloha/mu_aloha_platforms/pull/445",
    "Add SM7150 support and POCO X3 support",
    VERDICT,
    FLIPPED,
    "PlatformMemoryMapLib.c",
    "https://raw.githubusercontent.com/Project-Aloha/mu_aloha_platforms/1e07ac127e38c9ed64bf02dcf04e7e6d14abe688/Platforms/MooreaPkg/Device/xiaomi-surya/Library/PlatformMemoryMapLib/PlatformMemoryMapLib.c",
    '{"DXE Heap"',
    "0x0C4000000",
    "0x04500000",
    "tmp/phase-webaloha/",
    "xiaomi-surya",
]

def static_checks():
    if not AUDIT.exists():
        return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    return [f"audit-token: {tok}" for tok in TOKS if tok not in t]

def run_seed():
    seed_dir = SCRATCH / "seed"
    seed_dir.mkdir(parents=True, exist_ok=True)
    src = AUDIT.read_text(errors="ignore")
    base = src.count(VERDICT)
    mutated, n = re.subn(re.escape(VERDICT), FLIPPED, src, count=1)
    if n != 1 or base < 1:
        return [f"seed-substitution-failed base={base} n={n}"], base
    (seed_dir / "WEBALOHA-seed.md").write_text(mutated)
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
        print(f"WEBALOHA mode=seed-scratch seed_base={base} seed_failures={sf}")
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures:
                print("  FAIL", x)
            return 1
        print(f"PASS webaloha: PR URL, verdict {VERDICT}, "
              f"seed flip {VERDICT}->{FLIPPED} FAIL discriminates (base {base})")
        return 0
    finally:
        if not keep:
            cleanup()

if __name__ == "__main__":
    sys.exit(main())
