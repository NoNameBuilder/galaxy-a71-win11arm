#!/usr/bin/env python3
"""test-releasespec.py — stdlib harness for RELEASE-AUDIT.md (v0.2.0 gate spec).

Asserts: GATE-CRITERIA count vs G1-G7 rows sequential, criterion tokens
(MemoryBaseAddress in G4 row, v0.1.0-alpha/e5b8ea1 precedent, v0.2.0-alpha
recommendation, canonical fd-build-windows11.sh, FD12+, 117/187 harness
snapshot, RTCUEFI/RTCSURYA verdict tokens, asset sha prefixes, STOCKAP
absent snapshot), live sha spot-check of the four named present assets.
--seed flips first MemoryBaseAddress token in a tmp copy (must FAIL rc1);
production audit untouched.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE-AUDIT.md"
TMP = ROOT / "tmp" / "phase-releasespec"

TOKENS = [
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha",
    "scripts/fd-build-windows11.sh",
    "FD12+",
    "117/187",
    "c4ff708b",
    "d6fb941a",
    "731d8033",
    "75bfa64c",
    "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip",
    "STOCKAP-AUDIT.md",
    "RTCUEFI",
    "RTCSURYA",
    "EFI_UNSUPPORTED",
    "ACPI000E",
    "no Windows/device boot on SM7150-A71 yet",
    "Windows full boot is NOT required",
    "SPEC ONLY",
]
# live asset sha prefixes (must match audit snapshot rows)
LIVE = {
    "out/Mu-a71-boot-bisect.img": "c4ff708b",
    "out/Mu-a71-boot-pristine.img": "d6fb941a",
    "out/Mu-a71-boot-memmaprev.img": "731d8033",
    "out/Mu-a71-boot-seclog.img": "75bfa64c",
}
CRITERION_WORDS = ["photo", "canonical", "sha recorded", "MemoryBaseAddress",
                   "TEST-GUIDE", "no-new-fails", "STOCKAP"]

def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    rows = []
    for line in text.splitlines():
        m = re.match(r"\| (G\d+) \|", line)
        if m:
            rows.append((m.group(1), line))
    m = re.search(r"GATE-CRITERIA: (\d+)", text)
    req(m is not None, f"{label}: GATE-CRITERIA token present")
    if m:
        req(len(rows) == int(m.group(1)),
            f"{label}: criteria rows {len(rows)} == token {m.group(1)}")
    expect_ids = [f"G{i}" for i in range(1, 8)]
    req([r[0] for r in rows] == expect_ids,
        f"{label}: criteria ids sequential {expect_ids}")
    # criterion word per row (G4 must carry MemoryBaseAddress)
    for (gid, line), word in zip(rows, CRITERION_WORDS):
        req(word in line, f"{label}: {gid} row carries {word!r}")
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    # live asset spot-check (only in production mode; seed text keeps shas)
    for rel, prefix in LIVE.items():
        p = ROOT / rel
        if p.is_file():
            sha = hashlib.sha256(p.read_bytes()).hexdigest()
            req(sha.startswith(prefix), f"{label}: live {rel} sha prefix {prefix}")
        else:
            req(False, f"{label}: live asset present {rel}")
    return fails

def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE-AUDIT.md"
        seeded = text.replace("MemoryBaseAddress", "MemoryBaseAddresX")
        seed.write_text(seeded)
        print(f"seed: flipped MemoryBaseAddress criterion token in {seed}")
        fails = check(seed.read_text(), "seed")
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
            return 1
        print("RESULT PASS (seed UNEXPECTED)")
        return 0
    fails = check(text, "audit")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
