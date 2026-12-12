#!/usr/bin/env python3
"""STATUS37 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS37-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status37")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
GUIDE = os.path.join(ROOT, "TEST-GUIDE.md")
DOWNLOADS = "/home/signalss/Downloads"

SOURCES = [
    ("STATUS36-AUDIT.md", "8786837504"),
    ("STATUS36-AUDIT.md", "CLAIMS: 13"),
    ("STATUS36-AUDIT.md", "CHANGED: 2"),
    ("STATUS36-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("STATUS36-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("STATUS36-AUDIT.md", "77aab12020539101096e68872dcdd302ceebc2d6"),
    ("RELEASE28-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE28-AUDIT.md", "CHANGED: 0"),
    ("RELEASE28-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("RELEASE28-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE28-AUDIT.md", "CHAIN-STATE-CHANGED: 0"),
    ("RELEASE28-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
    ("RELEASE27-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE27-AUDIT.md", "CHANGED: 0"),
    ("RELEASE27-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("RELEASE27-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("acpi/HANGSYNTH32-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH32-AUDIT.md", "DELTA-ROWS: 1"),
    ("acpi/HANGSYNTH32-AUDIT.md", "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2"),
    ("acpi/HANGSYNTH32-AUDIT.md", "D32-01"),
    ("SHAFIX50-AUDIT.md", "FIXED"),
    ("SHAFIX50-AUDIT.md", "SUPPLY-SOURCE-FOUND"),
    ("SHAFIX50-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("SHAFIX50-AUDIT.md", "GUIDE43"),
    ("GUIDE43-AUDIT.md", "SUPPLY-SOURCE-FOUND"),
    ("GUIDE43-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("GUIDE43-AUDIT.md", "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"),
    ("WEBSTOCK2-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
    ("WEBSTOCK2-AUDIT.md", "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"),
    ("WEBSTOCK2-AUDIT.md", "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"),
    ("WEBSTOCK2-AUDIT.md", "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"),
    ("acpi/HANGSYNTH31-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH31-AUDIT.md", "DELTA-ROWS: 1"),
    ("acpi/HANGSYNTH31-AUDIT.md", "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2"),
    ("acpi/HANGSYNTH31-AUDIT.md", "D31-01"),
    ("acpi/HANGSYNTH30-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH30-AUDIT.md", "DELTA-ROWS: 1"),
    ("acpi/HANGSYNTH30-AUDIT.md", "D30-01"),
    ("acpi/HANGSYNTH29-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH29-AUDIT.md", "D29-01"),
    ("STOCKSESS2-AUDIT.md", "SPEC-CURRENT"),
    ("STOCKSESS2-AUDIT.md", "STALE: 0"),
    ("STOCKSESS2-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("STOCKSESS2-AUDIT.md", "CP/CSC user-supply-needed"),
    ("STOCKSESS2-AUDIT.md", "A715FXXSBDXB1"),
    ("STOCKSESS1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("STOCKSESS1-AUDIT.md", "CP-PRESENT: NO"),
    ("STOCKSESS1-AUDIT.md", "CP/CSC user-supply-needed"),
    ("STOCKSESS1-AUDIT.md", "A715FXXSBDXB1"),
    ("PUSH115-AUDIT.md", "89853522153b77d73100e099cfa066f9b43da329"),
    ("PUSH116-AUDIT.md", "77aab12020539101096e68872dcdd302ceebc2d6"),
    ("RELEASE26-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE26-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("DEVSESS2-AUDIT.md", "SPEC-CURRENT"),
    ("STOCKZIP1-AUDIT.md", "CP-PRESENT: NO"),
    ("STOCKZIP1-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"),
    ("WEBSTOCK1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("STOCK-READY.md", "SLOT-ORDER-PROVEN"),
    ("STOCK-READY.md", "SUPPLY-SOURCE-FOUND"),
    ("STOCK-READY.md", "WEBSTOCK2"),
    ("STOCK-READY.md", "CP-PRESENT: NO"),
    ("STOCK-READY.md", "slot readiness 2/4"),
    ("WEBPIT3-AUDIT.md", "APPLICABLE-4096"),
    ("WEBPIT3-AUDIT.md", "67108864"),
    ("PITGATE1-AUDIT.md", "BOOT_bytes = parsed_int × F"),
    ("TEST-GUIDE.md", "APPLICABLE-4096"),
    ("TEST-GUIDE.md", "BOOT_bytes=67108864"),
    ("FD12BUILD-AUDIT.md", "BUILD PASS"),
    ("FD12BUILD-AUDIT.md", "853c87ce"),
    ("PIT-AUDIT.md", "no usable PIT dump on host"),
]

AUDIT_TOKENS = [
    "d70d53a",
    "d70d53af101727418b31ff8ac7774d4b31f17714",
    "77aab120",
    "77aab12020539101096e68872dcdd302ceebc2d6",
    "89853522",
    "89853522153b77d73100e099cfa066f9b43da329",
    "379080ff",
    "379080ff2e25b7c17c1b809ffc3fecaefa3c7af5",
    "work: guide43 CP/CSC supply fold, webstock2 supply-found, release27, health50 clean, hangsynth30, push115 record",
    "work: push114 record, release26, stocksess1, hangsynth29 devsess2, assets27, tmpimage15",
    "15 files changed, 3247 insertions(+), 1 deletion(-)",
    "12 files changed, 3001 insertions(+)",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "8777355264",
    "1335435264",
    "-9482240",
    "8786837504",
    "1344917504",
    "8777351168",
    "1335431168",
    "-4096",
    "8794652672",
    "1352732672",
    "8780759040",
    "1338839040",
    "8799911936",
    "1357991936",
    "8111595520",
    "8804466688",
    "8488845312",
    "1046925312",
    "8796659712",
    "1354739712",
    "8818298880",
    "1376378880",
    "8832253952",
    "1390333952",
    "8838713344",
    "1396793344",
    "8842424320",
    "1400504320",
    "7441920000",
    "2026-12-12T02:48:28+02:00",
    "BOOT_bytes=67108864",
    "mu_basecore-8f10084c",
    "mu_basecore-89034cbb",
    "readlink=mu_basecore-89034cbb",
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
    "READINESS-CHAIN: PASS-L5",
    "READINESS-CHAIN: PRESENT-L1-L5",
    "CHAIN-STATE-CHANGED: 0",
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
    "FD12BUILD-AUDIT.md` PRESENT",
    "RELEASE28-AUDIT.md` PRESENT",
    "RELEASE27-AUDIT.md` PRESENT",
    "RELEASE26-AUDIT.md` PRESENT",
    "STATUS36-AUDIT.md` PRESENT",
    "GUIDE43-AUDIT.md` PRESENT",
    "WEBSTOCK2-AUDIT.md` PRESENT",
    "SHAFIX50-AUDIT.md` PRESENT",
    "GUIDE42-AUDIT.md` PRESENT",
    "DEVSESS2-AUDIT.md` PRESENT",
    "PUSH115-AUDIT.md` PRESENT",
    "PUSH116-AUDIT.md` PRESENT",
    "PUSH112-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH32-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH31-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH30-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH29-AUDIT.md` PRESENT",
    "STOCKSESS2-AUDIT.md` PRESENT",
    "STOCKSESS1-AUDIT.md` PRESENT",
    "STOCKZIP1-AUDIT.md` PRESENT",
    "WEBSTOCK1-AUDIT.md` PRESENT",
    "WEBPIT3-AUDIT.md` PRESENT",
    "SPEC-CURRENT",
    "STALE: 0",
    "STOCK-READY@HEAD",
    "Stock-restore slot-order",
    "SLOT-ORDER-PROVEN",
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
    "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND",
    "SUPPLY-SOURCE-FOUND",
    "WEBSTOCK2",
    "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "user download same-package needed",
    "BL-PRESENT: YES",
    "AP-PRESENT: YES",
    "CP-PRESENT: NO",
    "CSC-PRESENT: NO",
    "HOME_CSC-PRESENT: NO",
    "DL_CP_CSC_DXB1_COUNT=0",
    "slot readiness 2/4",
    "A715FXXSBDXB1",
    "CP/CSC user-supply-needed",
    "DELTA-ROWS: 1",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "D32-01",
    "D31-01",
    "D30-01",
    "FACTOR-CONFLICT",
    "APPLICABLE-4096",
    "16384",
    "8388608",
    "67108864",
    "SM-A715F",
    "1517568",
    "MemoryBaseAddress=",
    "heimdall detect",
    "no reboot command",
    "BLOCKER-REFINED: 1",
    "BLOCKER-REFINED: 0",
    "CHANGED: 0",
    "UNCHANGED: 7",
    "WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN",
    "0c4f678d3deea7d79aa92280b68e416903f8e75c",
    "a53d838467c59777db39af1beebf2a6fb5510557",
    "8cf0ab8693b3a89357ec175f427c8f63dba4ce9a",
    "60e559315bb38c9684d2e0e8a717f781e1b59ab4",
    "TEST-GUIDE@HEAD",
    "applicable YES",
    "PITGATE1-AUDIT.md` PRESENT",
    "BOOT_bytes = parsed_int × F",
    "G2-NOT-LANDED",
    "PIT-BOOT-OVERSIZE",
    "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
    "tmp/phase-flash-pit.txt",
    "size=389",
    "0 `Entry #` blocks",
    "BOOT-SIZE-NOT-FOUND",
    "no usable PIT dump on host",
    "Protocol initialisation failed",
    "no photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "size-GO ≠ flash GO",
    "user/device-gated",
    "user-supply gated",
    "## Delta table",
    "## Device-gate",
    "## Build-chain",
    "## Git / tags",
    "## Disk",
    "## Release gates",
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
        sibs = {n: os.path.lexists(os.path.join(ROOT, n)) for n in
                ["STATUS36-AUDIT.md", "RELEASE28-AUDIT.md", "RELEASE27-AUDIT.md",
                 "acpi/HANGSYNTH32-AUDIT.md", "SHAFIX50-AUDIT.md", "GUIDE43-AUDIT.md", "WEBSTOCK2-AUDIT.md",
                 "PUSH116-AUDIT.md", "PUSH115-AUDIT.md", "RELEASE26-AUDIT.md",
                 "acpi/HANGSYNTH31-AUDIT.md", "acpi/HANGSYNTH30-AUDIT.md", "DEVSESS2-AUDIT.md"]}
        pit_size = os.path.getsize(PIT) if os.path.lexists(PIT) else "-"
        pit_entries = "-"
        try:
            if os.path.lexists(PIT) and os.path.getsize(PIT) <= 4096:
                pit_entries = open(PIT, encoding="utf-8", errors="replace").read(4096).count("Entry #")
        except OSError:
            pit_entries = "-"
        print(f"LIVE DF_FREE {free} (snapshot-only, not asserted) "
              f"FEEDS_COUNT {len(names)} FEEDS {names} "
              f"8f_islink={os.path.islink(p8)} readlink={target} "
              f"GenFw_size={os.path.getsize(gf) if os.path.lexists(gf) else '-'} "
              f"Ffs={os.path.getsize(gfs) if os.path.lexists(gfs) else '-'} "
              f"Sec={os.path.getsize(sec) if os.path.lexists(sec) else '-'} "
              f"r09rev_size={os.path.getsize(r09) if os.path.lexists(r09) else '-'} "
              f"boot12fd12_size={os.path.getsize(fd12) if os.path.lexists(fd12) else '-'} "
              f"PIT_GATE lexists={os.path.lexists(PIT)} size={pit_size} entry_count={pit_entries} "
              f"SIBS_AT_SNAPSHOT_NOW {sibs} (snapshot-only, not asserted)")
        if names != ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]:
            fails.append(f"live feeds mismatch: {names!r}")
        if target != "mu_basecore-89034cbb":
            fails.append(f"live readlink mismatch: {target!r}")
        if not os.path.lexists(gf) or os.path.getsize(gf) != 335784:
            fails.append("live GenFw via expected path mismatch")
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
        tg_text = open(GUIDE, encoding="utf-8", errors="replace").read() if os.path.lexists(GUIDE) else ""
        for tok in ("BOOT_bytes = parsed_int × F", "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864"):
            if tok not in tg_text:
                fails.append(f"live TEST-GUIDE gate token missing: {tok!r}")
        sr_path = os.path.join(ROOT, "STOCK-READY.md")
        sr_text = open(sr_path, encoding="utf-8", errors="replace").read() if os.path.lexists(sr_path) else ""
        if "SLOT-ORDER-PROVEN" not in sr_text:
            fails.append("live STOCK-READY slot-order token missing")
        for tok in ("CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO", "slot readiness 2/4", "SUPPLY-SOURCE-FOUND", "WEBSTOCK2"):
            if tok not in sr_text:
                fails.append(f"live STOCK-READY CP/CSC token missing: {tok!r}")
        dl_names = os.listdir(DOWNLOADS) if os.path.isdir(DOWNLOADS) else []
        dl_cpcsc = [n for n in dl_names if n.startswith(("CP_", "CSC_", "HOME_CSC_")) and "A715FXXSBDXB1" in n]
        print(f"DL_CP_CSC_DXB1_COUNT={len(dl_cpcsc)}")
        if dl_cpcsc:
            fails.append(f"live Downloads CP/CSC DXB1 unexpected present: {dl_cpcsc!r}")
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
        flipped = text.replace("SLOT-ORDER-PROVEN", "SLOT-ORDER-UNKNOWN")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token SLOT-ORDER-PROVEN->SLOT-ORDER-UNKNOWN in {target}")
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
