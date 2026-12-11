#!/usr/bin/env python3
"""Stdlib harness: README3 status-refresh tokens (Length-dead, boot12, SEC20).

Asserts README.md carries the current status tokens:
- all 3 Length asserts modelled dead (GAP529/CHKSUM2/MEMPROT3/CPUDXE),
  paraphrase likely wrong, EnvDxe/non-Length census pending, HAKIOSDIFF R01
- boot12 canonical repack sha `81fbd008...` NOT a fix, FD2 FLASH-READY,
  BISECT-PROTOCOL photo/download-mode pointer
- vendor SEC07150=20 (audio+mcfg integrated live, stage-drivers
  `db6c118e...`), 109 INFs, validate sole FAIL iso-present
- FD11 canonical defaults (no env overrides), FD `b6444567...`,
  PDB-GUID-only nondeterminism (REPRO8 1-line)
- MsBootPolicy BOOTAA64 fallback (BDSWIN), no BootOrder persistence,
  pe-only deploy (ESPDEST/GUIDE4), ISO production blocker
- regressions: boot11/FD11-old shas, Hang cause unknown, DXE Heap

--seed: writes a tmp copy of README with the boot12 sha stripped and
re-runs checks: must FAIL (exit 1). Seed subdir is removed after the run.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

BOOT12_SHA = "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"
FD_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
STAGE_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"

TOKENS = [
    ("Length-dead line", "all 3 Length asserts modelled dead"),
    ("GAP529 audit", "GAP529-AUDIT.md"),
    ("CHKSUM2 audit", "CHKSUM2-AUDIT.md"),
    ("MEMPROT3 audit", "MEMPROT3-AUDIT.md"),
    ("CPUDXE audit", "CPUDXE-AUDIT.md"),
    ("paraphrase likely wrong", "paraphrase likely wrong"),
    ("EnvDxe census pending", "EnvDxe/non-Length census pending"),
    ("HAKIOSDIFF census", "HAKIOSDIFF-AUDIT.md"),
    ("HAKIOSDIFF R01 only early", "R01 only early"),
    ("boot12 sha prefix", "81fbd008"),
    ("boot12 full sha", BOOT12_SHA),
    ("boot12 artifact", "Mu-a71-boot12.img"),
    ("boot12 not a fix", "NOT a fix"),
    ("FD2 FLASH-READY", "FLASH-READY"),
    ("BISECT-PROTOCOL pointer", "BISECT-PROTOCOL.md"),
    ("phone pending download mode", "phone pending download mode"),
    ("photo needed", "photo needed"),
    ("SEC07150=20", "SEC07150=20"),
    ("SEC 20 lines", "20 `&SUBSYS_SEC07150`"),
    ("stage-drivers sha prefix", "db6c118e"),
    ("stage-drivers full sha", STAGE_SHA),
    ("audio+mcfg integrated live", "audio+mcfg integrated live"),
    ("VERIFY3 audit", "VERIFY3-AUDIT.md"),
    ("109 INFs", "109 INFs"),
    ("validate sole FAIL", "sole FAIL"),
    ("iso-present sole fail token", "iso-present"),
    ("FD11 canonical defaults", "FD11 canonical defaults"),
    ("no env overrides", "no env overrides"),
    ("FD11 no MERGED8_DSDT override", "MERGED8_DSDT"),
    ("FD canonical sha prefix", "b6444567"),
    ("FD canonical full sha", FD_SHA),
    ("PDB-GUID-only nondeterminism", "PDB-GUID-only nondeterminism"),
    ("REPRO8 1-line", "REPRO8 1-line"),
    ("MsBootPolicy BOOTAA64 fallback", "MsBootPolicy BOOTAA64 fallback"),
    ("BDSWIN audit", "BDSWIN-AUDIT.md"),
    ("no BootOrder persistence", "no BootOrder persistence"),
    ("pe-only deploy", "pe-only deploy"),
    ("ESPDEST audit", "ESPDEST-AUDIT.md"),
    ("GUIDE4 audit", "GUIDE4-AUDIT.md"),
    ("ISO production blocker", "ISO remains the production blocker"),
    ("regression hang cause unknown", "Hang cause unknown"),
    ("regression boot11 sha prefix", "592331d9"),
    ("regression FD11 old sha prefix", "5989059b"),
    ("regression DXE Heap", "DXE Heap"),
]

FAILS = []


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(label)


def run_checks(readme_path):
    global FAILS
    FAILS = []
    if not readme_path.exists():
        print(f"BLOCKED: README missing: {readme_path}")
        return 2
    text = readme_path.read_text(encoding="utf-8", errors="replace")
    norm = re.sub(r"\s+", " ", text)
    low = norm.lower()
    for label, token in TOKENS:
        check(f"README contains {label} {token!r}", token in norm or token.lower() in low,
              f"missing {token!r}")
    return 1 if FAILS else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--readme", type=pathlib.Path, default=ROOT / "README.md")
    ap.add_argument("--seed", action="store_true",
                    help="strip boot12 sha in a tmp README copy; must FAIL")
    args = ap.parse_args()

    if args.seed:
        if not args.readme.exists():
            print(f"BLOCKED: README missing: {args.readme}")
            return 2
        text = args.readme.read_text(encoding="utf-8", errors="replace")
        if "81fbd008" not in text:
            print("BLOCKED: seed found no boot12 sha to strip")
            return 2
        seed_dir = ROOT / "tmp" / "phase-readme3" / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        tmp = seed_dir / "README-seed.md"
        tmp.write_text(text.replace("81fbd008", ""), encoding="utf-8")
        print(f"seed: stripped boot12 sha prefix -> {tmp}")
        try:
            rc = run_checks(tmp)
        finally:
            shutil.rmtree(seed_dir, ignore_errors=True)
            print(f"seed: cleaned {seed_dir} (in tmp scratch)")
        if rc == 0:
            print("RESULT FAIL (seed unexpectedly passed)")
            return 1
        print("RESULT FAIL (seed, expected)")
        return 1

    rc = run_checks(args.readme)
    print("RESULT PASS" if rc == 0 else "RESULT FAIL")
    return rc


if __name__ == "__main__":
    sys.exit(main())
