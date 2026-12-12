#!/usr/bin/env python3
"""STATUS21 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS21-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status21")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
GUIDE = os.path.join(ROOT, "TEST-GUIDE.md")

SOURCES = [
    ("STATUS20-AUDIT.md", "8908914688"),
    ("STATUS20-AUDIT.md", "c674b55fb20da3011b0b362d5526584d2ff22cdb"),
    ("STATUS20-AUDIT.md", "CLAIMS: 13"),
    ("STATUS20-AUDIT.md", "CHANGED: 2"),
    ("STATUS20-AUDIT.md", "CHAIN-L5=PASS-BUILD"),
    ("STATUS20-AUDIT.md", "WEBPIT2-AUDIT.md` ABSENT"),
    ("WEBPIT2-AUDIT.md", "FACTOR-CONFLICT"),
    ("WEBPIT2-AUDIT.md", "16384"),
    ("WEBPIT2-AUDIT.md", "SM-A715F"),
    ("WEBPIT2-AUDIT.md", "8388608"),
    ("WEBPIT2-AUDIT.md", "67108864"),
    ("WEBPIT2-AUDIT.md", "512 B vs 4096 B"),
    ("RELEASE17-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE17-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("RELEASE17-AUDIT.md", "CHANGED: 0"),
    ("RELEASE17-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE17-AUDIT.md", "G2-NOT-LANDED"),
    ("RELEASE17-AUDIT.md", "PIT-BOOT-OVERSIZE"),
    ("RELEASE17-AUDIT.md", "NO-EVIDENCE"),
    ("RELEASE17-AUDIT.md", "16384"),
    ("RELEASE16-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE16-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("PUSH96-AUDIT.md", "c674b55"),
    ("PUSH97-AUDIT.md", "166e9b1681b4465e3e829619feb18c0c58c8a820"),
    ("PUSH97-AUDIT.md", "c674b55fb20da3011b0b362d5526584d2ff22cdb"),
    ("acpi/HANGSYNTH18-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH19-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH19-AUDIT.md", "FACTOR-CONFLICT"),
    ("GUIDE38-AUDIT.md", "522-526"),
    ("SHAFIX45-AUDIT.md", "Census total: 202 lines"),
    ("SHAFIX45-AUDIT.md", "SAFE-CONSISTENT: 202"),
    ("SHAFIX45-AUDIT.md", "84/17/84/7/10"),
    ("PITGATE1-AUDIT.md", "BOOT_bytes = parsed_int × F"),
    ("PITGATE1-AUDIT.md", "PIT-BOOT-OVERSIZE"),
    ("PITGATE1-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("TEST-GUIDE.md", "BOOT_bytes = parsed_int × F"),
    ("TEST-GUIDE.md", "STOP all"),
    ("FD12BUILD-AUDIT.md", "BUILD PASS"),
    ("PIT-AUDIT.md", "no usable PIT dump on host"),
]

AUDIT_TOKENS = [
    "166e9b16",
    "166e9b1681b4465e3e829619feb18c0c58c8a820",
    "c674b55",
    "c674b55f",
    "c674b55fb20da3011b0b362d5526584d2ff22cdb",
    "05e684c9",
    "05e684c9c88101872cb9221e7a3dfe5c769779d7",
    "5e6dd26",
    "5e6dd2632961290f9612cbd513736c1de51dea1e",
    "240ce000",
    "240ce0004e26efe61e7883767b38ca3c11e7f55e",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "8908783616",
    "1466863616",
    "-131072",
    "8908914688",
    "1466994688",
    "8910110720",
    "1468190720",
    "8911831040",
    "1469911040",
    "8548110336",
    "1106190336",
    "363720704",
    "8564023296",
    "1122103296",
    "8928215040",
    "1486295040",
    "8938098688",
    "1496178688",
    "7441920000",
    "8910544896",
    "2026-12-12T02:02:56",
    "Census total: 202 lines",
    "SAFE-CONSISTENT: 202",
    "84/17/84/7/10",
    "CONTRADICTION: 0",
    "mu_basecore-8f10084c",
    "mu_basecore-89034cbb",
    "readlink=mu_basecore-89034cbb",
    "feeds count 2",
    "lexists=True",
    "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS",
    "FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE",
    "SYMLINK_CREATED=1",
    "FETCH_ATTEMPT=0",
    "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191",
    "GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0",
    "GENFW_SIZE=335784",
    "335784",
    "CHAIN-L2-GENFW-BINARY=PRESENT",
    "CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT",
    "GENFDS-IN-FOUND=PRESENT",
    "56034",
    "6664",
    "CHAIN-L4=PRESENT-BUILD",
    "CHAIN-L5=PASS-BUILD",
    "PASS-BUILD",
    "PASS-L5",
    "READINESS-CHAIN: PASS-L5",
    "READINESS-CHAIN: PRESENT-L1-L5",
    "CHAIN-L5-FD12=PRESENT-PASS",
    "READINESS-CHAIN: BLOCKED-L5",
    "BUILD PASS",
    "VERIFY_PASS=True",
    "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
    "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
    "descriptor count 89",
    "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa",
    "3145728",
    "descriptor count 87",
    "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
    "1564672",
    "1533952",
    "+30720",
    "Mu-a71-boot-r09rev.img",
    "Mu-a71-boot12-fd12.img",
    "byte_equal_to_built=True",
    "byte-equal",
    "FD12BUILD-AUDIT.md` PRESENT",
    "RELEASE17-AUDIT.md` PRESENT",
    "RELEASE16-AUDIT.md` PRESENT",
    "STATUS20-AUDIT.md` PRESENT",
    "WEBPIT1-AUDIT.md` PRESENT",
    "WEBPIT2-AUDIT.md` PRESENT",
    "PUSH97-AUDIT.md` PRESENT",
    "FACTOR-CONFLICT",
    "NO-EVIDENCE",
    "16384",
    "8388608",
    "67108864",
    "512 B vs 4096 B",
    "16384 * 512",
    "16384 * 4096",
    "SM-A715F",
    "blocks→bytes factor",
    "BLOCKER-REFINED: 1",
    "CHANGED: 0",
    "UNCHANGED: 7",
    "WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN",
    "DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY",
    "40e838ae56b27316456a81f3c0cc98d0a494d592",
    "TEST-GUIDE@HEAD",
    "acpi/HANGSYNTH18-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH19-AUDIT.md` PRESENT",
    "GUIDE38-AUDIT.md` PRESENT",
    "SHAFIX45-AUDIT.md` PRESENT",
    "TEST-GUIDE.md` gate-table token",
    "BOOT_bytes = parsed_int × F",
    "PITGATE1-AUDIT.md` PRESENT",
    "G2-NOT-LANDED",
    "PIT-BOOT-OVERSIZE",
    "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
    "DEVICE-GATE",
    "tmp/phase-flash-pit.txt",
    "size=389",
    "0 `Entry #` blocks",
    "BOOT-SIZE-NOT-FOUND",
    "no usable PIT dump on host",
    "Protocol initialisation failed",
    "no photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "user/device-gated",
    "522-526",
    "STOP all",
    "## Delta table",
    "## Device-gate",
    "## Build-chain",
    "## Git / tags",
    "## Disk",
    "## Harness / seed / cleanup",
    "1453 insertions(+)",
    "6 files",
]


def check(path):
    fails = []
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError as e:
        return [f"cannot read {path}: {e}"]
    for tok in AUDIT_TOKENS:
        if tok not in text:
            fails.append(f"missing audit token: {tok!r}")
    return fails


def source_checks():
    fails = []
    seen = {}
    for rel, tok in SOURCES:
        p = os.path.join(ROOT, rel)
        if rel not in seen:
            try:
                seen[rel] = os.path.getsize(p)
            except OSError as e:
                fails.append(f"cannot stat {rel}: {e}")
                seen[rel] = None
                continue
            print(f"SIZE {rel} {seen[rel]}")
            if seen[rel] > MAX:
                print(f"SKIP-WITH-TOKEN {rel} size={seen[rel]} >200KB")
        if seen[rel] is None or seen[rel] > MAX:
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        if tok not in text:
            fails.append(f"missing source token {tok!r} in {rel}")
    return fails


def live_checks():
    fails = []
    try:
        free = shutil.disk_usage(ROOT).free
        names = sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8 = os.path.join(FEEDS, "mu_basecore-8f10084c")
        target = os.readlink(p8) if os.path.islink(p8) else "-"
        gf = os.path.join(p8, "BaseTools/Source/C/bin/GenFw")
        gfs = os.path.join(p8, "BaseTools/Source/Python/GenFds/FfsInfStatement.py")
        sec = os.path.join(p8, "BaseTools/Source/Python/GenFds/Section.py")
        r09 = os.path.join(OUT, "Mu-a71-boot-r09rev.img")
        fd12 = os.path.join(OUT, "Mu-a71-boot12-fd12.img")
        out_imgs = sorted(n for n in os.listdir(OUT) if n.endswith(".img")) if os.path.isdir(OUT) else []
        sibs = {n: os.path.lexists(os.path.join(ROOT, n)) for n in
                ["STATUS20-AUDIT.md", "WEBPIT1-AUDIT.md", "WEBPIT2-AUDIT.md",
                 "RELEASE17-AUDIT.md", "RELEASE16-AUDIT.md", "PUSH96-AUDIT.md",
                 "PUSH97-AUDIT.md", "acpi/HANGSYNTH18-AUDIT.md", "acpi/HANGSYNTH19-AUDIT.md", "PITGATE1-AUDIT.md"]}
        pit_size = os.path.getsize(PIT) if os.path.lexists(PIT) else "-"
        pit_entries = "-"
        try:
            if os.path.lexists(PIT) and os.path.getsize(PIT) <= 4096:
                pit_entries = open(PIT, encoding="utf-8", errors="replace").read(4096).count("Entry #")
        except OSError:
            pit_entries = "-"
        tg_text = open(GUIDE, encoding="utf-8", errors="replace").read() if os.path.lexists(GUIDE) else ""
        tg_lines = tg_text.splitlines()
        tg_gate = [tg_lines[i] if i < len(tg_lines) else "-" for i in range(521, 526)]
        print(f"LIVE DF_FREE {free} (snapshot-only, not asserted) "
              f"FEEDS_COUNT {len(names)} FEEDS {names} "
              f"8f_lexists={os.path.lexists(p8)} 8f_islink={os.path.islink(p8)} "
              f"readlink={target} "
              f"GenFw_lexists={os.path.lexists(gf)} "
              f"GenFw_size={os.path.getsize(gf) if os.path.lexists(gf) else '-'} "
              f"Ffs={os.path.getsize(gfs) if os.path.lexists(gfs) else '-'} "
              f"Sec={os.path.getsize(sec) if os.path.lexists(sec) else '-'} "
              f"r09rev_lexists={os.path.lexists(r09)} "
              f"r09rev_size={os.path.getsize(r09) if os.path.lexists(r09) else '-'} "
              f"boot12fd12_lexists={os.path.lexists(fd12)} "
              f"boot12fd12_size={os.path.getsize(fd12) if os.path.lexists(fd12) else '-'} "
              f"PIT_GATE lexists={os.path.lexists(PIT)} size={pit_size} entry_count={pit_entries} "
              f"TG_GATE_LINES_522_526 {tg_gate!r} "
              f"SIBS_AT_SNAPSHOT_NOW {sibs} (snapshot-only, not asserted) "
              f"OUT_IMGS {out_imgs}")
        if names != ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]:
            fails.append(f"live feeds mismatch: {names!r}")
        if target != "mu_basecore-89034cbb":
            fails.append(f"live readlink mismatch: {target!r}")
        if not os.path.lexists(gf):
            fails.append("live GenFw via expected path absent")
        elif os.path.getsize(gf) != 335784:
            fails.append(f"live GenFw size mismatch: {os.path.getsize(gf)}")
        for fp, want in [(gfs, 56034), (sec, 6664)]:
            if not os.path.lexists(fp) or os.path.getsize(fp) != want:
                fails.append(f"live GenFds mismatch {fp}")
        for imgp, label in [(r09, "r09rev"), (fd12, "boot12-fd12")]:
            if not os.path.lexists(imgp):
                fails.append(f"live {label} img absent (listdir/stat)")
            elif os.path.getsize(imgp) != 1564672:
                fails.append(f"live {label} size mismatch: {os.path.getsize(imgp)}")
        if pit_size != 389 or pit_entries != 0:
            fails.append(f"live PIT gate expected size=389 entry_count=0 got size={pit_size} entry_count={pit_entries}")
        for tok in ("BOOT_bytes = parsed_int × F", "STOP all", "PIT-BOOT-OVERSIZE"):
            if tok not in tg_text:
                fails.append(f"live TEST-GUIDE gate token missing: {tok!r}")
    except Exception as e:
        fails.append(f"live check error: {e}")
    return fails


def main():
    seed = "--seed" in sys.argv
    target = AUDIT
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        target = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read()
        flipped = text.replace("PASS-L5", "PASS-LX")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token PASS-L5->PASS-LX in {target}")
    fails = check(target)
    if not seed:
        fails += source_checks()
        fails += live_checks()
    for f in fails:
        print(f"FAIL {f}")
    if seed:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if fails:
        print(f"RESULT FAIL ({len(fails)} fails)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
