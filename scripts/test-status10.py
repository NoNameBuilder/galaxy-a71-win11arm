#!/usr/bin/env python3
"""STATUS10 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS10-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status10")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
OUT = os.path.join(ROOT, "out")

SOURCES = [
    ("STATUS9-AUDIT.md", "CLAIMS: 13"),
    ("STATUS9-AUDIT.md", "61f97bdb203a8fbcf61cbb2268f463f811d12f4b"),
    ("STATUS9-AUDIT.md", "8612597760"),
    ("STATUS9-AUDIT.md", "CHANGED: 3"),
    ("STATUS9-AUDIT.md", "READINESS-CHAIN: BLOCKED-L5"),
    ("STATUS9-AUDIT.md", "boot12-fd12-absent"),
    ("acpi/HANGSYNTH11-AUDIT.md", "READINESS-CHAIN: BLOCKED-L5"),
    ("acpi/HANGSYNTH11-AUDIT.md", "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2"),
    ("acpi/HANGSYNTH11-AUDIT.md", "DELTA-ROWS: 3"),
    ("acpi/HANGSYNTH11-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("acpi/HANGSYNTH11-AUDIT.md", "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"),
    ("GUIDE35-AUDIT.md", "PRESENT (LANDED)"),
    ("GUIDE35-AUDIT.md", "1564672"),
    ("GUIDE35-AUDIT.md", "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"),
    ("GUIDE35-AUDIT.md", "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"),
    ("GUIDE35-AUDIT.md", "3145728"),
]

AUDIT_TOKENS = [
    "e071272",
    "e0712727e63d37a92d0b02495f60bb5413ca32ac",
    "61f97bd",
    "61f97bdb203a8fbcf61cbb2268f463f811d12f4b",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
    "CLAIMS: 13",
    "CHANGED: 3",
    "UNCHANGED: 10",
    "8612597760",
    "1170677760",
    "7949869056",
    "507949056",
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
    "CHAIN-L4=PRESENT-BUILD",
    "CHAIN-L5=IMG-PRESENT-AUDIT-ABSENT",
    "READINESS-CHAIN: BLOCKED-L5",
    "READINESS-CHAIN: BLOCKED-L4",
    "36a8fc07",
    "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa",
    "3145728",
    "descriptor count 87",
    "10cd638f",
    "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
    "1564672",
    "Mu-a71-boot-r09rev.img",
    "byte_equal_to_built=True",
    "byte-equal",
    "Mu-a71-boot12-fd12.img` PRESENT",
    "FD12BUILD-AUDIT.md` ABSENT",
    "GUIDE36-AUDIT.md` ABSENT",
    "PUSH84-AUDIT.md` ABSENT",
    "edited-docs snapshot token",
    "GUIDE35 fold-in token live",
    "R09FD4-AUDIT.md` PRESENT",
    "GUIDE35-AUDIT.md` PRESENT",
    "GUIDE34-AUDIT.md` PRESENT",
    "acpi/HANGSYNTH11-AUDIT.md` PRESENT",
    "DELTA-ROWS: 3",
    "PUSH83-AUDIT.md` PRESENT",
    "STATUS9-AUDIT.md` PRESENT",
    "no photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "BLOCKER-REFINED: 0",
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
        fd12 = os.path.join(OUT, "Mu-a71-boot12-fd12.img")
        out_imgs = sorted(n for n in os.listdir(OUT) if n.endswith(".img")) if os.path.isdir(OUT) else []
        sibs = {n: os.path.lexists(os.path.join(ROOT, n)) for n in
                ["FD12BUILD-AUDIT.md", "GUIDE36-AUDIT.md", "PUSH84-AUDIT.md"]}
        docs = {}
        for rel in ["OUTCOME-AUDIT.md", "BISECT-PROTOCOL.md", "TEST-GUIDE.md", "PHOTO-INTAKE.md"]:
            p = os.path.join(ROOT, rel)
            try:
                t = open(p, encoding="utf-8", errors="replace").read()
                docs[rel] = t.count("10cd638f")
            except OSError:
                docs[rel] = "-"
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
              f"(snapshot-only, not asserted) "
              f"SIBS_ABSENT_AT_SNAPSHOT_NOW {sibs} (snapshot-only, not asserted) "
              f"DOC_10cd638f_COUNTS {docs} (snapshot-only, not asserted) "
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
        if not os.path.lexists(r09):
            fails.append("live r09rev img absent (listdir/stat)")
        elif os.path.getsize(r09) != 1564672:
            fails.append(f"live r09rev size mismatch: {os.path.getsize(r09)}")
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
        flipped = text.replace("10cd638f", "10cd638X")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token 10cd638f->10cd638X in {target}")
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
