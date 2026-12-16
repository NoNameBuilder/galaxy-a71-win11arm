#!/usr/bin/env python3
"""Fetch the UUP dump file set for one Windows build/edition into a local directory.

The UUP dump API (`/get.php`) answers with a JSON object that lists every file
the build needs: a name, a size, a sha256 and a short-lived Microsoft CDN URL.
This tool downloads each file, resumes an unfinished download, and verifies the
sha256 before the file is accepted.

Default is a dry-run: prints what would be downloaded and does nothing.
`--execute` performs the download. Exit codes: 0 all files verified,
1 a download or a sha256 check failed, 2 usage or API error.

Stdlib only. Every failure is a clean message, never a traceback.
"""
import argparse
import hashlib
import json
import os
import sys
import time
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.uupdump.net/get.php"


def api_get(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "a71-uup-fetch/1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url: str, dest: Path, expect_size: int, expect_sha: str) -> bool:
    """Resume with curl: the CDN closes long transfers, and curl restarts better than urllib."""
    part = dest.with_name(dest.name + ".part")
    cmd = ["curl", "-L", "--fail", "--silent", "--show-error",
           "--retry", "8", "--retry-all-errors", "--retry-delay", "2",
           "-C", "-", "-o", str(part), url]
    if part.exists() and part.stat().st_size == 0:
        # a zero-length .part makes curl send "Range: bytes=0-", which this CDN
        # answers with 403; start the file again without a range
        part.unlink()
    for attempt in range(4):
        if part.exists() and part.stat().st_size > expect_size:
            part.unlink()
        r = subprocess.run(cmd, capture_output=True, text=True)
        size = part.stat().st_size if part.exists() else 0
        if size == expect_size:
            break
        if r.returncode != 0:
            print("curl %s: %s" % (dest.name, r.stderr.strip()[:200]))
    size = part.stat().st_size if part.exists() else 0
    if size != expect_size:
        print("FAIL size %s: got %d want %d (kept .part)" % (dest.name, size, expect_size))
        return False
    got = sha256_of(part)
    if got != expect_sha:
        print("FAIL sha256 %s: got %s want %s (kept .part)" % (dest.name, got, expect_sha))
        return False
    part.replace(dest)
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True, help="UUP dump build uuid")
    ap.add_argument("--edition", default="professional")
    ap.add_argument("--lang", default="en-us")
    ap.add_argument("--out", required=True, help="directory for the files")
    ap.add_argument("--execute", action="store_true")
    a = ap.parse_args()

    url = "%s?id=%s&pack=0&edition=%s&lang=%s" % (API, a.id, a.edition, a.lang)
    try:
        resp = api_get(url)
    except (urllib.error.URLError, TimeoutError, ValueError) as e:
        print("FAIL api: %s" % e)
        return 2
    if "response" not in resp or "files" not in resp["response"]:
        print("FAIL api: no file list in the answer")
        return 2

    files = resp["response"]["files"]
    total = sum(int(v["size"]) for v in files.values())
    print("build=%s arch=%s files=%d total=%.2f GiB" % (
        resp["response"].get("build"), resp["response"].get("arch"), len(files), total / 2 ** 30))

    out = Path(a.out)
    if not a.execute:
        for name, v in sorted(files.items()):
            print("%12d  %s" % (int(v["size"]), name))
        print("dry-run: nothing downloaded (pass --execute)")
        return 0

    out.mkdir(parents=True, exist_ok=True)
    done = 0
    for name, v in sorted(files.items()):
        dest = out / name
        want_sha = v["sha256"]
        if dest.exists() and sha256_of(dest) == want_sha:
            done += 1
            continue
        # the CDN URLs live about an hour: ask for a fresh one for each file
        try:
            fresh = api_get(url)["response"]["files"].get(name, {}).get("url")
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError):
            fresh = None
        url = fresh or "https://api.uupdump.net/getfile.php?id=%s&file=%s" % (a.id, name)
        ok = False
        for attempt in range(3):
            ok = fetch(url, dest, int(v["size"]), want_sha)
            if ok:
                break
            print("retry %d for %s" % (attempt + 1, name), flush=True)
            time.sleep(2)
        if not ok:
            return 1
        done += 1
        print("ok %d/%d %s" % (done, len(files), name), flush=True)
    print("PASS all %d files verified in %s" % (len(files), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
