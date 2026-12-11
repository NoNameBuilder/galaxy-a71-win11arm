#!/usr/bin/env python3
"""Verify GitHub repo + release v0.1.0-alpha match local files (stdlib + gh).

Usage:
  python3 scripts/test-github-release.py          # PASS/FAIL, exit 0/1
  python3 scripts/test-github-release.py --seed   # corrupt expected sha -> FAIL expected
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "NoNameBuilder/galaxy-a71-win11arm"
TAG = "v0.1.0-alpha"
# ponytail: hardcode v0.1.0-alpha expectations; parameterize when next release cut (see RELEASE-AUDIT.md)
EXPECTED = {
    "Mu-a71-boot.img": {
        "sha256": "f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa",
        "size": 1519616,
    },
    "SILICIUM_UEFI-windows8.fd": {
        "sha256": "eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4",
        "size": 3145728,
    },
}
MAX_TRACKED_BYTES = 50 * 1024 * 1024
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def run(cmd, cwd=ROOT):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    seed = "--seed" in sys.argv[1:]
    expected = {k: dict(v) for k, v in EXPECTED.items()}
    if seed:  # corrupt expected sha in memory only; local/remote files untouched
        first = next(iter(expected))
        s = expected[first]["sha256"]
        expected[first]["sha256"] = ("0" if s[0] != "0" else "1") + s[1:]
        print(f"SEED corrupted expected sha256 for {first}")

    # git tracked files
    rc, out, err = run(["git", "ls-files"])
    tracked = out.splitlines() if rc == 0 and out else []
    check("git ls-files rc=0", rc == 0, err[:200])
    check("tracked count > 0", len(tracked) > 0, f"count={len(tracked)}")
    check("no tmp/ tracked", not any(p.startswith("tmp/") for p in tracked))
    check("no out/ tracked", not any(p.startswith("out/") for p in tracked))
    oversize = []
    for p in tracked:
        fp = ROOT / p
        if fp.is_file() and fp.stat().st_size > MAX_TRACKED_BYTES:
            oversize.append(p)
    check("no tracked file >50MB", not oversize, f"oversize={oversize}")

    rc, head, err = run(["git", "rev-parse", "HEAD"])
    check("HEAD exists", rc == 0 and len(head) == 40, head[:12])

    # local assets + SHA256SUMS.txt
    sums = {}
    sums_path = ROOT / "SHA256SUMS.txt"
    if sums_path.is_file():
        for line in sums_path.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) >= 2:
                sums[Path(parts[-1]).name] = parts[0].lower()
    check("SHA256SUMS.txt present", sums_path.is_file(), f"entries={sorted(sums)}")
    local = {}
    for name, exp in expected.items():
        fp = ROOT / "out" / name
        ok = fp.is_file()
        check(f"local out/{name} exists", ok)
        if not ok:
            continue
        got_sha, got_size = sha256(fp), fp.stat().st_size
        local[name] = (got_sha, got_size)
        check(f"{name} sha256 == expected", got_sha == exp["sha256"], got_sha[:12])
        check(f"{name} size == expected", got_size == exp["size"], str(got_size))
        check(f"{name} SHA256SUMS.txt match", sums.get(name) == got_sha)

    # GitHub repo exists
    rc, out, err = run(["gh", "repo", "view", REPO, "--json", "nameWithOwner,url,isPrivate"])
    repo_ok = rc == 0
    if repo_ok:
        try:
            repo = json.loads(out)
            repo_ok = repo.get("nameWithOwner") == REPO and repo.get("isPrivate") is False
        except Exception:
            repo_ok = False
    check("gh repo exists public", repo_ok, err[:200])

    # GitHub release + assets
    rc, out, err = run(["gh", "release", "view", TAG, "--repo", REPO,
                        "--json", "tagName,targetCommitish,url,assets"])
    rel_ok = rc == 0
    remote_assets = {}
    target = ""
    if rel_ok:
        try:
            rel = json.loads(out)
            target = rel.get("targetCommitish", "")
            rel_ok = rel.get("tagName") == TAG
            for a in rel.get("assets", []):
                remote_assets[a.get("name", "")] = a
        except Exception:
            rel_ok = False
    check("gh release exists tag matches", rel_ok, err[:200])
    check(f"release assets present {sorted(expected)}",
          all(n in remote_assets for n in expected), f"remote={sorted(remote_assets)}")
    for name, exp in expected.items():
        a = remote_assets.get(name)
        if not a:
            check(f"remote asset {name}", False, "missing")
            continue
        check(f"remote {name} size == expected", a.get("size") == exp["size"], str(a.get("size")))
        digest = str(a.get("digest", ""))
        if digest.startswith("sha256:"):
            check(f"remote {name} digest == expected", digest[7:] == exp["sha256"], digest[:20])
        elif name in local:
            check(f"remote {name} digest (absent, size+local sha only)",
                  a.get("size") == local[name][1])

    # HEAD sha == release tag target
    rc2, tag_commit, _ = run(["git", "rev-parse", f"refs/tags/{TAG}^{{commit}}"])
    tag_target_ok = rc == 0 and rc2 == 0 and tag_commit.strip() == head
    # targetCommitish may be a full sha (branch name also possible); local peeled tag is authority
    if len(target) == 40:
        tag_target_ok = tag_target_ok and target == head
    check("HEAD sha == tag target", tag_target_ok,
          f"head={head[:12]} tag={tag_commit[:12]} target={target[:12]}")

    print(f"RESULT {'FAIL' if fails else 'PASS'} seed={seed} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
