#!/usr/bin/env python3
"""Verify TEST-GUIDE push: remote main == local HEAD, guide+tag intact (stdlib+git).

Usage:
  python3 scripts/test-testguide-push.py          # PASS/FAIL, exit 0/1
  python3 scripts/test-testguide-push.py --seed   # corrupt expected HEAD sha -> FAIL expected
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TAG = "v0.1.0-alpha"
EXPECTED_TAG_SHA = "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb"
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def run(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def ls_remote(ref):
    rc, out, err = run(["git", "ls-remote", "origin", ref])
    if rc != 0 or not out:
        return ""
    for line in out.splitlines():
        sha, _, name = line.partition("\t")
        if name.strip() == ref:
            return sha.strip()
    return out.split()[0]


def main():
    seed = "--seed" in sys.argv[1:]

    rc, local_head, err = run(["git", "rev-parse", "HEAD"])
    check("local HEAD exists", rc == 0 and len(local_head) == 40, local_head[:12] + err[:100])

    expected_head = local_head
    if seed:  # corrupt expected HEAD sha in memory only
        expected_head = ("0" if local_head[0] != "0" else "1") + local_head[1:]
        print("SEED corrupted expected HEAD sha")

    remote_main = ls_remote("refs/heads/main")
    check("remote main exists", len(remote_main) == 40, remote_main[:12])
    check("remote main == expected HEAD", remote_main == expected_head,
          f"remote={remote_main[:12]} expected={expected_head[:12]} local={local_head[:12]}")

    # TEST-GUIDE.md in remote HEAD tree: ls-tree on remote sha (avoids stale origin/main)
    rc, out, err = run(["git", "ls-tree", "--name-only", remote_main, "--", "TEST-GUIDE.md"])
    check("TEST-GUIDE.md at remote HEAD tree (ls-tree)", rc == 0 and out == "TEST-GUIDE.md", out[:80] + err[:100])
    if out == "TEST-GUIDE.md":
        rc2, out2, _ = run(["git", "show", f"{remote_main}:TEST-GUIDE.md"])
        check("TEST-GUIDE.md readable at remote HEAD (git show)", rc2 == 0 and len(out2) > 0, f"bytes={len(out2)}")

    remote_tag = ls_remote(f"refs/tags/{TAG}")
    check("tag exists remote unchanged", remote_tag == EXPECTED_TAG_SHA,
          f"remote={remote_tag[:12]} expected={EXPECTED_TAG_SHA[:12]}")
    rc, local_tag, err = run(["git", "rev-parse", f"refs/tags/{TAG}^{{commit}}"])
    check("tag local target unchanged", rc == 0 and local_tag == EXPECTED_TAG_SHA, local_tag[:12] + err[:100])

    # guide harness subprocess
    r = subprocess.run([sys.executable, str(ROOT / "scripts/test-testguide.py")],
                       cwd=ROOT, capture_output=True, text=True)
    tail = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""
    check("scripts/test-testguide.py PASS", r.returncode == 0 and "RESULT PASS" in r.stdout, tail[:120])

    print(f"RESULT {'FAIL' if fails else 'PASS'} seed={seed} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
