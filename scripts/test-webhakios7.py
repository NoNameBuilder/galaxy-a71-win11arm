#!/usr/bin/env python3
"""test-webhakios7.py - stdlib harness for WEBHAKIOS7-AUDIT.md.

Internal: asserts audit tokens (commit/blob shas, sizes, diff stats,
section headers, claim fragments, verdicts).
Live (choice stated in audit section 6): re-fetch BOTH raw blob URLs
+ GitHub API HEAD, each <=30s, compare sha256/size/HEAD vs constants.
Network failure -> UNVERIFIED, internal consistency only. Live
mismatch -> FAIL rc1. --seed flips blob-sha token in tmp copy (FAIL rc1).
Post-cleanup deterministic: live re-fetch replaces scratch copies.
"""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBHAKIOS7-AUDIT.md"
TMP = ROOT / "tmp" / "phase-webhakios7"

BASE_FULL = "e16149a92b6a666df0356ed06bb10ea2e389a557"
HEAD_FULL = "85f10e23b8185adf854df78f63a721a0012b6240"
BASE_BLOB_SHA = "6638bd8ddf10a7a3dfb1f214347c6b34110685366474ae46d2232dd482351eb6"
HEAD_BLOB_SHA = "d7696ac5c83ad98880a3501053a45d15c1f425ee2b2504c71e4079e3e9644dbf"
BASE_SIZE, HEAD_SIZE = 48587, 51804
RAW = "https://raw.githubusercontent.com/NoNameBuilder/hakios/{}/a71/docs/bringup.md"
API_HEAD = "https://api.github.com/repos/NoNameBuilder/hakios/commits?per_page=1"

TOKENS = [
    BASE_FULL,
    HEAD_FULL,
    "HAKIOS-HEAD-FULL-" + HEAD_FULL,
    "dbdce752edacfe72dd6304ac68dd23f1bab3d696",
    "98866ceb1a42034d4f0aaa2bd1dcbdae3fd48eee",
    BASE_BLOB_SHA,
    HEAD_BLOB_SHA,
    "48587",
    "51804",
    "ADDED-25",
    "REMOVED-0",
    "CHANGED-0",
    "LINES-712-TO-737",
    "## Status 2026-12-12 (panel/wifi/DSI/cand88)",
    "## Update 2026-12-12 (cand88 landed)",
    "## Update 2026-12-12 (queue closed / cand89 gates-ready)",
    "[DOC] bringup status panel/wifi/DSI/cand88",
    "[DOC] bringup cand88 landed update",
    "[DOC] bringup queue-closed cand89 gates-ready update",
    "link/device NONE",
    "Unflashed; separate user exact-sha go required",
    "user exact-sha go pending",
    "device proof pending",
    "panel:id",
    "RELEVANT-NEW-INFO-0",
    "DARWIN-ONLY",
    "ADDED-DEVICE-BOOT-CLAIMS-0",
    "WINDOWS-MENTIONS-0",
    "Mu-Silicium/UEFI-PC:",
    "user-tested black screen, track dropped",
    "`0750f0f4...` flashed exact-sha (user DOWNLOAD), BOOTED",
    "PLAN-CHANGE: N",
    "DEVICE-CLAIMS-PENDING-ONLY",
    RAW.format(BASE_FULL),
    RAW.format(HEAD_FULL),
]


def check(text, label):
    fails = []
    for tok in TOKENS:
        ok = tok in text
        print(f"{'ok  ' if ok else 'FAIL'}  {label}: token {tok[:70]!r} present")
        if not ok:
            fails.append(tok)
    return fails


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "webhakios7-harness"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def live_checks():
    """Return list of failed live-check names; [] if all live pass or unverified."""
    fails = []
    try:
        data = json.loads(fetch(API_HEAD).decode())
        sha = data[0]["sha"]
        ok = sha == HEAD_FULL
        print(f"{'ok  ' if ok else 'FAIL'}  live: API HEAD {sha[:7]} == audit {HEAD_FULL[:7]}")
        if not ok:
            fails.append("live-head-mismatch")
    except Exception as e:  # network/timeout -> UNVERIFIED skip
        print(f"live: UNVERIFIED (API HEAD {e}) - internal consistency only")
    for label, full, want_sha, want_size in (
        ("base", BASE_FULL, BASE_BLOB_SHA, BASE_SIZE),
        ("head", HEAD_FULL, HEAD_BLOB_SHA, HEAD_SIZE),
    ):
        try:
            body = fetch(RAW.format(full))
        except Exception as e:
            print(f"live: UNVERIFIED ({label} blob {e}) - internal consistency only")
            continue
        got_sha = hashlib.sha256(body).hexdigest()
        ok = got_sha == want_sha and len(body) == want_size
        print(f"{'ok  ' if ok else 'FAIL'}  live: {label} blob sha256/size match audit constants")
        if not ok:
            fails.append(f"live-{label}-blob-mismatch")
    return fails


def main():
    text = AUDIT.read_text()
    target, label = text, "audit"
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-WEBHAKIOS7-AUDIT.md"
        seed.write_text(text.replace("d7696ac5", "d7696acX"))
        print(f"seed: flipped blob-sha prefix in {seed}")
        target, label = seed.read_text(), "seed"
    fails = check(target, label)
    fails += live_checks()
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
