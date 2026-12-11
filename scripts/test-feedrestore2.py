#!/usr/bin/env python3
"""FEEDRESTORE2 harness: audit tokens + live clone/feed/sentinel state (bounded reads)."""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDRESTORE2-AUDIT.md"
TMP = ROOT / "tmp" / "phase-feedrestore2"
SEED = TMP / "seed-audit.md"

TOKENS = [
    "STOP-NEGATIVE-NO-A71-DEVICE-TOKEN",
    "STOP NEGATIVE",
    "FETCH_ATTEMPT=0",
    "mu_basecore-8f10084c",
    "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw",
    "no device repository: pass -D DIR (or set UNIXNU_DEVICE); it is remembered afterwards",
    "FETCH_RC=1",
    "FEED_ABSENT",
    "7b1237932be1c66c85b39ddb702e1473deb1cc3b",
    "7b12379",
    "2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd",
    "b4c49a7fbd6172980d61960cb5a8eea5832b1fae",
    "7575539712",
    "2000000000",
    "-D DIR",
    "UNIXNU_DEVICE",
    "device repository (remembered; or UNIXNU_DEVICE)",
    "../UniXNU-device",
    "$DEVICE_DIR",
    "examples/device",
    "CrackerCat/UniXNU-sweet",
    "SM7150",
    "410",
    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
    'no `name = "a71"` entry',
]
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
INTREE_GENFW = Path("/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw")
SENTINEL_SHA = "2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd"


def verify(path):
    fails = []
    if not path.exists():
        return [f"audit absent: {path}"]
    text = path.read_text(errors="replace")
    for tok in TOKENS:
        if tok not in text:
            fails.append(f"token missing: {tok}")
    # Live bounded state must match the audit's STOP/FEED_ABSENT verdict.
    if not Path("/home/signalss/a71/UniXNU").is_dir():
        fails.append("live UniXNU dir absent")
    feeds_toml = Path("/home/signalss/a71/UniXNU/feeds.toml")
    if feeds_toml.exists():
        if "cfb93724a06ff86ff5ba971413368a7809ee42a5" not in feeds_toml.read_text(errors="replace"):
            fails.append("live feeds.toml pin token missing")
    else:
        fails.append("live feeds.toml absent")
    if FEED.is_dir():
        fails.append("live feed dir present (audit says FEED_ABSENT; update audit+harness)")
    genfw = FEED / "BaseTools/Source/C/bin/GenFw"
    if genfw.exists() and os.access(genfw, os.X_OK):
        fails.append("live feed GenFw present+exec (audit says absent; update audit+harness)")
    devices_toml = Path("/home/signalss/a71/UniXNU/devices.toml")
    if devices_toml.exists():
        if 'name = "a71"' in devices_toml.read_text(errors="replace"):
            fails.append('live devices.toml has name = "a71" (audit says absent)')
    else:
        fails.append("live devices.toml absent")
    if Path("/home/signalss/a71/UniXNU/docs/devices/a71.md").exists():
        fails.append("live docs/devices/a71.md present (audit says absent)")
    readme = Path("/home/signalss/a71/UniXNU/README.md")
    if readme.exists():
        if "UNIXNU_DEVICE" in readme.read_text(errors="replace"):
            fails.append("live README.md mentions UNIXNU_DEVICE (audit says no hit)")
    else:
        fails.append("live README.md absent")
    if INTREE_GENFW.exists():
        h = hashlib.sha256(INTREE_GENFW.read_bytes()).hexdigest()
        if h != SENTINEL_SHA:
            fails.append(f"in-tree GenFw sha mismatch: {h}")
    else:
        fails.append("in-tree GenFw absent")
    return fails


def main():
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest() if AUDIT.exists() else ""
        TMP.mkdir(parents=True, exist_ok=True)
        text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
        SEED.write_text(text.replace("mu_basecore-8f10084c", "mu_basecore-8f10084X"))
        try:
            fails = verify(SEED)
        finally:
            try:
                SEED.unlink()
            except FileNotFoundError:
                pass
            try:
                TMP.rmdir()
            except OSError:
                pass
        after = hashlib.sha256(AUDIT.read_bytes()).hexdigest() if AUDIT.exists() else ""
        print("SEED production_audit_unchanged:", before == after)
        if fails:
            print("SEED FAIL rc1 expected:", "; ".join(fails[:4]))
            return 1
        print("SEED UNEXPECTED PASS")
        return 0
    fails = verify(AUDIT)
    if fails:
        print("FAIL:", "; ".join(fails))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
