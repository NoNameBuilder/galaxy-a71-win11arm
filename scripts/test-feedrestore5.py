#!/usr/bin/env python3
"""FEEDRESTORE5 harness: audit tokens + live bounded python checks (sweet board
schema_version line, feeds pin/hashes, ONE fetch rc1, 8f dir ABSENT as found,
GenFw/Gate3A in found dir, sentinel). --seed flips verdict token in tmp audit
copy -> must FAIL rc1. Stdlib only."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDRESTORE5-AUDIT.md"
FETCHLOG = ROOT / "logs" / "phase-feedrestore5-fetch.log"
CLONE = pathlib.Path("/home/signalss/a71/UniXNU")
SWEET = pathlib.Path("/home/signalss/a71/UniXNU-sweet")
SEED_DIR = ROOT / "tmp" / "phase-feedrestore5"
SEED_AUDIT = SEED_DIR / "audit-seed.md"
MAX = 512 * 1024
EDK2_GIT = "https://github.com/microsoft/mu_basecore.git"
EDK2_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
FOUND_DIR = "mu_basecore-89034cbb"
EXPECTED_DIR = "mu_basecore-8f10084c"
SENTINEL_PREFIX = "2055ecdee465e3e4"
BOARD_BEFORE_SHA = "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"
BOARD_AFTER_SHA = "c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c"
GENFW = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw")
VERDICT = "FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1"

TOKENS = [
    VERDICT,
    "FETCH_ATTEMPT=1",
    "FETCH_RC=1",
    "BOARD_EDIT=1",
    "schema_version = 2",
    "docs/reference/configuration.md:3: Format 2 uses `schema_version = 2` at the top of `board.toml`. Files without",
    "docs/porting/migration.md:184: Add `schema_version = 2` before the first table. Merge the following fields",
    "docs/porting/device-repository.md:133: schema_version = 2",
    "scripts/unixnu/config.py:131:         self.schema_version = self.raw_board.get('schema_version', 1)",
    "scripts/unixnu/feeds.py:242:     revision = (revision or entry.get('commit') or entry.get('ref', '')) if ctx.schema_version == 2 else entry.get('ref', '')",
    "scripts/unixnu/profiles.py:45: raise Error('schema_version = 2 requires [board] soc_source and os_profile')",
    BOARD_BEFORE_SHA,
    BOARD_AFTER_SHA,
    "+schema_version = 2",
    'name = "sweet"',
    'soc = "SM7150"',
    'git = "https://github.com/microsoft/mu_basecore.git"',
    'ref = "release/202608"',
    'commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"',
    EDK2_COMMIT,
    "8444231680",
    SENTINEL_PREFIX,
    "./unixnu fetch -D ../UniXNU-sweet",
    "unixnu: schema_version = 2 requires [board] soc_source and os_profile",
    "`mu_basecore-8f10084c` ABSENT",
    FOUND_DIR,
    EXPECTED_DIR,
    "`BaseTools/Source/C/bin/GenFw`",
    "BaseTools/BinWrappers/PosixLike/GenFw",
    "Gate 3A",
    "Trying to apply common rule",
    "Packing binaries from inf file",
    "is not same with file type",
    "BaseTools-build spec NOT executed",
    "Feed restored ≠ builds approved",
]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verify(audit_text):
    fails = []
    for tok in TOKENS:
        if tok not in audit_text:
            fails.append(f"audit missing token: {tok[:90]!r}")
    if f"{VERDICT}\n" not in audit_text:
        fails.append("verdict line not exact FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1")
    # live board: exactly one schema_version = 2 line, before [board], sha after
    bt = SWEET / "board.toml"
    if not bt.is_file():
        fails.append("sweet board.toml missing live")
    else:
        if sha(bt) != BOARD_AFTER_SHA:
            fails.append(f"sweet board sha256 != after {BOARD_AFTER_SHA} live {sha(bt)}")
        t = bt.read_text(errors="ignore")
        lines = t.splitlines()
        if lines.count("schema_version = 2") != 1:
            fails.append("sweet board schema_version = 2 line count != 1 live")
        elif lines.index("schema_version = 2") > lines.index("[board]"):
            fails.append("schema_version line not before [board] live")
        if 'name = "sweet"' not in t or 'soc = "SM7150"' not in t:
            fails.append("sweet board name/soc mismatch live")
        if "soc_source" in t or "os_profile" in t:
            fails.append("sweet board soc_source/os_profile present live (audit says absent)")
    # root pin + hashes
    ft = CLONE / "feeds.toml"
    if not ft.is_file() or ft.stat().st_size > MAX:
        fails.append("feeds.toml missing/oversize live")
    else:
        joined = ft.read_text(errors="ignore")
        if EDK2_GIT not in joined or EDK2_COMMIT not in joined or 'ref = "release/202608"' not in joined:
            fails.append("root pin missing live")
        if hashlib.sha1(f"{EDK2_GIT}\n{EDK2_COMMIT}".encode()).hexdigest()[:8] != "8f10084c":
            fails.append("sha1 commit key != 8f10084c")
        if hashlib.sha1(f"{EDK2_GIT}\nrelease/202608".encode()).hexdigest()[:8] != "89034cbb":
            fails.append("sha1 ref key != 89034cbb")
    # disk live >= 2000000000
    if shutil.disk_usage(CLONE).free < 2000000000:
        fails.append("live free < 2000000000")
    # feed dirs as found: 8f ABSENT, 890 PRESENT
    feeds_dir = CLONE / "out" / "feeds"
    names = sorted(p.name for p in feeds_dir.iterdir()) if feeds_dir.is_dir() else []
    if FOUND_DIR not in names:
        fails.append(f"found feed {FOUND_DIR} absent live {names}")
    if EXPECTED_DIR in names or (feeds_dir / EXPECTED_DIR).exists():
        fails.append(f"expected feed {EXPECTED_DIR} present live, audit records ABSENT")
    found = feeds_dir / FOUND_DIR
    if found.is_dir():
        head = found / ".git" / "HEAD"
        if not head.is_file() or head.read_text(errors="ignore").strip() != EDK2_COMMIT:
            fails.append("found mu HEAD != cfb93724 commit live")
        if (found / "BaseTools/Source/C/bin/GenFw").exists() or (found / "BaseTools/Source/C/bin").is_dir():
            fails.append("found GenFw bin present live, audit records ABSENT")
        gw = found / "BaseTools/BinWrappers/PosixLike/GenFw"
        if not gw.is_file() or gw.stat().st_size != 43:
            fails.append("found GenFw wrapper missing / size != 43 live")
        ffs = found / "BaseTools/Source/Python/GenFds/FfsInfStatement.py"
        sec = found / "BaseTools/Source/Python/GenFds/Section.py"
        if not ffs.is_file() or not sec.is_file():
            fails.append("found GenFds pair missing live")
        else:
            ft2 = ffs.read_text(errors="ignore"); st = sec.read_text(errors="ignore")
            if "Trying to apply common rule" not in ft2 or "Packing binaries from inf file" not in ft2:
                fails.append("found FfsInfStatement emitter tokens missing live")
            if "is not same with file type" not in st:
                fails.append("found Section emitter token missing live")
    exp_bin = feeds_dir / EXPECTED_DIR / "BaseTools/Source/C/bin/GenFw"
    if exp_bin.exists():
        fails.append("expected-dir GenFw bin present live, audit records ABSENT")
    # sentinel
    if not GENFW.is_file() or GENFW.stat().st_size > 10_000_000:
        fails.append("sentinel missing/oversize live")
    elif hashlib.sha256(GENFW.read_bytes()).hexdigest()[:16] != SENTINEL_PREFIX:
        fails.append("sentinel prefix mismatch live")
    # fetch log
    if not FETCHLOG.is_file():
        fails.append("fetch log missing live")
    else:
        fl = FETCHLOG.read_text(errors="ignore")
        if "unixnu: schema_version = 2 requires [board] soc_source and os_profile" not in fl:
            fails.append("fetch log lacks schema2 error line live")
        if "FETCH_RC=1" not in fl:
            fails.append("fetch log lacks FETCH_RC=1 live")
    # documented forms live
    conf = CLONE / "docs/reference/configuration.md"
    if not conf.is_file() or "Format 2 uses `schema_version = 2` at the top of `board.toml`" not in conf.read_text(errors="ignore"):
        fails.append("configuration.md documented form missing live")
    mig = CLONE / "docs/porting/migration.md"
    if not mig.is_file() or "Add `schema_version = 2` before the first table" not in mig.read_text(errors="ignore"):
        fails.append("migration.md documented form missing live")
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
        print("PASS schema_version=2 line/mu_basecore-8f10084c ABSENT/FETCH_RC=1/sentinel ok")
        print("RESULT PASS"); return 0
    before = sha(AUDIT)
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    flipped = audit_text.replace("STOP-NEGATIVE-FETCH-RC1", "STOP-NEGATIVE-FETCH-RC1X", 1)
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
