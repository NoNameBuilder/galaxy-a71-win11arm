#!/usr/bin/env python3
"""ISOSPEC harness: TEST-GUIDE.md Windows 11 ARM64 ISO download spec.

Stdlib only. Default: check live TEST-GUIDE.md + scripts/validate.py
source quotes, exit 0/1.
--seed: strip the WIN11ARM_ISO export line from a tmp copy -> must FAIL.
Scratch only tmp/phase-isospec/.
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPORT_LINE = "export WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso"
CONFIG_LINE = "WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso"

CHECKS = [
    ("export line exact", EXPORT_LINE, True),
    ("config assignment", CONFIG_LINE, True),
    ("validate reads config", "it reads `config/a71.env`", True),
    ("validate does not read process env", "does **not** read the process environment", True),
    ("validate rerun cmd", "python3 scripts/validate.py", True),
    ("iso-present named", "iso-present", True),
    ("no name/size/magic check plain", "no filename, size, or magic check", True),
    ("any existing path passes validate", "passes for any existing path", True),
    ("26100 build name token", "`26100` build name", True),
    ("2441/26100 build tokens", "`2441`/`26100` build tokens", True),
    (">500MiB class token", ">500MiB", True),
    ("placeholder preserved", "Win11_ARM64.iso", True),
    ("Downloads placeholder path", "~/Downloads/Win11_ARM64.iso", True),
    ("outside repo placement", "outside this repo", True),
    ("official page words only", "official Microsoft download page", True),
    ("bootmgfw content token", "EFI/Microsoft/Boot/bootmgfw.efi", True),
    ("install.wim content token", "sources/install.wim", True),
    ("esd/swm fails clean token", "`.esd`/`.swm` layout fails clean", True),
    ("wimlib convert token", "wimlib-imagex export", True),
    ("ISOHUNT pointer", "ISOHUNT-AUDIT.md", True),
    ("no invented microsoft.com URL", "microsoft.com", False),
]


def norm(text):
    return re.sub(r"\s+", " ", text)


def run(text, label):
    flat = norm(text)
    fails = 0
    for name, token, want in CHECKS:
        ok = (token in flat) == want
        print(f"{'PASS' if ok else 'FAIL'} {label} {name}")
        fails += 0 if ok else 1
    lines_ok = any(line.strip() == CONFIG_LINE for line in text.splitlines())
    print(f"{'PASS' if lines_ok else 'FAIL'} {label} config line exact (no export prefix)")
    fails += 0 if lines_ok else 1
    return fails


def run_validate_source(label):
    src = (ROOT / "scripts" / "validate.py").read_text(encoding="utf-8")
    fails = 0
    seg = ""
    if 'iso = vals.get("WIN11ARM_ISO", "")' in src and "drivers =" in src:
        seg = src[src.index('iso = vals.get("WIN11ARM_ISO", "")'):src.index("drivers =")]
    for name, cond in [
        ("validate reads config/a71.env", 'ROOT / "config" / "a71.env"' in src),
        ("validate WIN11ARM_ISO from config vals", 'vals.get("WIN11ARM_ISO", "")' in src),
        ("validate existence only", "Path(iso).exists()" in src),
        ("validate iso block: no st_size", "st_size" not in seg),
        ("validate iso block: no suffix/name check", "suffix" not in seg and ".name" not in seg),
    ]:
        print(f"{'PASS' if cond else 'FAIL'} {label} {name}")
        fails += 0 if cond else 1
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--guide", default=str(ROOT / "TEST-GUIDE.md"))
    args = ap.parse_args()
    guide = pathlib.Path(args.guide)
    text = guide.read_text(encoding="utf-8")
    if args.seed:
        scratch = ROOT / "tmp" / "phase-isospec"
        scratch.mkdir(parents=True, exist_ok=True)
        seeded = scratch / "seed-guide.md"
        seeded.write_text(text.replace(EXPORT_LINE, "export WIN11ARM_ISO_REMOVED"), encoding="utf-8")
        print(f"SEED guide={seeded} stripped {EXPORT_LINE}")
        fails = run(seeded.read_text(encoding="utf-8"), "seed") + run_validate_source("seed-src")
        print(f"SEED RESULT fails={fails} expectedFAIL={'YES' if fails else 'NO'}")
        return 1 if fails else 0
    fails = run(text, "live") + run_validate_source("live-src")
    total = len(CHECKS) + 1 + 5
    print(f"RESULT pass={total - fails}/{total} fail={fails}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
