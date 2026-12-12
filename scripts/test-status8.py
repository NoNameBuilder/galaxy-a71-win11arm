#!/usr/bin/env python3
"""STATUS8 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS8-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status8")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")

SOURCES = [
    ("STATUS7-AUDIT.md", "CLAIMS: 12"),
    ("STATUS7-AUDIT.md", "CHANGED: 2"),
    ("STATUS7-AUDIT.md", "b968953cc8d13b14f8e41f26eef5221f55cf2819"),
    ("STATUS7-AUDIT.md", "9005957120"),
    ("STATUS7-AUDIT.md", "READINESS-CHAIN: BLOCKED-L4"),
    ("acpi/HANGSYNTH10-AUDIT.md", "READINESS-CHAIN: BLOCKED-L4"),
    ("acpi/HANGSYNTH10-AUDIT.md", "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2"),
    ("acpi/HANGSYNTH10-AUDIT.md", "ABSENT-build"),
    ("PUSH81-AUDIT.md", "d3881cfd61eace21e6a2bb939c3215f6222a7639"),
    ("PUSH81-AUDIT.md", "b968953cc8d13b14f8e41f26eef5221f55cf2819"),
    ("PUSH81-AUDIT.md", "status6, hangsynth10 blocked-L4"),
    ("PUSH80-AUDIT.md", "b968953cc8d13b14f8e41f26eef5221f55cf2819"),
    ("GUIDE33-AUDIT.md", "r09rev pending-build row consistency"),
    ("GUIDE33-AUDIT.md", "pending-build"),
    ("RELEASE7-AUDIT.md", "PASS: 0 BLOCKED: 7"),
]

AUDIT_TOKENS = [
    "d3881cfd",
    "d3881cfd61eace21e6a2bb939c3215f6222a7639",
    "d3881cf",
    "b968953",
    "b968953cc8d13b14f8e41f26eef5221f55cf2819",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 12",
    "CHANGED: 2",
    "UNCHANGED: 10",
    "9005957120",
    "1564037120",
    "9007034368",
    "8097189888",
    "655269888",
    "8071659520",
    "629739520",
    "7441920000",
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
    "ABSENT-build",
    "CHAIN-BUILD=ABSENT",
    "READINESS-CHAIN: BLOCKED-L4",
    "R09REV lexists=False",
    "R09REV_TOKEN no-r09rev",
    "R09FD4-AUDIT.md` ABSENT",
    "FD12SPEC4-AUDIT.md` ABSENT",
    "Mu-a71-boot-r09rev.img",
    "no photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "BLOCKER-REFINED: 1",
    "PUSH81-AUDIT.md` PRESENT",
    "PUSH82-AUDIT.md` ABSENT",
    "GUIDE33-AUDIT.md` PRESENT",
    "STATUS7-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH10-AUDIT.md` PRESENT",
    "## Delta table",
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
        out_imgs = sorted(n for n in os.listdir(OUT) if n.endswith(".img")) if os.path.isdir(OUT) else []
        print(f"LIVE DF_FREE {free} (snapshot-only, not asserted) "
              f"FEEDS_COUNT {len(names)} FEEDS {names} "
              f"8f_lexists={os.path.lexists(p8)} 8f_islink={os.path.islink(p8)} "
              f"readlink={target} "
              f"GenFw_lexists={os.path.lexists(gf)} "
              f"GenFw_size={os.path.getsize(gf) if os.path.lexists(gf) else '-'} "
              f"Ffs={os.path.getsize(gfs) if os.path.lexists(gfs) else '-'} "
              f"Sec={os.path.getsize(sec) if os.path.lexists(sec) else '-'} "
              f"r09rev_lexists={os.path.lexists(r09)} (snapshot-only, not asserted) "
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
        flipped = text.replace("d3881cfd", "d3881cfX")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token d3881cfd->d3881cfX in {target}")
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
