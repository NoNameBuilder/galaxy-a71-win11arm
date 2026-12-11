#!/usr/bin/env python3
"""STATUS15 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS15-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status15")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")
PIT = os.path.join(ROOT, "tmp", "phase-flash-pit.txt")
TG = os.path.join(ROOT, "TEST-GUIDE.md")

SOURCES = [
    ("STATUS14-AUDIT.md", "CLAIMS: 13"),
    ("STATUS14-AUDIT.md", "84870d99ac404bcda847639cff7d57cdd74061c6"),
    ("STATUS14-AUDIT.md", "8938098688"),
    ("STATUS14-AUDIT.md", "CHAIN-L5=PASS-BUILD"),
    ("RELEASE12-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE12-AUDIT.md", "G2-NOT-LANDED"),
    ("RELEASE12-AUDIT.md", "PIT-BOOT-OVERSIZE"),
    ("RELEASE12-AUDIT.md", "READINESS-CHAIN: PRESENT-L1-L5"),
    ("RELEASE12-AUDIT.md", "EVIDENCE-FORM-UNPRODUCIBLE-HERE"),
    ("acpi/HANGSYNTH16-AUDIT.md", "READINESS-CHAIN: PASS-L5"),
    ("acpi/HANGSYNTH16-AUDIT.md", "PITGATE1-DECISION-TABLE-FOLDED-INTO-DEVICE-GATE"),
    ("acpi/HANGSYNTH16-AUDIT.md", "DELTA-ROWS: 2"),
    ("acpi/HANGSYNTH16-AUDIT.md", "DEVICE-GATE"),
    ("PITGATE1-AUDIT.md", "BOOT_bytes = parsed_int"),
    ("PITGATE1-AUDIT.md", "PIT-BOOT-OVERSIZE"),
    ("PITGATE1-AUDIT.md", "G2-NOT-LANDED"),
    ("GUIDE38-AUDIT.md", "BOOT_bytes = parsed_int"),
    ("GUIDE38-AUDIT.md", "STOP all"),
    ("TEST-GUIDE.md", "BOOT_bytes = parsed_int × F"),
    ("TEST-GUIDE.md", "PIT-BOOT-OVERSIZE"),
    ("TEST-GUIDE.md", "size-GO only (GO*)"),
    ("PUSH92-AUDIT.md", "f64ad2cf3942f5dcb5a7256470c5e753de25d4d5"),
    ("PUSH92-AUDIT.md", "0953a546e20ed4baebbedf989f2e6b5441884bfb"),
    ("PUSH92-AUDIT.md", "12-file"),
    ("FD12BUILD-AUDIT.md", "BUILD PASS"),
    ("FD12BUILD-AUDIT.md", "VERIFY_PASS=True"),
    ("FD12BUILD-AUDIT.md", "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"),
    ("PIT-AUDIT.md", "no usable PIT dump on host"),
]

AUDIT_TOKENS = [
    "f64ad2c",
    "f64ad2cf3942f5dcb5a7256470c5e753de25d4d5",
    "0953a546",
    "0953a546e20ed4baebbedf989f2e6b5441884bfb",
    "84870d9",
    "84870d99ac404bcda847639cff7d57cdd74061c6",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "8928215040",
    "1486295040",
    "8938098688",
    "1496178688",
    "8946335744",
    "1504415744",
    "7441920000",
    "2026-12-12T01:50:59",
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
    "RELEASE12-AUDIT.md` PRESENT",
    "TRIAGE2-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH16-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH15-AUDIT.md` PRESENT",
    "PUSH91-AUDIT.md` PRESENT",
    "PUSH92-AUDIT.md` PRESENT",
    "GUIDE38-AUDIT.md` PRESENT",
    "PITGATE1-AUDIT.md` PRESENT",
    "PITGATE1-DECISION-TABLE-FOLDED-INTO-DEVICE-GATE",
    "STATUS14-ABSENT-STATE-ONLY",
    "DELTA-ROWS: 2",
    "BOOT_bytes = parsed_int × F",
    "STOP all",
    "size-GO only (GO*)",
    "GO* alone never unlocks a branch",
    "G2-NOT-LANDED",
    "PIT-BOOT-OVERSIZE",
    "EVIDENCE-FORM-UNPRODUCIBLE-HERE",
    "STATUS14-AUDIT.md` PRESENT",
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
                ["STATUS14-AUDIT.md", "RELEASE12-AUDIT.md", "PITGATE1-AUDIT.md",
                 "GUIDE38-AUDIT.md", "acpi/HANGSYNTH16-AUDIT.md", "acpi/HANGSYNTH15-AUDIT.md",
                 "PUSH92-AUDIT.md", "PUSH91-AUDIT.md"]}
        pit_size = os.path.getsize(PIT) if os.path.lexists(PIT) else "-"
        pit_entries = "-"
        tg_gate = "-"
        try:
            if os.path.lexists(PIT) and os.path.getsize(PIT) <= 4096:
                pit_entries = open(PIT, encoding="utf-8", errors="replace").read(4096).count("Entry #")
        except OSError:
            pit_entries = "-"
        try:
            if os.path.lexists(TG) and os.path.getsize(TG) <= MAX:
                tg_gate = "BOOT_bytes = parsed_int × F" in open(TG, encoding="utf-8", errors="replace").read()
        except OSError:
            tg_gate = "-"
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
              f"(snapshot-only, not asserted; gate token absent at audit snapshot) "
              f"TG_GATE_TOKEN present={tg_gate} (snapshot-only, not asserted) "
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
