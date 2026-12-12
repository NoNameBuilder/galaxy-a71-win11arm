#!/usr/bin/env python3
"""STOCKDL1 fetcher: download one stock CP/CSC zip from an allowlisted
reputable host, verify, keep ONLY on full pass.

Allowlist (domains proven by lane web search; anything else refused):
  blob.samfw.com, samfw.com, fota-cloud-dn.ospserver.net,
  www.sammobile.com, samfrew.com (SamMobile file CDN named in
  WEBSTOCK2 S1/S2), fota-cloud-dn.binarynature.com and any
  *.binarynature.com host (FOTAAPI1 extension: Samsung FOTA
  binarynature CDN named in FOTA version.xml responses)
Caps: per-run byte cap (default 600MB total budget), per-file timeout
120s. Stdlib urllib only. No resume.
Keep rule: filename token match in URL basename AND out basename,
zipfile testzip rc0, member list matches --member-regex,
--expect-size (if given) and --sha256 (if given) match.
Any FAIL: partial deleted, FETCH-FAILED printed, rc1.
Success: file moved to --out, PRESENT-VERIFIED line printed, rc0.
"""
import argparse, hashlib, os, re, sys, urllib.request, zipfile

ALLOWLIST = ("blob.samfw.com", "samfw.com", "fota-cloud-dn.ospserver.net",
             "www.sammobile.com", "sammobile.com", "samfrew.com",
             "fota-cloud-dn.binarynature.com")
DEFAULT_MAX_BYTES = 600 * 1024 * 1024
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) "
                   "Chrome/126.0 Safari/537.36"}


def fail(msg):
    print(f"FETCH-FAILED {msg}")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--token", required=True,
                    help="filename token that URL and out basenames must contain")
    ap.add_argument("--member-regex", required=True,
                    help="regex at least one zip member must match")
    ap.add_argument("--expect-size", type=int, default=0)
    ap.add_argument("--sha256", default="")
    ap.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES)
    ap.add_argument("--timeout", type=int, default=120)
    a = ap.parse_args()

    try:
        parsed = urllib.request.urlparse(a.url)
        host = parsed.hostname or ""
        _ = parsed.port
    except ValueError as e:
        return fail(f"invalid URL {a.url!r}: {e}")
    if host not in ALLOWLIST and not host.endswith(".binarynature.com"):
        return fail(f"host {host!r} not in allowlist {ALLOWLIST}")
    if a.token not in os.path.basename(parsed.path):
        return fail(f"token {a.token!r} not in URL basename")
    if a.token not in os.path.basename(a.out):
        return fail(f"token {a.token!r} not in out basename")
    if a.expect_size and a.expect_size > a.max_bytes:
        return fail(f"expect-size {a.expect_size} > max-bytes {a.max_bytes}")
    if os.path.exists(a.out):
        return fail(f"out already exists: {a.out}")

    part = a.out + ".part"
    sha = hashlib.sha256()
    total = 0
    try:
        req = urllib.request.Request(a.url, headers=UA, method="GET")
        with urllib.request.urlopen(req, timeout=a.timeout) as r, \
                open(part, "wb") as f:
            clen = r.headers.get("Content-Length")
            if clen and int(clen) > a.max_bytes:
                f.close()
                os.remove(part)
                return fail(f"Content-Length {clen} > max-bytes {a.max_bytes}")
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                total += len(chunk)
                if total > a.max_bytes:
                    f.close()
                    os.remove(part)
                    return fail(f"download exceeded max-bytes {a.max_bytes}")
                sha.update(chunk)
                f.write(chunk)
    except Exception as e:
        if os.path.exists(part):
            os.remove(part)
        return fail(f"{type(e).__name__}: {e}")

    digest = sha.hexdigest()
    if a.expect_size and total != a.expect_size:
        os.remove(part)
        return fail(f"size {total} != expect-size {a.expect_size}")
    if a.sha256 and digest.lower() != a.sha256.lower():
        os.remove(part)
        return fail(f"sha256 {digest} != expected {a.sha256.lower()}")
    try:
        with zipfile.ZipFile(part) as z:
            bad = z.testzip()
            members = z.namelist()
    except Exception as e:
        os.remove(part)
        return fail(f"zip open/testzip error: {type(e).__name__}: {e}")
    if bad is not None:
        os.remove(part)
        return fail(f"testzip bad member: {bad}")
    if not any(re.search(a.member_regex, m) for m in members):
        os.remove(part)
        return fail(f"no member matches {a.member_regex!r}; members={members[:10]}")
    os.replace(part, a.out)
    print(f"PRESENT-VERIFIED path={a.out} size={total} sha256={digest} "
          f"members={members}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
