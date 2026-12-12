#!/usr/bin/env python3
"""STATUS41 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS41-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status41")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
GUIDE = os.path.join(ROOT, "TEST-GUIDE.md")
PHONE = os.path.join(ROOT, "PHONE-READY.md")
DOWNLOADS = "/home/signalss/Downloads"

SOURCES = [
    ("STATUS40-AUDIT.md", "9063702528"),
    ("STATUS40-AUDIT.md", "CLAIMS: 13"),
    ("STATUS40-AUDIT.md", "CHANGED: 2"),
    ("STATUS40-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("STATUS40-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("STATUS40-AUDIT.md", "d588535fab70649c2aecb8de506a7b6cf8a80d44"),
    ("RELEASE31-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE31-AUDIT.md", "CHANGED: 0"),
    ("RELEASE31-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("RELEASE31-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE31-AUDIT.md", "CHAIN-STATE-CHANGED: 0"),
    ("RELEASE31-AUDIT.md", "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"),
    ("RELEASE30-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE30-AUDIT.md", "CHANGED: 0"),
    ("RELEASE30-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("RELEASE30-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE30-AUDIT.md", "CHAIN-STATE-CHANGED: 0"),
    ("RELEASE29-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE29-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("acpi/HANGSYNTH35-AUDIT.md", "HANGSYNTH35-AUDIT"),
    ("acpi/HANGSYNTH35-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH35-AUDIT.md", "DELTA-ROWS: 2"),
    ("acpi/HANGSYNTH35-AUDIT.md", "D35-01"),
    ("acpi/HANGSYNTH35-AUDIT.md", "D35-02"),
    ("acpi/HANGSYNTH35-AUDIT.md", "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2"),
    ("acpi/HANGSYNTH34-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH34-AUDIT.md", "DELTA-ROWS: 1"),
    ("acpi/HANGSYNTH34-AUDIT.md", "D34-01"),
    ("DEVSESS3-AUDIT.md", "SPEC-CURRENT"),
    ("DEVSESS3-AUDIT.md", "0 stale"),
    ("DEVSESS3-AUDIT.md", "d588535fab70649c2aecb8de506a7b6cf8a80d44"),
    ("DEVSESS3-AUDIT.md", "RUNBOOK-CURRENT"),
    ("DEVSESS3-AUDIT.md", "389B"),
    ("PUSH121-AUDIT.md", "7e0be3d9ba2eb95cd1dd5998d82441c3dded0982"),
    ("PUSH121-AUDIT.md", "d588535fab70649c2aecb8de506a7b6cf8a80d44"),
    ("PUSH121-AUDIT.md", "work: push120 record, status38/39, release30 pitgate2, health55 clean, assets34"),
    ("PUSH121-AUDIT.md", "241394"),
    ("SHAFIX51-AUDIT.md", "LIVE-GUARD"),
    ("SHAFIX51-AUDIT.md", "7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23"),
    ("PUSH120-AUDIT.md", "d588535fab70649c2aecb8de506a7b6cf8a80d44"),
    ("PUSH120-AUDIT.md", "7c05f151f2e9d278df7400ed230eb3ccae8faa78"),
    ("GUIDE44-AUDIT.md", "SUPPLY-SOURCE-FOUND"),
    ("GUIDE44-AUDIT.md", "AP-PRESENT: YES"),
    ("GUIDE44-AUDIT.md", "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"),
    ("GUIDE44-AUDIT.md", "_meta_OS13"),
    ("PHONEREADY2-AUDIT.md", "RUNBOOK-STALE"),
    ("PHONEREADY2-AUDIT.md", "SPEC-CURRENT"),
    ("PUSH119-AUDIT.md", "7c05f151f2e9d278df7400ed230eb3ccae8faa78"),
    ("SHAFIX50-AUDIT.md", "FIXED"),
    ("GUIDE43-AUDIT.md", "SUPPLY-SOURCE-FOUND"),
    ("GUIDE43-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("WEBSTOCK2-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
    ("WEBSTOCK2-AUDIT.md", "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"),
    ("WEBSTOCK2-AUDIT.md", "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"),
    ("WEBSTOCK2-AUDIT.md", "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"),
    ("STOCKSESS2-AUDIT.md", "SPEC-CURRENT"),
    ("STOCKSESS2-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("STOCKSESS2-AUDIT.md", "CP/CSC user-supply-needed"),
    ("STOCKSESS1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("DEVSESS2-AUDIT.md", "SPEC-CURRENT"),
    ("STOCKZIP1-AUDIT.md", "CP-PRESENT: NO"),
    ("STOCKZIP1-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"),
    ("WEBSTOCK1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("STOCK-READY.md", "SLOT-ORDER-PROVEN"),
    ("STOCK-READY.md", "SUPPLY-SOURCE-FOUND"),
    ("STOCK-READY.md", "CP-PRESENT: NO"),
    ("STOCK-READY.md", "slot readiness 2/4"),
    ("PHONE-READY.md", "SUPPLY-SOURCE-FOUND"),
    ("PHONE-READY.md", "AP-PRESENT: YES"),
    ("PHONE-READY.md", "_meta_OS13"),
    ("PHONE-READY.md", "5853721210"),
    ("PHONE-READY.md", "CP-PRESENT: NO"),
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
    "7e0be3d9",
    "7e0be3d9ba2eb95cd1dd5998d82441c3dded0982",
    "d588535f",
    "d588535fab70649c2aecb8de506a7b6cf8a80d44",
    "7c05f151",
    "7c05f151f2e9d278df7400ed230eb3ccae8faa78",
    "work: push120 record, status38/39, release30 pitgate2, health55 clean, assets34",
    "work: guide44 phone-ready S1/S2 fold, phoneready2 stale list, release29, hangsynth33, assets33, push119 record",
    "12 files changed, 3940 insertions(+)",
    "13 files changed, 3056 insertions(+), 5 deletions(-)",
    "241394",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "9059377152",
    "1617457152",
    "-4325376",
    "9059045376",
    "1617125376",
    "-331776",
    "9063702528",
    "1621782528",
    "8768638976",
    "1326718976",
    "8775995392",
    "1334075392",
    "9063690240",
    "1621770240",
    "8777355264",
    "1335435264",
    "8786837504",
    "1344917504",
    "8794652672",
    "1352732672",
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
    "2026-12-12T02:58:12+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T21:56:52+02:00",
    "17.47",
    "17.48",
    "18.98",
    "17:28",
    "18:58",
    "1366644356",
    "8911900672",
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
    "RELEASE31-AUDIT.md` PRESENT",
    "RELEASE30-AUDIT.md` PRESENT",
    "RELEASE29-AUDIT.md` PRESENT",
    "RELEASE28-AUDIT.md` PRESENT",
    "STATUS40-AUDIT.md` PRESENT",
    "GUIDE44-AUDIT.md` PRESENT",
    "GUIDE43-AUDIT.md` PRESENT",
    "WEBSTOCK2-AUDIT.md` PRESENT",
    "SHAFIX51-AUDIT.md` PRESENT",
    "SHAFIX50-AUDIT.md` PRESENT",
    "GUIDE42-AUDIT.md` PRESENT",
    "DEVSESS3-AUDIT.md` PRESENT",
    "DEVSESS2-AUDIT.md` PRESENT",
    "PUSH121-AUDIT.md` PRESENT",
    "PUSH122-AUDIT.md` ABSENT",
    "PUSH120-AUDIT.md` PRESENT",
    "PUSH119-AUDIT.md` PRESENT",
    "PUSH118-AUDIT.md` PRESENT",
    "PHONEREADY2-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH35-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH34-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH33-AUDIT.md` PRESENT",
    "STOCKSESS2-AUDIT.md` PRESENT",
    "STOCKSESS1-AUDIT.md` PRESENT",
    "STOCKZIP1-AUDIT.md` PRESENT",
    "WEBSTOCK1-AUDIT.md` PRESENT",
    "WEBPIT3-AUDIT.md` PRESENT",
    "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "bdc8512f8e3482f7e1c735caa514d038946376c6",
    "SPEC-CURRENT",
    "0 stale",
    "STALE: 0",
    "RUNBOOK-STALE(list)",
    "RUNBOOK-CURRENT",
    "STOCK-READY@HEAD",
    "PHONE-READY@HEAD",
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
    "It is not present locally yet",
    "DELTA-ROWS: 2",
    "DELTA-ROWS: 1",
    "D35-01",
    "D35-02",
    "D34-01",
    "D33-01",
    "D33-02",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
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
    "source found",
    "7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23",
    "LIVE-GUARD",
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
                ["STATUS40-AUDIT.md", "RELEASE31-AUDIT.md", "RELEASE30-AUDIT.md", "acpi/HANGSYNTH35-AUDIT.md",
                 "DEVSESS3-AUDIT.md", "PUSH121-AUDIT.md", "PUSH122-AUDIT.md", "SHAFIX51-AUDIT.md", "PUSH120-AUDIT.md", "GUIDE44-AUDIT.md", "PUSH119-AUDIT.md",
                 "PHONEREADY2-AUDIT.md", "RELEASE29-AUDIT.md"]}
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
        sr_text = open(os.path.join(ROOT, "STOCK-READY.md"), encoding="utf-8", errors="replace").read() if os.path.lexists(os.path.join(ROOT, "STOCK-READY.md")) else ""
        if "SLOT-ORDER-PROVEN" not in sr_text:
            fails.append("live STOCK-READY slot-order token missing")
        for tok in ("CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO", "slot readiness 2/4", "SUPPLY-SOURCE-FOUND", "WEBSTOCK2"):
            if tok not in sr_text:
                fails.append(f"live STOCK-READY CP/CSC token missing: {tok!r}")
        ph_text = open(PHONE, encoding="utf-8", errors="replace").read() if os.path.lexists(PHONE) else ""
        ph_lines = len(ph_text.splitlines())
        print(f"PHONE_LIVE lines={ph_lines} AP_YES={ph_text.count('AP-PRESENT: YES')} STALE={ph_text.count('It is not present locally yet')}")
        if ph_lines != 52:
            fails.append(f"live PHONE-READY GUIDE44 lines expected 52 got {ph_lines}")
        for tok in ("SUPPLY-SOURCE-FOUND", "WEBSTOCK2", "AP-PRESENT: YES", "_meta_OS13", "5853721210", "CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO", "slot readiness 2/4"):
            if tok not in ph_text:
                fails.append(f"live PHONE-READY GUIDE44 token missing: {tok!r}")
        if "It is not present locally yet" in ph_text:
            fails.append("live PHONE-READY stale AP-absent token still present")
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
