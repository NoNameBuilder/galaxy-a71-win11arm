#!/usr/bin/env python3
"""FEEDRESTORE4 harness: audit tokens + live bounded python checks (sweet clone,
board, pin, fetch rc0, feed dir as found PIN-MISMATCH, GenFw/GenFds, sentinel).
--seed flips verdict token in tmp audit copy -> must FAIL rc1. Stdlib only."""
import hashlib, os, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDRESTORE4-AUDIT.md"
FETCHLOG = ROOT / "logs" / "phase-feedrestore4-fetch.log"
CLONELOG = ROOT / "logs" / "phase-feedrestore4-clone.log"
CLONE = pathlib.Path("/home/signalss/a71/UniXNU")
SWEET = pathlib.Path("/home/signalss/a71/UniXNU-sweet")
SEED_DIR = ROOT / "tmp" / "phase-feedrestore4"
SEED_AUDIT = SEED_DIR / "audit-seed.md"
MAX = 512 * 1024
SWEET_URL = "https://github.com/CrackerCat/UniXNU-sweet"
EDK2_GIT = "https://github.com/microsoft/mu_basecore.git"
EDK2_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
FOUND_DIR = "mu_basecore-89034cbb"
EXPECTED_DIR = "mu_basecore-8f10084c"
SENTINEL_PREFIX = "2055ecdee465e3e4"
GENFW = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw")

TOKENS = [
    "FEEDRESTORE4_VERDICT=PIN-MISMATCH",
    "PIN-MISMATCH",
    "FETCH_ATTEMPT=1",
    "FETCH_RC=0",
    "CLONE_RC=0",
    SWEET_URL,
    "CrackerCat/UniXNU-sweet",
    '"size":110',
    '"default_branch":"main"',
    "9744859136",
    "112640*3+2000000000=2000337920",
    'name = "sweet"',
    'soc = "SM7150"',
    EDK2_GIT,
    EDK2_COMMIT,
    FOUND_DIR,
    EXPECTED_DIR,
    "mu_basecore-8f10084c` ABSENT",
    "release/202608",
    "89034cbb",
    SENTINEL_PREFIX,
    "./unixnu fetch -D ../UniXNU-sweet",
    "docs/building.md:196: ./unixnu defconfig <name> -D ../UniXNU-<device>",
    './unixnu fetch -D "$DEVICE_DIR"',
    "python3 ../UniXNU/unixnu defconfig sweet_defconfig -D . --out out/driver",
    "Gate 3A-GenFds",
    "Trying to apply common rule",
    "Packing binaries from inf file",
    "is not same with file type",
    "BaseTools/BinWrappers/PosixLike/GenFw",
    "Feed restored ≠ builds approved",
    "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e",
]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verify(audit_text):
    fails = []
    for tok in TOKENS:
        if tok not in audit_text:
            fails.append(f"audit missing token: {tok[:90]!r}")
    if "FEEDRESTORE4_VERDICT=PIN-MISMATCHX" in audit_text or "FEEDRESTORE4_VERDICT=PIN-MISMATCH\n" not in audit_text:
        # seeded copy flips first occurrence; also guard exact verdict line
        if "PIN-MISMATCHX" in audit_text:
            fails.append("audit contains seeded verdict PIN-MISMATCHX")
    if "FEEDRESTORE4_VERDICT=PIN-MISMATCH\n" not in audit_text:
        fails.append("verdict line not exact FEEDRESTORE4_VERDICT=PIN-MISMATCH")
    # sweet clone + board
    bt = SWEET / "board.toml"
    if not bt.is_file():
        fails.append("sweet board.toml missing")
    else:
        t = bt.read_text(errors="ignore")
        if 'name = "sweet"' not in t or 'soc = "SM7150"' not in t:
            fails.append("sweet board name/soc mismatch live")
        if "schema_version" in t:
            fails.append("sweet board schema_version present live (audit says absent)")
    if (SWEET / "feeds.toml").exists():
        fails.append("sweet feeds.toml present live (audit says absent)")
    if (SWEET / "local.toml").exists():
        fails.append("sweet local.toml present live (audit says absent)")
    # root pin + hashes
    joined = (CLONE / "feeds.toml").read_text(errors="ignore")
    if EDK2_GIT not in joined or EDK2_COMMIT not in joined:
        fails.append("root pin missing live")
    if hashlib.sha1(f"{EDK2_GIT}\n{EDK2_COMMIT}".encode()).hexdigest()[:8] != "8f10084c":
        fails.append("sha1 commit key != 8f10084c")
    if hashlib.sha1(f"{EDK2_GIT}\nrelease/202608".encode()).hexdigest()[:8] != "89034cbb":
        fails.append("sha1 ref key != 89034cbb")
    # disk live >= need
    if shutil.disk_usage(CLONE).free < 2000337920:
        fails.append("live free < 2000337920")
    # feed dir as found
    feeds_dir = CLONE / "out" / "feeds"
    names = sorted(p.name for p in feeds_dir.iterdir()) if feeds_dir.is_dir() else []
    if FOUND_DIR not in names:
        fails.append(f"found feed {FOUND_DIR} absent live {names}")
    if EXPECTED_DIR in names:
        fails.append(f"expected feed {EXPECTED_DIR} present live, audit records ABSENT/PIN-MISMATCH")
    found = feeds_dir / FOUND_DIR
    if found.is_dir():
        head = found / ".git" / "HEAD"
        if not head.is_file() or head.read_text(errors="ignore").strip() != EDK2_COMMIT:
            fails.append("found mu HEAD != cfb93724 commit live")
        gw = found / "BaseTools/BinWrappers/PosixLike/GenFw"
        if not gw.is_file() or not os.access(gw, os.X_OK):
            fails.append("found GenFw wrapper missing/not exec live")
        ffs = found / "BaseTools/Source/Python/GenFds/FfsInfStatement.py"
        sec = found / "BaseTools/Source/Python/GenFds/Section.py"
        if not ffs.is_file() or not sec.is_file():
            fails.append("found GenFds pair missing live")
        else:
            ft = ffs.read_text(errors="ignore")
            st = sec.read_text(errors="ignore")
            if "Trying to apply common rule" not in ft or "Packing binaries from inf file" not in ft:
                fails.append("found FfsInfStatement emitter tokens missing live")
            if "is not same with file type" not in st:
                fails.append("found Section emitter token missing live")
    # sentinel
    if not GENFW.is_file() or GENFW.stat().st_size > 10_000_000:
        fails.append("sentinel missing/oversize live")
    elif hashlib.sha256(GENFW.read_bytes()).hexdigest()[:16] != SENTINEL_PREFIX:
        fails.append("sentinel prefix mismatch live")
    # logs
    for log, needle in [(FETCHLOG, FOUND_DIR), (CLONELOG, "CLONE_RC=0")]:
        if not log.is_file():
            fails.append(f"log missing {log.name}")
        elif needle not in log.read_text(errors="ignore"):
            fails.append(f"log {log.name} lacks {needle}")
    if FETCHLOG.is_file() and EDK2_COMMIT not in FETCHLOG.read_text(errors="ignore"):
        fails.append("fetch log lacks edk2 commit")
    # documented forms live
    if "./unixnu fetch -D \"$DEVICE_DIR\"" not in (CLONE / "docs/porting/migration.md").read_text(errors="ignore"):
        fails.append("migration fetch form missing live")
    if "-D . --out out/driver" not in (SWEET / "README.md").read_text(errors="ignore"):
        fails.append("sweet README -D . form missing live")
    return fails

def main():
    seed = "--seed" in sys.argv
    if AUDIT.stat().st_size > MAX:
        print("FAIL audit too large"); return 1
    audit_text = AUDIT.read_text()
    if not seed:
        fails = verify(audit_text)
        if fails:
            for f in fails: print(f"FAIL {f}")
            print("RESULT FAIL"); return 1
        print(f"PASS sweet/mu_basecore-89034cbb PIN-MISMATCH/mu_basecore-8f10084c ABSENT/FETCH_RC=0/sentinel ok")
        print("RESULT PASS"); return 0
    before = sha(AUDIT)
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    flipped = audit_text.replace("PIN-MISMATCH", "PIN-MISMATCHX", 1)
    if flipped == audit_text:
        print("FAIL seed replace did not change copy"); return 1
    SEED_AUDIT.write_text(flipped)
    try:
        fails = verify(SEED_AUDIT.read_text())
    finally:
        try: SEED_AUDIT.unlink()
        except FileNotFoundError: pass
        try: SEED_DIR.rmdir()
        except OSError: pass
    if sha(AUDIT) != before:
        print("FAIL production audit changed during seed"); return 1
    if fails:
        for f in fails[:10]: print(f"SEED-DETECTED {f}")
        print("RESULT FAIL (expected seed rc1)"); return 1
    print("FAIL seed NOT detected (unexpected pass)"); return 1

if __name__ == "__main__":
    sys.exit(main())
