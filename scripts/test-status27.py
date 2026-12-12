#!/usr/bin/env python3
"""STATUS27 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS27-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status27")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
GUIDE = os.path.join(ROOT, "TEST-GUIDE.md")

SOURCES = [
    ("STATUS26-AUDIT.md", "bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82"),
    ("STATUS26-AUDIT.md", "8769126400"),
    ("STATUS26-AUDIT.md", "CLAIMS: 13"),
    ("STATUS26-AUDIT.md", "CHANGED: 2"),
    ("STATUS26-AUDIT.md", "CHAIN-L5=PASS-BUILD"),
    ("STATUS26-AUDIT.md", "0c4f678d3deea7d79aa92280b68e416903f8e75c"),
    ("RELEASE21-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE21-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("RELEASE21-AUDIT.md", "CHANGED: 0"),
    ("RELEASE21-AUDIT.md", "67108864"),
    ("RELEASE21-AUDIT.md", "APPLICABLE-4096"),
    ("RELEASE21-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE21-AUDIT.md", "G2-NOT-LANDED"),
    ("logs/phase-push104-harness.log", "47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e"),
    ("logs/phase-push104-harness.log", "OVERALL PASS"),
    ("WEBSTOCK1-AUDIT.md", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
    ("SHAFIX48-AUDIT.md", "GUIDE40 fold now at HEAD"),
    ("acpi/HANGSYNTH23-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH23-AUDIT.md", "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2"),
    ("acpi/HANGSYNTH23-AUDIT.md", "67108864"),
    ("acpi/HANGSYNTH22-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("RELEASE20-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE20-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("RELEASE20-AUDIT.md", "CHANGED: 0"),
    ("RELEASE20-AUDIT.md", "67108864"),
    ("RELEASE20-AUDIT.md", "APPLICABLE-4096"),
    ("RELEASE20-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("GUIDE40-AUDIT.md", "APPLICABLE-4096"),
    ("GUIDE40-AUDIT.md", "67108864"),
    ("GUIDE40-AUDIT.md", "8388608"),
    ("GUIDE40-AUDIT.md", "BOOT_bytes=67108864"),
    ("WEBPIT3-AUDIT.md", "APPLICABLE-4096"),
    ("WEBPIT3-AUDIT.md", "67108864"),
    ("WEBPIT3-AUDIT.md", "8388608"),
    ("WEBPIT3-AUDIT.md", "16384"),
    ("WEBPIT3-AUDIT.md", "SM-A715F"),
    ("RELEASE19-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE19-AUDIT.md", "BLOCKER-REFINED: 2"),
    ("RELEASE19-AUDIT.md", "CHANGED: 0"),
    ("RELEASE19-AUDIT.md", "67108864"),
    ("RELEASE19-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("GUIDE39-AUDIT.md", "527-530"),
    ("GUIDE39-AUDIT.md", "FACTOR-CONFLICT"),
    ("RELEASE18-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE18-AUDIT.md", "BLOCKER-REFINED: 0"),
    ("acpi/HANGSYNTH19-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("PITGATE1-AUDIT.md", "BOOT_bytes = parsed_int × F"),
    ("PITGATE1-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
    ("TEST-GUIDE.md", "BOOT_bytes = parsed_int × F"),
    ("TEST-GUIDE.md", "APPLICABLE-4096"),
    ("TEST-GUIDE.md", "BOOT_bytes=67108864"),
    ("TEST-GUIDE.md", "Flash gate STOP pending same-session device print-pit"),
    ("FD12BUILD-AUDIT.md", "BUILD PASS"),
    ("PIT-AUDIT.md", "no usable PIT dump on host"),
]

AUDIT_TOKENS = [
    "47a4417",
    "47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e",
    "bf52108",
    "bf52108b",
    "bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82",
    "a26d8df",
    "a26d8dfe18f47f12c175bfd148b911990c722da1",
    "c33cb63",
    "c33cb634b9b46a817c299c46d4bbd1c5ae936d6d",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "8863768576",
    "1421848576",
    "+94642176",
    "8769126400",
    "1327206400",
    "8880013312",
    "1438093312",
    "8889159680",
    "1447239680",
    "8894537728",
    "1452617728",
    "8534126592",
    "1092206592",
    "8908783616",
    "1466863616",
    "7441920000",
    "2026-12-12T02:19:48",
    "work: shafix47 census204 guide39 fix, shafix48 status22 hangsynth20 fixes, hangsynth21, status25, push103 record",
    "12 files changed, 1968 insertions(+)",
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
    "RELEASE21-AUDIT.md` PRESENT",
    "RELEASE20-AUDIT.md` PRESENT",
    "RELEASE19-AUDIT.md` PRESENT",
    "SHAFIX47-AUDIT.md` PRESENT",
    "SHAFIX48-AUDIT.md` PRESENT",
    "RELEASE18-AUDIT.md` PRESENT",
    "STATUS26-AUDIT.md` PRESENT",
    "WEBPIT3-AUDIT.md` PRESENT",
    "GUIDE39-AUDIT.md` PRESENT",
    "GUIDE40-AUDIT.md` PRESENT",
    "PUSH101-AUDIT.md` PRESENT",
    "PUSH102-AUDIT.md` PRESENT",
    "PUSH103-AUDIT.md` PRESENT",
    "PUSH104-AUDIT.md` ABSENT",
    "WEBSTOCK1-AUDIT.md` ABSENT",
    "stock-restore slot-order",
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
    "acpi/HANGSYNTH23-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH22-AUDIT.md` PRESENT",
    "FACTOR-CONFLICT",
    "APPLICABLE-4096",
    "16384",
    "8388608",
    "67108864",
    "512 B vs 4096 B",
    "16384 * 512",
    "16384 * 4096",
    "SM-A715F",
    "BLOCKER-REFINED: 1",
    "BLOCKER-REFINED: 0",
    "BLOCKER-REFINED: 2",
    "CHANGED: 0",
    "UNCHANGED: 7",
    "WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN",
    "0c4f678d3deea7d79aa92280b68e416903f8e75c",
    "2bf5778dcc46ec8e69f4026833d7bc45abff89d5",
    "TEST-GUIDE@HEAD",
    "applicable YES",
    "acpi/HANGSYNTH19-AUDIT.md` PRESENT",
    "BOOT_bytes = parsed_int × F",
    "PITGATE1-AUDIT.md` PRESENT",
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
                ["STATUS26-AUDIT.md", "WEBPIT3-AUDIT.md", "GUIDE40-AUDIT.md",
                 "RELEASE19-AUDIT.md", "RELEASE20-AUDIT.md", "RELEASE21-AUDIT.md", "PUSH101-AUDIT.md",
                 "PUSH102-AUDIT.md", "PUSH103-AUDIT.md", "PUSH104-AUDIT.md", "WEBSTOCK1-AUDIT.md", "SHAFIX47-AUDIT.md", "SHAFIX48-AUDIT.md",
                 "acpi/HANGSYNTH19-AUDIT.md", "acpi/HANGSYNTH22-AUDIT.md", "acpi/HANGSYNTH23-AUDIT.md", "PITGATE1-AUDIT.md"]}
        pit_size = os.path.getsize(PIT) if os.path.lexists(PIT) else "-"
        pit_entries = "-"
        try:
            if os.path.lexists(PIT) and os.path.getsize(PIT) <= 4096:
                pit_entries = open(PIT, encoding="utf-8", errors="replace").read(4096).count("Entry #")
        except OSError:
            pit_entries = "-"
        tg_text = open(GUIDE, encoding="utf-8", errors="replace").read() if os.path.lexists(GUIDE) else ""
        tg_lines = tg_text.splitlines()
        tg_gate = [tg_lines[i] if i < len(tg_lines) else "-" for i in range(521, 530)]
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
              f"TG_GATE_LINES_522_530 {tg_gate!r} "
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
        for tok in ("BOOT_bytes = parsed_int × F", "STOP all", "PIT-BOOT-OVERSIZE",
                    "67108864", "APPLICABLE-4096", "BOOT_bytes=67108864",
                    "Flash gate STOP pending same-session device print-pit"):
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
        flipped = text.replace("67108864", "67108865")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token 67108864->67108865 in {target}")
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
