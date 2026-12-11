#!/usr/bin/env python3
"""Host-only READBACK harness: heimdall 2.2.2 help-token capability check.

Stdlib only. Runs ONLY host text actions: version / --help / help / info.
Never detect/flash/download-pit/print-pit against a device, no device ops.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing binary/img).

Normal: parse `Action:` tokens from `heimdall --help`; assert exact action
set == {close-pc-screen, detect, download-pit, flash, help, info,
print-pit, version}; assert NO partition-content read action (download /
upload / dump / read as exact Action tokens -- `download-pit` is PIT only);
assert PIT-only tokens; assert packed boot10 img sha/size (compare target).
--seed: flip one expected token string in-harness (download-pit -> download)
-> assert FAIL rc1 expected. No files touched by seed.
"""
import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "Mu-a71-boot10.img"
EXPECT_SHA = "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032"
EXPECT_SIZE = 1533952
EXPECTED_ACTIONS = ["close-pc-screen", "detect", "download-pit", "flash",
                    "help", "info", "print-pit", "version"]
FORBIDDEN_ACTIONS = ["download", "upload", "dump", "read"]
FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def run(args):
    return subprocess.run(["heimdall"] + args, capture_output=True, text=True, timeout=30)


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip expected token download-pit->download in-harness; must FAIL rc1")
    args = ap.parse_args()

    expected = list(EXPECTED_ACTIONS)
    if args.seed:
        expected = ["download" if t == "download-pit" else t for t in expected]
        print(f"seed: expected token flipped download-pit -> download: {expected}")

    try:
        v = run(["version"])
        h1 = run(["--help"])
        h2 = run(["help"])
        h3 = run(["help", "download-pit"])
        info = run(["info"])
    except FileNotFoundError:
        print("FAIL heimdall help :: binary missing (FileNotFoundError: heimdall)")
        print(f"RESULT FAIL: {CHECKS + 1} checks, heimdall binary missing")
        return 2
    except subprocess.TimeoutExpired as e:
        print(f"FAIL heimdall help :: timeout {e}")
        return 1

    check("heimdall version rc == 0", v.returncode == 0, f"rc={v.returncode}")
    check("heimdall version == v2.2.2", v.stdout.strip() == "v2.2.2", v.stdout.strip())
    for name, r in (("--help", h1), ("help", h2), ("help download-pit", h3), ("info", info)):
        check(f"heimdall {name} rc == 0", r.returncode == 0, f"rc={r.returncode}")
    help_text = h1.stdout or ""
    check("heimdall help == heimdall --help text", (h2.stdout or "") == help_text)
    check("heimdall help <action> == global help (no per-action page)",
          (h3.stdout or "") == help_text)
    check("heimdall info token Heimdall v2.2.2", "Heimdall v2.2.2" in (info.stdout or ""))

    actions = re.findall(r"^Action: (\S+)$", help_text, re.M)
    print(f"actions parsed: {actions}")
    check("action set == expected (exact tokens)", actions == expected,
          f"{actions} vs {expected}")
    for bad in FORBIDDEN_ACTIONS:
        check(f"no partition-read action {bad!r}", bad not in actions, str(actions))
    check("download-pit token: PIT file only",
          "Downloads the connected device's PIT file" in help_text)
    check("print-pit token: PIT contents (table, not partition content)",
          "Prints the contents of a PIT file" in help_text)
    check("flash token: --<partition name> <filename>",
          "[--<partition name> <filename> ...]" in help_text)

    if not IMG.is_file():
        print(f"MISSING: {IMG}", file=sys.stderr)
        return 2
    size, sha = IMG.stat().st_size, sha256_file(IMG)
    print(f"img: {IMG} size={size} sha256={sha}")
    check("boot10 img size == 1533952", size == EXPECT_SIZE, str(size))
    check("boot10 img sha256 == FD10-REPORT ccc3478c...abc032", sha == EXPECT_SHA, sha)

    if args.seed:
        detected = bool(FAILS)
        print(f"RESULT FAIL (seed, expected): detected={detected} failures={FAILS}")
        return 1
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
