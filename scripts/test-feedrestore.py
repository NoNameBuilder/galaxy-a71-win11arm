#!/usr/bin/env python3
"""FEEDRESTORE harness: audit tokens + live restored-feed path state (bounded reads)."""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FEEDRESTORE-AUDIT.md"
TMP = ROOT / "tmp" / "phase-feedrestore"
SEED = TMP / "seed-audit.md"

TOKENS = [
    "https://github.com/UniXNU/UniXNU",
    "Clone with `--recurse-submodules`",
    "mu_basecore-8f10084c",
    "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw",
    "STOP NEGATIVE",
    "FETCH_RC=1",
    "CLONE_RC=0",
    '"size":19655',
    "default_branch=main",
    "2060380160",
    "2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd",
    "b4c49a7fbd6172980d61960cb5a8eea5832b1fae",
    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
    "no device repository: pass -D DIR (or set UNIXNU_DEVICE); it is remembered afterwards",
    "FEED_ABSENT",
    "7b1237932be1c66c85b39ddb702e1473deb1cc3b",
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
    # Live bounded state must match the audit's FEED_ABSENT verdict.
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
