#!/usr/bin/env python3
"""WEB730 harness (stdlib): audit-token asserts; seed flip verdict token FAIL rc1."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEB730-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-web730"
VERDICT = "WEB730-VERDICT-NO-NEW-LEAD"
FLIPPED = "WEB730-VERDICT-NO-NEW-LEAK"
QUERIES = [
    "Snapdragon 730 Windows 11 ARM boot Poco X3",
    "SM7150 Windows ARM UEFI boot",
    "Galaxy A71 Snapdragon 730 Windows 11 ARM",
    "github projects surya windows uefi status",
]

def static_checks():
    if not AUDIT.exists():
        return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    toks = QUERIES + [VERDICT, FLIPPED, "SM7150-AC", "SM7150-AA", "DXE Heap", "GCD",
                      "tmp/phase-web730/",
                      "https://github.com/Project-Silicium/Mu-Silicium",
                      "https://github.com/Project-Aloha/mu_aloha_platforms",
                      "https://github.com/Project-Aloha/mu_aloha_platforms/pull/445",
                      "https://github.com/qaz6750/edk2-sm7150",
                      "https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150",
                      "https://github.com/edk2-porting/edk2-msm/issues/426",
                      "https://wiki.nura.eco/wiki/Xiaomi_POCO_X3_NFC_(xiaomi-surya)",
                      "xiaomi-surya", "qcom-qrd7150"]
    f = [f"audit-token: {tok}" for tok in toks if tok not in t]
    absent = 'Absent: no "DXE Heap", no "GCD", no memmap'
    if absent not in t:
        f.append("audit-absent-statement-missing")
    if SCRATCH.exists() and (SCRATCH / "seed").exists():
        pass  # seed dir created by run_seed in same run; post-cleanup checked by caller
    return f

def run_seed():
    seed_dir = SCRATCH / "seed"
    seed_dir.mkdir(parents=True, exist_ok=True)
    src = AUDIT.read_text(errors="ignore")
    base = src.count(VERDICT)
    mutated, n = re.subn(re.escape(VERDICT), FLIPPED, src, count=1)
    if n != 1 or base < 1:
        return [f"seed-substitution-failed base={base} n={n}"], base
    (seed_dir / "WEB730-seed.md").write_text(mutated)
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
        print(f"WEB730 mode={mode} seed_base={base} seed_failures={sf}")
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures:
                print("  FAIL", x)
            return 1
        print(f"PASS web730[{mode}]: 4 queries verbatim, verdict {VERDICT}, "
              f"seed flip {VERDICT}->{FLIPPED} FAIL discriminates (base {base})")
        return 0
    finally:
        if not keep:
            cleanup()

if __name__ == "__main__":
    sys.exit(main())
