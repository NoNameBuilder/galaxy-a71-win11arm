#!/usr/bin/env python3
"""STATUS19 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS19-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status19")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
GUIDE = os.path.join(ROOT, "TEST-GUIDE.md")

SOURCES = [
    ("STATUS18-AUDIT.md", "8911831040"),
    ("STATUS18-AUDIT.md", "05e684c9c88101872cb9221e7a3dfe5c769779d7"),
    ("STATUS18-AUDIT.md", "CLAIMS: 13"),
    ("STATUS18-AUDIT.md", "CHANGED: 2"),
    ("STATUS18-AUDIT.md", "CHAIN-L5=PASS-BUILD"),
    ("DISKGROWTH1-AUDIT.md", "8914292736"),
    ("DISKGROWTH1-AUDIT.md", "377024512"),
    ("DISKGROWTH1-AUDIT.md", "358154240"),
    ("DISKGROWTH1-AUDIT.md", "18870272"),
    ("WEBPIT1-AUDIT.md", "NO-EVIDENCE"),
    ("WEBPIT1-AUDIT.md", "16384"),
    ("WEBPIT1-AUDIT.md", "SM-A715F"),
    ("WEBPIT1-AUDIT.md", "1564672"),
    ("RELEASE15-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE15-AUDIT.md", "CHANGED: 0"),
    ("RELEASE15-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("RELEASE15-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE15-AUDIT.md", "G2-NOT-LANDED"),
    ("RELEASE15-AUDIT.md", "PIT-BOOT-OVERSIZE"),
    ("acpi/HANGSYNTH17-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH17-AUDIT.md", "WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN"),
    ("acpi/HANGSYNTH17-AUDIT.md", "DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY"),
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
    "05e684c",
    "05e684c9c88101872cb9221e7a3dfe5c769779d7",
    "5e6dd26",
    "5e6dd2632961290f9612cbd513736c1de51dea1e",
    "240ce00",
    "240ce000",
    "240ce0004e26efe61e7883767b38ca3c11e7f55e",
    "f64ad2cf",
    "f64ad2cf3942f5dcb5a7256470c5e753de25d4d5",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 1",
    "UNCHANGED: 12",
    "8910110720",
    "1468190720",
    "-1720320",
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
    "8914292736",
    "8912592896",
    "8556138496",
    "377024512",
    "358154240",
    "18870272",
    "934130335",
    "TRANSIENT",
    "1677721600",
    "2026-12-12T01:57:13",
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
    "BOARD_EDIT=1",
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
    "853c87ce",
    "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
    "5b82dc20",
    "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
    "descriptor count 89",
    "36a8fc07",
    "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa",
    "3145728",
    "descriptor count 87",
    "10cd638f",
    "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
    "1564672",
    "1533952",
    "+30720",
    "Mu-a71-boot-r09rev.img",
    "Mu-a71-boot12-fd12.img",
    "byte_equal_to_built=True",
    "byte-equal",
    "FD12BUILD-AUDIT.md` PRESENT",
    "RELEASE15-AUDIT.md` PRESENT",
    "RELEASE14-AUDIT.md` PRESENT",
    "STATUS18-AUDIT.md` PRESENT",
    "DISKGROWTH1-AUDIT.md` PRESENT",
    "WEBPIT1-AUDIT.md` PRESENT",
    "PUSH96-AUDIT.md` ABSENT",
    "NO-EVIDENCE",
    "16384",
    "SM-A715F",
    "BLOCKER-REFINED: 0",
    "CHANGED: 0",
    "WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN",
    "DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY",
    "40e838ae56b27316456a81f3c0cc98d0a494d592",
    "TEST-GUIDE@HEAD",
    "acpi/HANGSYNTH17-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH16-AUDIT.md` PRESENT",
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
                ["STATUS18-AUDIT.md", "DISKGROWTH1-AUDIT.md", "WEBPIT1-AUDIT.md",
                 "RELEASE15-AUDIT.md", "RELEASE14-AUDIT.md", "PUSH96-AUDIT.md",
                 "acpi/HANGSYNTH17-AUDIT.md", "PITGATE1-AUDIT.md"]}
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
