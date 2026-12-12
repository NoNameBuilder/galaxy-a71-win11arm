#!/usr/bin/env python3
"""STATUS34 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS34-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status34")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
GUIDE = os.path.join(ROOT, "TEST-GUIDE.md")
DOWNLOADS = "/home/signalss/Downloads"

SOURCES = [
    ("STATUS33-AUDIT.md", "2bc972ca1fc2d0df02424020ba29d56ebafee0e0"),
    ("STATUS33-AUDIT.md", "8796659712"),
    ("STATUS33-AUDIT.md", "CLAIMS: 13"),
    ("STATUS33-AUDIT.md", "CHANGED: 2"),
    ("STATUS33-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("STATUS33-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE25-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE25-AUDIT.md", "CHANGED: 0"),
    ("RELEASE25-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("RELEASE25-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE25-AUDIT.md", "CHAIN-STATE-CHANGED: 0"),
    ("acpi/HANGSYNTH29-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH29-AUDIT.md", "DELTA-ROWS: 1"),
    ("acpi/HANGSYNTH29-AUDIT.md", "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2"),
    ("acpi/HANGSYNTH29-AUDIT.md", "D29-01"),
    ("STOCKSESS1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("STOCKSESS1-AUDIT.md", "CP-PRESENT: NO"),
    ("STOCKSESS1-AUDIT.md", "CSC-PRESENT: NO"),
    ("STOCKSESS1-AUDIT.md", "CP/CSC user-supply-needed"),
    ("STOCKSESS1-AUDIT.md", "A715FXXSBDXB1"),
    ("PUSH112-AUDIT.md", "2bc972ca1fc2d0df02424020ba29d56ebafee0e0"),
    ("PUSH112-AUDIT.md", "b6042383062a6455b8b85cbc05b0f2b918824f1a"),
    ("DEVSESS2-AUDIT.md", "SPEC-CURRENT"),
    ("DEVSESS2-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("SHAFIX49-AUDIT.md", "GUIDE42 L40 verbatim live"),
    ("SHAFIX49-AUDIT.md", "RESULT PASS"),
    ("SHAFIX49-AUDIT.md", "CP-PRESENT: NO"),
    ("RELEASE24-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE24-AUDIT.md", "CHANGED: 0"),
    ("RELEASE24-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("PUSH111-AUDIT.md", "b6042383062a6455b8b85cbc05b0f2b918824f1a"),
    ("acpi/HANGSYNTH28-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH28-AUDIT.md", "DELTA-ROWS: 1"),
    ("acpi/HANGSYNTH28-AUDIT.md", "D28-01"),
    ("GUIDE42-AUDIT.md", "SLOT-ORDER-PROVEN"),
    ("GUIDE42-AUDIT.md", "CP-PRESENT: NO"),
    ("GUIDE42-AUDIT.md", "slot readiness 2/4"),
    ("RELEASE23-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE23-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("STOCKZIP1-AUDIT.md", "CP-PRESENT: NO"),
    ("STOCKZIP1-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"),
    ("STOCKZIP1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("RELEASE22-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE22-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("WEBSTOCK1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("STOCK-READY.md", "SLOT-ORDER-PROVEN"),
    ("STOCK-READY.md", "CP-PRESENT: NO"),
    ("STOCK-READY.md", "slot readiness 2/4"),
    ("WEBPIT3-AUDIT.md", "APPLICABLE-4096"),
    ("WEBPIT3-AUDIT.md", "67108864"),
    ("PITGATE1-AUDIT.md", "BOOT_bytes = parsed_int × F"),
    ("TEST-GUIDE.md", "BOOT_bytes = parsed_int × F"),
    ("TEST-GUIDE.md", "APPLICABLE-4096"),
    ("TEST-GUIDE.md", "BOOT_bytes=67108864"),
    ("FD12BUILD-AUDIT.md", "BUILD PASS"),
    ("FD12BUILD-AUDIT.md", "853c87ce"),
    ("PIT-AUDIT.md", "no usable PIT dump on host"),
]

AUDIT_TOKENS = [
    "2bc972ca",
    "2bc972ca1fc2d0df02424020ba29d56ebafee0e0",
    "b6042383",
    "b6042383062a6455b8b85cbc05b0f2b918824f1a",
    "d70cea05",
    "d70cea05a5043b663fe39578218da6fc434b43ac",
    "work: shafix49 hangsynth25 L40 fix, health46 clean, status31, push111 record",
    "work: push110 record, status30, assets23/24, tmpimage12, hangsynth27 guide42",
    "10 files changed, 1924 insertions(+), 4 deletions(-)",
    "12 files changed, 3040 insertions(+)",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 1",
    "UNCHANGED: 12",
    "8488845312",
    "1046925312",
    "-307814400",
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
    "8831356928",
    "1389436928",
    "8769126400",
    "1327206400",
    "7441920000",
    "2026-12-12T02:38:39+02:00",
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
    "PASS-L5",
    "READINESS-CHAIN: PASS-L5",
    "READINESS-CHAIN: PRESENT-L1-L5",
    "CHAIN-STATE-CHANGED: 0",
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
    "FD12BUILD-AUDIT.md` PRESENT",
    "RELEASE26-AUDIT.md` ABSENT",
    "RELEASE25-AUDIT.md` PRESENT",
    "RELEASE24-AUDIT.md` PRESENT",
    "RELEASE23-AUDIT.md` PRESENT",
    "STATUS33-AUDIT.md` PRESENT",
    "SHAFIX49-AUDIT.md` PRESENT",
    "GUIDE42-AUDIT.md` PRESENT",
    "DEVSESS1-AUDIT.md` PRESENT",
    "DEVSESS2-AUDIT.md` PRESENT",
    "PUSH113-AUDIT.md` ABSENT",
    "PUSH112-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH29-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH28-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH27-AUDIT.md` PRESENT",
    "STOCKSESS1-AUDIT.md` PRESENT",
    "PUSH111-AUDIT.md` PRESENT",
    "PUSH110-AUDIT.md` PRESENT",
    "PUSH109-AUDIT.md` PRESENT",
    "STOCKZIP1-AUDIT.md` PRESENT",
    "WEBSTOCK1-AUDIT.md` PRESENT",
    "WEBPIT3-AUDIT.md` PRESENT",
    "SPEC-CURRENT",
    "STOCK-READY@HEAD",
    "8cf0ab8693b3a89357ec175f427c8f63dba4ce9a",
    "Stock-restore slot-order",
    "SLOT-ORDER-PROVEN",
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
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
    "D29-01",
    "D28-01",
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
    "2bf5778dcc46ec8e69f4026833d7bc45abff89d5",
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
    "FAIL-STATE",
    "GUIDE42 L40 verbatim live",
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
        out_imgs = sorted(n for n in os.listdir(OUT) if n.endswith(".img")) if os.path.isdir(OUT) else []
        sibs = {n: os.path.lexists(os.path.join(ROOT, n)) for n in
                ["STATUS33-AUDIT.md", "RELEASE26-AUDIT.md", "acpi/HANGSYNTH29-AUDIT.md",
                 "STOCKSESS1-AUDIT.md", "PUSH113-AUDIT.md", "RELEASE25-AUDIT.md",
                 "acpi/HANGSYNTH28-AUDIT.md", "DEVSESS2-AUDIT.md", "PUSH112-AUDIT.md",
                 "RELEASE24-AUDIT.md", "SHAFIX49-AUDIT.md", "PUSH111-AUDIT.md",
                 "PUSH110-AUDIT.md", "STOCKZIP1-AUDIT.md", "GUIDE42-AUDIT.md",
                 "RELEASE23-AUDIT.md", "acpi/HANGSYNTH27-AUDIT.md", "WEBSTOCK1-AUDIT.md",
                 "DEVSESS1-AUDIT.md", "RELEASE22-AUDIT.md", "PITGATE1-AUDIT.md"]}
        pit_size = os.path.getsize(PIT) if os.path.lexists(PIT) else "-"
        pit_entries = "-"
        try:
            if os.path.lexists(PIT) and os.path.getsize(PIT) <= 4096:
                pit_entries = open(PIT, encoding="utf-8", errors="replace").read(4096).count("Entry #")
        except OSError:
            pit_entries = "-"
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
        tg_text = open(GUIDE, encoding="utf-8", errors="replace").read() if os.path.lexists(GUIDE) else ""
        for tok in ("BOOT_bytes = parsed_int × F", "STOP all", "PIT-BOOT-OVERSIZE",
                    "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
                    "Flash gate STOP pending same-session device print-pit"):
            if tok not in tg_text:
                fails.append(f"live TEST-GUIDE gate token missing: {tok!r}")
        sr_path = os.path.join(ROOT, "STOCK-READY.md")
        sr_text = open(sr_path, encoding="utf-8", errors="replace").read() if os.path.lexists(sr_path) else ""
        print(f"STOCKREADY SLOT-ORDER-PROVEN_count={sr_text.count('SLOT-ORDER-PROVEN')} CP_NO={sr_text.count('CP-PRESENT: NO')} CSC_NO={sr_text.count('CSC-PRESENT: NO')} lines={len(sr_text.splitlines())}")
        if "SLOT-ORDER-PROVEN" not in sr_text or "WEBSTOCK1" not in sr_text:
            fails.append("live STOCK-READY slot-order token missing")
        for tok in ("CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO", "slot readiness 2/4"):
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
