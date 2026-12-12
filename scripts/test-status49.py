#!/usr/bin/env python3
"""STATUS49 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS49-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status49")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
GUIDE = os.path.join(ROOT, "TEST-GUIDE.md")
PHONE = os.path.join(ROOT, "PHONE-READY.md")
BISECT = os.path.join(ROOT, "BISECT-PROTOCOL.md")
OUTCOME = os.path.join(ROOT, "OUTCOME-AUDIT.md")
DOWNLOADS = "/home/signalss/Downloads"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE = "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."

SOURCES = [
    ("STATUS48-AUDIT.md", "8990281728"),
    ("STATUS48-AUDIT.md", "CHANGED: 2"),
    ("STATUS48-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("STATUS48-AUDIT.md", "c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d"),
    ("STATUS48-AUDIT.md", "2026-12-12T03:28:55+02:00"),
    ("RELEASE39-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE39-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("RELEASE39-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE39-AUDIT.md", "SPEC-CURRENT"),
    ("RELEASE38-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE38-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("RELEASE38-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE37-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE37-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("OUTCOMERC1-AUDIT.md", "OUTCOME-CURRENT"),
    ("OUTCOMERC1-AUDIT.md", "d49afff77607e5071d812178de04157ae1e52f20"),
    ("OUTCOMERC1-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("PUSH137-AUDIT.md", "d49afff77607e5071d812178de04157ae1e52f20"),
    ("PUSH137-AUDIT.md", "c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d"),
    ("PUSH137-AUDIT.md", "work: push136 record, status47, health66 clean, devsess5 spec-current, pitgate3 stop, hangsynth41"),
    ("PUSH136-AUDIT.md", "c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d"),
    ("PUSH136-AUDIT.md", "work: push135 record, release37, health65 clean, assets45, tmpimage35/37"),
    ("acpi/HANGSYNTH43-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH43-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("acpi/HANGSYNTH42-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH42-AUDIT.md", "DELTA-ROWS: 1"),
    ("acpi/HANGSYNTH41-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("PHONEREADY4-AUDIT.md", "RUNBOOK-CURRENT"),
    ("STOCKREADY2-AUDIT.md", "RUNBOOK-CURRENT"),
    ("STOCKREADY2-AUDIT.md", "STALE: 0"),
    ("PITGATE3-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("PITGATE3-AUDIT.md", "measured-dump-governs"),
    ("STOCK-READY.md", "SLOT-ORDER-PROVEN"),
    ("STOCK-READY.md", "SUPPLY-SOURCE-FOUND"),
    ("STOCK-READY.md", "CP-PRESENT: NO"),
    ("PHONE-READY.md", "AP-PRESENT: YES"),
    ("PHONE-READY.md", "_meta_OS13"),
    ("BISECT-PROTOCOL.md", "AP-PRESENT: YES"),
    ("BISECT-PROTOCOL.md", AP_META),
    ("BISECT-PROTOCOL.md", GATE_LINE),
    ("TEST-GUIDE.md", "APPLICABLE-4096"),
    ("TEST-GUIDE.md", "BOOT_bytes=67108864"),
    ("FD12BUILD-AUDIT.md", "BUILD PASS"),
    ("FD12BUILD-AUDIT.md", "853c87ce"),
    ("PIT-AUDIT.md", "no usable PIT dump on host"),
    ("WEBSTOCK1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("WEBSTOCK2-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
    ("STOCKZIP1-AUDIT.md", "CP-PRESENT: NO"),
    ("STOCKZIP1-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"),
    ("OUTCOME-AUDIT.md", "PRESENT (landed, 48 lines)"),
    ("OUTCOME-AUDIT.md", "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"),
]

AUDIT_TOKENS = [
    "d49afff7",
    "d49afff",
    "d49afff77607e5071d812178de04157ae1e52f20",
    "c7a74b76",
    "c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d",
    "21f52228",
    "21f52228c47fe68576884334584304d372cc4968",
    "ce99d7d2",
    "ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618",
    "work: push136 record, status47, health66 clean, devsess5 spec-current, pitgate3 stop, hangsynth41",
    "work: push135 record, release37, health65 clean, assets45, tmpimage35/37",
    "work: push134 record, status46, release36, assets46/47, tmpimage36",
    "12 files changed, 3218 insertions(+)",
    "10 files changed, 2443 insertions(+)",
    "12 files changed, 3401 insertions(+)",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "ls-remote origin HEAD = d49afff77607e5071d812178de04157ae1e52f20",
    "0 0",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "8980123648",
    "1538203648",
    "-10158080",
    "8990281728",
    "1548361728",
    "-10153984",
    "-9150464",
    "-9134080",
    "-19922944",
    "-31879168",
    "-42684416",
    "8989274112",
    "1547354112",
    "8989257728",
    "1547337728",
    "8990277632",
    "1548357632",
    "9000046592",
    "1558126592",
    "8999718912",
    "1557798912",
    "9012002816",
    "1570082816",
    "9022808064",
    "1580888064",
    "9029619712",
    "1587699712",
    "9041825792",
    "1599905792",
    "9059377152",
    "1617457152",
    "7441920000",
    "8111595520",
    "8804466688",
    "2026-12-12T03:32:54+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T21:56:52+02:00",
    "16.89",
    "16.90",
    "18.40",
    "16:53",
    "18:23",
    "60822",
    "60836",
    "66237",
    "1366644356",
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
    "RELEASE37-AUDIT.md` PRESENT",
    "RELEASE38-AUDIT.md` PRESENT",
    "RELEASE39-AUDIT.md` PRESENT",
    "DEVSESS5-AUDIT.md` PRESENT",
    "STATUS47-AUDIT.md` PRESENT",
    "STATUS48-AUDIT.md` PRESENT",
    "PUSH136-AUDIT.md` PRESENT",
    "PUSH137-AUDIT.md` PRESENT",
    "PITGATE3-AUDIT.md` PRESENT",
    "OUTCOMERC1-AUDIT.md` PRESENT",
    "PHONEREADY4-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH41-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH42-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH43-AUDIT.md` PRESENT",
    "OUTCOME@HEAD",
    "74611f380e021ed249bc37bda2df85a14659f77d",
    "83453b3c956930809b99caa682c316513178233e",
    "PRESENT (landed, 48 lines)",
    "DECISION-ROWS: 27",
    "OUTCOME-CURRENT",
    "RUNBOOK-CURRENT",
    "SPEC-CURRENT",
    "PHOTO-CURRENT",
    "DELTA-ROWS: 1",
    "DELTA-ROWS: 3",
    "1953befa2a331ecf11a21f11f513eff956205fe3",
    "0c4f678d3deea7d79aa92280b68e416903f8e75c",
    "a53d838467c59777db39af1beebf2a6fb5510557",
    "bdc8512f8e3482f7e1c735caa514d038946376c6",
    "TEST-GUIDE@HEAD",
    "STOCK-READY@HEAD",
    "PHONE-READY@HEAD",
    "BISECT@HEAD",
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
    "stock AP is absent",
    "stock AP present",
    AP_META,
    "5853721210",
    "FACTOR-CONFLICT",
    "APPLICABLE-4096",
    "16384",
    "8388608",
    "67108864",
    "SM-A715F",
    "MemoryBaseAddress=",
    "BLOCKER-REFINED: 0",
    "CHANGED: 0",
    "UNCHANGED: 7",
    "tmp/phase-flash-pit.txt",
    "size=389",
    "0 `Entry #` blocks",
    "BOOT-SIZE-NOT-FOUND",
    "measured-dump-governs",
    "no usable PIT dump on host",
    "Protocol initialisation failed",
    "no photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "size-GO ≠ flash GO",
    "user/device-gated",
    "user-supply gated",
    "source found",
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
                ["STATUS48-AUDIT.md", "RELEASE39-AUDIT.md", "OUTCOMERC1-AUDIT.md", "PUSH137-AUDIT.md",
                 "PUSH136-AUDIT.md", "PITGATE3-AUDIT.md", "DEVSESS5-AUDIT.md",
                 "acpi/HANGSYNTH41-AUDIT.md", "acpi/HANGSYNTH42-AUDIT.md", "acpi/HANGSYNTH43-AUDIT.md"]}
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
        bi_text = open(BISECT, encoding="utf-8", errors="replace").read() if os.path.lexists(BISECT) else ""
        bi_lines = len(bi_text.splitlines())
        print(f"BISECT_LIVE lines={bi_lines} AP_YES={bi_text.count('AP-PRESENT: YES')} STALE_ABSENT={bi_text.count('stock AP is absent')} META={bi_text.count(AP_META)}")
        if bi_lines != 543:
            fails.append(f"live BISECT-PROTOCOL GUIDE45 lines expected 543 got {bi_lines}")
        for tok in ("AP-PRESENT: YES", "stock AP present", AP_META, "5853721210", GATE_LINE):
            if tok not in bi_text:
                fails.append(f"live BISECT GUIDE45 token missing: {tok!r}")
        for tok in ("stock AP is absent", "present locally yet", "Until it arrives"):
            if tok in bi_text:
                fails.append(f"live BISECT stale token still present: {tok!r}")
        oc_text = open(OUTCOME, encoding="utf-8", errors="replace").read() if os.path.lexists(OUTCOME) else ""
        oc_lines = len(oc_text.splitlines())
        print(f"OUTCOME_LIVE lines={oc_lines} DROWS={oc_text.count('DECISION-ROWS: 27')} N67108864={oc_text.count('67108864')}")
        if oc_lines != 189:
            fails.append(f"live OUTCOME lines expected 189 got {oc_lines}")
        for tok in ("PRESENT (landed, 48 lines)", "DECISION-ROWS: 27", "out/Mu-a71-boot12-fd12.img", "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "1564672"):
            if tok not in oc_text:
                fails.append(f"live OUTCOME GUIDE46 token missing: {tok!r}")
        if oc_text.count("67108864") != 0:
            fails.append("live OUTCOME 67108864 expected absent")
        if "PRESENT (landed, 37 lines)" in oc_text:
            fails.append("live OUTCOME stale 37 lines token present")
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
