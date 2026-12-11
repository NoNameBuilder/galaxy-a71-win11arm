#!/usr/bin/env python3
"""GUIDE3 harness: TEST-GUIDE.md WinPE deploy corrections + preservation.

Stdlib only. Default: check live TEST-GUIDE.md, exit 0/1.
--seed: strip artifact sha from a tmp copy -> must FAIL (exit 1).
Scratch only tmp/phase-guide3/.
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHA = "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"
AP = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
      "user_low_ship_MULTI_CERT.tar.md5.zip")

CHECKS = [
    # GUIDE3 corrections (WINPEDEPLOY-AUDIT / WINPEBUILD-AUDIT):
    ("exact pe shrink bytes", "838825984"),
    ("exact pe sectors", "1638332"),
    ("artifact size", "1677721600"),
    ("artifact sha full", SHA),
    ("artifact sha prefix", "b4147c3c"),
    ("built+verified line", "Built+verified artifact"),
    ("pinned builder params", "--size-mib 1600 --esp-mib 800"),
    ("bisect pointer", "Full flash+photo bisect order: BISECT-PROTOCOL.md"),
    ("whole-image dd prohibition", "Whole-image `dd` of `out/a71-winpe.img` to any"),
    ("whole-image dd prohibited word", "device block is **prohibited**"),
    ("fastboot flash prohibition kept", "must **never** be `fastboot flash`ed"),
    ("sector mkpart userdata", "mkpart userdata ext4 <U0s> <U0e-1638332>"),
    ("sector mkpart pe", "mkpart pe fat32 <U0e-1638331> <U0e>"),
    ("GPT tail caveat", "overlaps the 34-sector backup GPT header"),
    ("alignment variant", "<U0e-1638400>"),
    ("format userdata token", "mke2fs -t ext4 /dev/block/sda<N>"),
    ("format pe token", "mkfs.fat -F32 -s1 /dev/block/sda<N+1>"),
    ("mount token", "mount /dev/block/by-name/pe /mnt/pe"),
    ("contents-push token", "adb push <extracted>/. /mnt/pe/"),
    ("bootmgfw copy token",
     "cp <extracted>/efi/boot/bootaa64.efi <extracted>/efi/microsoft/boot/bootmgfw.efi"),
    ("pe slice host dd", "skip=1638434 count=1638332"),
    ("pe slice mcopy offset", "out/a71-winpe.img@@838878208"),
    ("pe slice device dd",
     "dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332"),
    ("ESP slice host offset", "skip=34 count=1638400"),
    # GUIDE4 superseded GUIDE3 ESP-dest-UNKNOWN line: pe-only primary.
    ("ESP not deployed anywhere",
     "ESP slice — **not deployed anywhere.**"),
    ("status row corrected", "deploy per Step 2 steps 4–5 as corrected by `WINPEDEPLOY-AUDIT.md`"),
    # Obsolete tokens must be ABSENT:
    ("absent: 4GB mkpart", ("<End - 4GB>", False)),
    ("absent: 64MiB carrier", ("64 MiB", False)),
    ("absent: unpinned size", ("--size-mib <N>", False)),
    ("absent: stale builder-copy claim",
     ("builder does not do this copy itself", False)),
    # GUIDE2 preserved:
    ("GUIDE2 header", "## 2026-12 update (GUIDE2)"),
    ("photo step", "photograph it now"),
    ("photo spec 90x100", "90 columns × 100 rows with no scrollback"),
    ("AP filename preserved", AP),
    ("heimdall boot11 flash kept", "heimdall flash --BOOT out/Mu-a71-boot11.img"),
    ("existing Step1 fastboot boot", "fastboot boot out/Mu-a71-boot.img"),
    ("existing Step2 heading", "## Step 2: WinPE test path"),
]


def norm(text):
    return re.sub(r"\s+", " ", text)


def run(text, label):
    fails = 0
    flat = norm(text)
    for entry in CHECKS:
        name, token = entry[0], entry[1]
        want = True
        if isinstance(token, tuple):
            token, want = token
        probe = flat if token == "builder does not do this copy itself" else text
        ok = (token in probe) == want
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
        scratch = ROOT / "tmp" / "phase-guide3"
        scratch.mkdir(parents=True, exist_ok=True)
        seeded = scratch / "seed-guide.md"
        seeded.write_text(text.replace(SHA, "b4147c3c_REMOVED"), encoding="utf-8")
        print(f"SEED guide={seeded} stripped {SHA}")
        fails = run(seeded.read_text(encoding="utf-8"), "seed")
        print(f"SEED RESULT fails={fails} expectedFAIL={'YES' if fails else 'NO'}")
        return 1 if fails else 0
    fails = run(text, "live")
    print(f"RESULT pass={len(CHECKS) - fails}/{len(CHECKS)} fail={fails}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
