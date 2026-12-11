#!/usr/bin/env python3
"""GUIDE2 harness: TEST-GUIDE.md consolidation tokens + preservation.

Stdlib only. Default: check live TEST-GUIDE.md, exit 0/1.
--seed: strip AP filename from a tmp copy -> must FAIL (exit 1).
Scratch only tmp/phase-guide2/.
"""
import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AP = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
      "user_low_ship_MULTI_CERT.tar.md5.zip")

CHECKS = [
    ("GUIDE2 header", "## 2026-12 update (GUIDE2)"),
    ("photo step: photograph now", "photograph it now"),
    ("photo spec: 90x100 no scrollback", "90 columns × 100 rows with no scrollback"),
    ("photo: ASSERT line + line above", "and the line above it"),
    ("candidate #1 exact", "ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0"),
    ("candidate #2 exact", "ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded"),
    ("candidate #2 preceding DEBUG lines", "BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MINNEEDED>"),
    ("boot11 NOT fix", "NOT a fix"),
    ("heimdall boot10 flash cmd", "heimdall flash --BOOT out/Mu-a71-boot10.img"),
    ("heimdall boot11 flash cmd", "heimdall flash --BOOT out/Mu-a71-boot11.img"),
    ("PIT detect guard", "heimdall detect"),
    ("PIT capture cmd", "heimdall print-pit > tmp/phase-flash-pit.txt"),
    ("PIT download-mode caveat", "only\ncontinue on a positive detect"),
    ("AP filename exact", AP),
    ("samfw model search", "search model `A715F`"),
    ("samfw PDA search", "`A715FXXSBDXB1`"),
    ("Win11 ARM64 ISO pattern", "Win11_ARM64.iso"),
    ("ntfs-3g pacman line", "sudo pacman -S ntfs-3g"),
    ("WinPE manual bootmgfw copy", "cp <extracted>/efi/boot/bootaa64.efi"),
    ("drivers guide pointer", "WINDOWS-HOST-GUIDE.md"),
    ("tas staging dir", "vendor/drivers/tas256X_win/"),
    ("uke staging dir per guide", "vendor/drivers/Storage/UKEUFS/"),
    ("boot10 sha", "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032"),
    ("boot11 sha", "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17"),
    ("validator merged8 exit0", "acpi/merged8/a71-merged8.dsl` → exit 0"),
    ("GCD negative line", "no memmap patch justified"),
    # Existing steps preserved (original guide, pre-GUIDE2):
    ("existing Step1 fastboot boot", "fastboot boot out/Mu-a71-boot.img"),
    ("existing Step1 heimdall token", "was flashed with heimdall"),
    ("existing Step2 WinPE section", "## Step 2: WinPE test path"),
    ("existing Step3 section", "## Step 3 (later, gated): full Windows image — not ready"),
    ("existing prerequisites", "## Prerequisites"),
    ("existing safety rules", "## Safety rules — read before touching the phone"),
]


def run(text, label):
    fails = 0
    for name, token in CHECKS:
        ok = token in text
        print(f"{'PASS' if ok else 'FAIL'} {label} {name}")
        fails += 0 if ok else 1
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--guide", default=str(ROOT / "TEST-GUIDE.md"))
    args = ap.parse_args()
    guide = pathlib.Path(args.guide)
    text = guide.read_text(encoding="utf-8")
    if args.seed:
        scratch = ROOT / "tmp" / "phase-guide2"
        scratch.mkdir(parents=True, exist_ok=True)
        seeded = scratch / "seed-guide.md"
        seeded.write_text(text.replace(AP, "AP_REMOVED"), encoding="utf-8")
        print(f"SEED guide={seeded} stripped {AP}")
        fails = run(seeded.read_text(encoding="utf-8"), "seed")
        print(f"SEED RESULT fails={fails} expectedFAIL={'YES' if fails else 'NO'}")
        return 1 if fails else 0
    fails = run(text, "live")
    print(f"RESULT pass={len(CHECKS) - fails}/{len(CHECKS)} fail={fails}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
