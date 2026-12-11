#!/usr/bin/env python3
"""FEEDRESTORE3 harness: audit tokens + live bounded python checks (device DIR,
pin safety, disk, feed dir token as found, sentinel prefix, fetch rc/log).
--seed flips verdict token in tmp audit copy -> must FAIL rc1.
Stdlib only, no tool execution/imports of the unixnu tool."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDRESTORE3-AUDIT.md"
FETCHLOG = ROOT / "logs" / "phase-feedrestore3-fetch.log"
CLONE = pathlib.Path("/home/signalss/a71/UniXNU")
DEVICE = CLONE / "examples" / "device"
SEED_DIR = ROOT / "tmp" / "phase-feedrestore3"
SEED_AUDIT = SEED_DIR / "audit-seed.md"
MAX = 512 * 1024
EDK2_GIT = "https://github.com/microsoft/mu_basecore.git"
EDK2_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
SENTINEL_PREFIX = "2055ecdee465e3e4"
GENFW = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw")

TOKENS = [
    "FEEDRESTORE3_VERDICT=STOP-FETCH-RC1",
    "FETCH_ATTEMPT=1",
    "FETCH_RC=1",
    "examples/device",
    "/home/signalss/a71/UniXNU/examples/device",
    'name = "example"',
    'soc = "SM8550"',
    EDK2_GIT,
    EDK2_COMMIT,
    "mu_basecore-8f10084c",
    "mu_basecore-8f10084c` ABSENT",
    "UniXNU-sm8550-common-3394c251",
    'commit = "REQUIRED_SOC_COMMIT"',
    "9428668416",
    "2000000000",
    SENTINEL_PREFIX,
    './unixnu fetch -D "$DEVICE_DIR"',
    "./unixnu fetch -D examples/device",
    "fatal: couldn't find remote ref REQUIRED_SOC_COMMIT",
    "unixnu: git failed (128)",
    "Gate 3A-GenFds",
    "NOT VERIFIED",
    "Feed restored ≠ builds approved",
]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verify(audit_text):
    fails = []
    for tok in TOKENS:
        if tok not in audit_text:
            fails.append(f"audit missing token: {tok[:90]!r}")
    if "STOP-FETCH-RC1X" in audit_text:
        fails.append("audit contains seeded verdict STOP-FETCH-RC1X")
    if audit_text.count("STOP-FETCH-RC1") < 1:
        fails.append("verdict token count <1")
    # P1 device DIR + board.toml
    bt = DEVICE / "board.toml"
    if not bt.is_file():
        fails.append("P1 device board.toml missing")
    else:
        if bt.stat().st_size > MAX:
            fails.append("P1 board.toml >512KB")
        t = bt.read_text(errors="ignore")
        if 'name = "example"' not in t or 'soc = "SM8550"' not in t:
            fails.append("P1 board name/soc mismatch live")
    # P2 pins
    root_lines = (CLONE / "feeds.toml").read_text(errors="ignore").splitlines()
    joined = "\n".join(root_lines)
    if EDK2_GIT not in joined or EDK2_COMMIT not in joined:
        fails.append("P2 root pin missing live")
    key = hashlib.sha1(f"{EDK2_GIT}\n{EDK2_COMMIT}".encode()).hexdigest()[:8]
    if key != "8f10084c":
        fails.append(f"P2 sha1 key {key} != 8f10084c")
    dev_feeds = (DEVICE / "feeds.toml").read_text(errors="ignore")
    if "edk2" in dev_feeds or "mu_basecore" in dev_feeds:
        fails.append("P2 device feeds.toml edk2 override present live")
    if 'REQUIRED_SOC_COMMIT' not in dev_feeds:
        fails.append("P2 device soc placeholder missing live")
    # P3 disk (live >= 2e9; audit records before-arithmetic)
    free = shutil.disk_usage(CLONE).free
    if free < 2000000000:
        fails.append(f"P3 live free {free} < 2000000000")
    # P4/feed token as found (live)
    feeds_dir = CLONE / "out" / "feeds"
    names = sorted(p.name for p in feeds_dir.iterdir()) if feeds_dir.is_dir() else []
    if "mu_basecore-8f10084c" not in names:
        if "mu_basecore-8f10084c` ABSENT" not in audit_text:
            fails.append(f"feed token: mu_basecore absent live {names} but audit lacks ABSENT token")
        if "UniXNU-sm8550-common-3394c251" not in names:
            fails.append(f"feed token: soc dir absent live {names}")
    else:
        fails.append("feed token: mu_basecore present live, audit records ABSENT (stale)")
    # P5 sentinel live == recorded prefix
    if not GENFW.is_file() or GENFW.stat().st_size > 10_000_000:
        fails.append("P5 sentinel missing/oversize live")
    elif hashlib.sha256(GENFW.read_bytes()).hexdigest()[:16] != SENTINEL_PREFIX:
        fails.append("P5 sentinel prefix mismatch live")
    # fetch log
    if not FETCHLOG.is_file():
        fails.append("fetch log missing")
    elif "REQUIRED_SOC_COMMIT" not in FETCHLOG.read_text(errors="ignore"):
        fails.append("fetch log lacks REQUIRED_SOC_COMMIT fatal")
    # documented form live
    mig = (CLONE / "docs/porting/migration.md").read_text(errors="ignore")
    if './unixnu fetch -D "$DEVICE_DIR"' not in mig:
        fails.append("documented fetch form missing live")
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
        print("PASS examples/device/mu_basecore-8f10084c ABSENT/FETCH_RC=1/sentinel ok")
        print("RESULT PASS"); return 0
    before = (sha(AUDIT), sha(CLONE / "feeds.toml"), sha(DEVICE / "feeds.toml"))
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    flipped = audit_text.replace("STOP-FETCH-RC1", "STOP-FETCH-RC1X", 1)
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
    after = (sha(AUDIT), sha(CLONE / "feeds.toml"), sha(DEVICE / "feeds.toml"))
    if before != after:
        print("FAIL production audit/clone tomls changed during seed"); return 1
    if fails:
        for f in fails[:10]: print(f"SEED-DETECTED {f}")
        print("RESULT FAIL (expected seed rc1)"); return 1
    print("FAIL seed NOT detected (unexpected pass)"); return 1

if __name__ == "__main__":
    sys.exit(main())
