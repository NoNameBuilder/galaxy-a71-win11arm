#!/usr/bin/env python3
"""GUIDE4 harness: TEST-GUIDE.md ESP destination correction + GUIDE3 preservation.

Stdlib only. Default: check live TEST-GUIDE.md, exit 0/1.
--seed: strip skip=1638434 from a tmp copy -> must FAIL (exit 1).
Scratch only tmp/phase-guide4/.
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHA = "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"

CHECKS = [
    # GUIDE4 corrections (ESPDEST-AUDIT rank 1 + rank-2 contingency):
    ("pe slice dd skip", "skip=1638434 count=1638332"),
    ("contingency shrink sectors", "3276732s"),
    ("contingency ESP dd", "skip=34 count=1638400"),
    ("contingency userdata expr", "`userdata [U0s, U0e-3276732]`"),
    ("ESP nowhere plain line", "ESP slice — **not deployed anywhere.**"),
    ("identical boot content on pe",
     "identical boot content (`EFI/BOOT/BOOTAA64.EFI` and `EFI/Microsoft/Boot/bootmgfw.efi`+BCD)"),
    ("create pe only primary",
     "create `pe` only, no ESP partition in the primary deploy"),
    ("collapsed contingency summary",
     "<summary>Contingency only — ESP partition if BDS ignores `pe`</summary>"),
    ("contingency condition", "Only if BDS does not find the `pe` files"),
    ("boot line existing token", "fastboot boot out/Mu-a71-boot.img"),
    ("BootOrder UNKNOWN", "BootOrder persistence across a temp boot"),
    ("BISECT pointer preserved",
     "Full flash+photo bisect order: BISECT-PROTOCOL.md"),
    # GUIDE3 tokens preserved:
    ("GUIDE3 pe bytes", "838825984"),
    ("GUIDE3 artifact sha full", SHA),
    ("GUIDE3 mkpart pe preserved", "mkpart pe fat32 <U0e-1638331> <U0e>"),
    ("GUIDE3 contents-push preserved", "adb push <extracted>/. /mnt/pe/"),
    ("GUIDE3 whole-image dd prohibition preserved",
     "device block is **prohibited**"),
    # Old ESP-primary/UNKNOWN lines must be ABSENT:
    ("absent: ESP dest UNKNOWN", ("ESP dest UNKNOWN", False)),
    ("absent: old ESP skip line",
     ("ESP slice — **dest UNKNOWN, skip if unknown, do not invent one.**", False)),
    ("absent: BDS enumerates ESP", ("enumerates the ESP", False)),
    ("absent: ESP/pe files missing", ("ESP/`pe` files missing", False)),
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
        ok = (token in flat) == want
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
        scratch = ROOT / "tmp" / "phase-guide4"
        scratch.mkdir(parents=True, exist_ok=True)
        seeded = scratch / "seed-guide.md"
        seeded.write_text(text.replace("skip=1638434", "skip=REMOVED"), encoding="utf-8")
        print(f"SEED guide={seeded} stripped skip=1638434")
        fails = run(seeded.read_text(encoding="utf-8"), "seed")
        print(f"SEED RESULT fails={fails} expectedFAIL={'YES' if fails else 'NO'}")
        return 1 if fails else 0
    fails = run(text, "live")
    print(f"RESULT pass={len(CHECKS) - fails}/{len(CHECKS)} fail={fails}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
