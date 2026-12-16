#!/usr/bin/env python3
"""Fetch one UUP dump file with a URL that never goes stale.

The file URLs behind tlu.dl.delivery.mp.microsoft.com live about an hour and
the CDN rejects a request that carries a stale range. This asks the API for a
fresh URL, downloads with curl -C - (resume), and repeats: a fresh URL for
every attempt, and a zero-length .part is removed instead of resumed.

    scripts/uup-one.py professional_en-us.esd [--out tmp/uup/files]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.request

ID = "8bc0f607-1758-44bd-b192-b9f8214438e3"
API = ("https://api.uupdump.net/get.php?id=%s&pack=0&edition=professional&lang=en-us" % ID)


def files(tries=6):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(API, headers={"User-Agent": "a71-uup"})
            return json.load(urllib.request.urlopen(req, timeout=60))["response"]["files"]
        except Exception as exc:                       # the API drops connections
            last = exc
            print("api attempt %d: %s" % (attempt + 1, exc))
            time.sleep(5)
    raise SystemExit("the UUP API is not answering: %s" % last)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--out", default="tmp/uup/files")
    a = ap.parse_args()

    dest = os.path.join(a.out, a.name)
    part = dest + ".part"
    want = files()[a.name]
    size, want_sha = int(want["size"]), want["sha256"]

    if os.path.exists(dest):
        have = os.path.getsize(dest)
        if have == size:
            if sha256(dest) == want_sha:
                print("%s already present and verified" % a.name)
                return 0
            print("%s has the wrong sha256, removing it" % a.name)
            os.unlink(dest)
        elif have > 0:
            os.replace(dest, part)          # a partial download from an older run
        else:
            os.unlink(dest)                 # an empty leftover from a failed run
    print("%s: %d bytes, sha256 %s" % (a.name, size, want_sha[:16]))

    for attempt in range(12):
        if os.path.exists(part) and os.path.getsize(part) == 0:
            os.unlink(part)
        url = files()[a.name]["url"]
        cmd = ["curl", "-sS", "--fail", "--retry", "5", "--retry-all-errors",
               "--retry-delay", "3", "-C", "-", "-o", part, url]
        r = subprocess.run(cmd, capture_output=True, text=True)
        got = os.path.getsize(part) if os.path.exists(part) else 0
        print("attempt %d: rc=%d, %d/%d bytes%s" % (
            attempt + 1, r.returncode, got, size, (" " + r.stderr.strip()[:120]) if r.returncode else ""))
        if got == size:
            break

    got = os.path.getsize(part) if os.path.exists(part) else 0
    if got != size:
        print("FAIL: %d of %d bytes (kept %s)" % (got, size, part))
        return 1
    digest = sha256(part)
    if digest != want_sha:
        print("FAIL: sha256 %s, wanted %s (kept %s)" % (digest, want_sha, part))
        return 1
    os.replace(part, dest)
    print("ok %s sha256 %s" % (dest, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
