#!/usr/bin/env python3
"""DEVSESS16 harness (host-only, stdlib, static text asserts).

Asserts DEVSESS16-AUDIT.md tokens: 67108864, 1517568, candidate
sizes, APPLICABLE-4096, SPEC-CURRENT, BOOT_bytes = parsed_int x F
arithmetic, print-pit/pit-parse/flash command literals, photo
discriminators. Scratch: tmp/phase-devsess16/ (own subdir,
self-cleans every exit).
--seed: copies audit to scratch, flips 67108864 -> 67108865 in the
copy -> token asserts FAIL -> harness exit 1 (expected).
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit missing / scratch escapes).
No heimdall execution, no device ops.
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DEVSESS16-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-devsess16"

TOKENS = [
    "67108864",
    "1517568",
    "1488896",
    "1533952",
    "1542144",
    "1564672",
    "16384",
    "APPLICABLE-4096",
    "SPEC-CURRENT",
    "PHOTO-CURRENT",
    "BOOT_bytes = parsed_int × F",
    "parsed_int",
    "BOOT-SIZE-NOT-FOUND",
    "exit 2",
    "PIT-BOOT-OVERSIZE",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall detect",
    "adb absent expected",
    "F = 4096",
    "MemoryBaseAddress=",
    "Exception at",
    "SEC era",
    "DXE era",
    "47-line",
    "VolDn+Power",
    "~10 s",
    "BOOT upload successful",
    "no reboot command",
    "do not flash on an unstated conversion",
    "cfdbd53",
    "9c3d5ff",
    "091054c",
    "be06d14",
    "093a3ae",
    "d4e3dd0",
    "d658c63",
    "ee07a9b",
    "4310784",
    "af53e40",
    "edfd922",
    "de39483",
    "8f8701d",
    "c10d4bc",
    "cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "9c3d5ffa410b84f2a90885fe2502bff4c666758b",
    "091054c9523f6d7ae5a0162f50cc8c838f351d98",
    "be06d14c86055b5476bb9d2747a003d036633f9b",
    "093a3aec29c966d0f660da13fcca2df228e27078",
    "d4e3dd061f59b11c9003feb315d0917d55b0ca76",
    "d658c63bb6397e1021b272e12fea61d62c19354b",
    "ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a",
    "43107844183c2db253e5dc80dbba13461bbedc7f",
    "af53e403713e7e749e434890088656a83caba748",
    "edfd92234d65c254de5f243a84cb297ac6d8d1f9",
    "de3948362bd730439c2c831342b6714c22606d04",
    "8f8701d67909d456afa73c868cc72b939420fab1",
    "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2",
    "389B",
    "size=389",
    "mtime_ns=1797012606081462440",
    "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
    "6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585",
    "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
    "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "AP-PRESENT: YES",
    "present locally yet",
    "RESOLVED",
    "measured-dump-governs",
    "PITGATE14",
    "PITGATE13",
    "PITGATE12",
    "PHOTOREC13",
    "PHOTOREC12",
    "BISECT3",
    "DEVSESS15",
    "DEVSESS14",
    "tmp/phase-devsess16/",
    "test-devsess16",
]

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


def verify(text, label):
    for tok in TOKENS:
        check(f"{label}: token present: {tok!r}", tok in text)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip 67108864 in tmp copy; asserts must FAIL rc1")
    args = ap.parse_args()
    if not AUDIT.is_file():
        print(f"BLOCKED: audit missing {AUDIT}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    prod_before = AUDIT.read_bytes()
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if args.seed:
            copy = SCRATCH / "DEVSESS16-AUDIT-seed.md"
            seeded = prod_before.decode(errors="replace").replace("67108864", "67108865")
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy", "67108865" in seeded and "67108864" not in seeded)
            verify(copy.read_text(errors="replace"), "seed")
            check("seed: production audit untouched", AUDIT.read_bytes() == prod_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): "
                  f"{len(FAILS)} failure(s), {CHECKS} checks"
                  + (" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0

        text = AUDIT.read_text(errors="replace")
        verify(text, "audit")
        check("audit: 67108864 token count >= 3", text.count("67108864") >= 3,
              f"count={text.count('67108864')}")
        check("audit: 1517568 token present", "1517568" in text)
        check("audit: exit-2 token present", "exit 2" in text and "BOOT-SIZE-NOT-FOUND" in text)
        check("audit: production audit untouched", AUDIT.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
