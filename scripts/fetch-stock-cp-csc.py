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
120s (bounds connect, idle reads and total transfer). Stdlib urllib
only. No resume. Only http/https URLs without userinfo; every redirect
target is revalidated (scheme, host allowlist, port, no userinfo).
Keep rule: filename token match in URL basename AND out basename,
zipfile testzip rc0, member list matches --member-regex,
--expect-size (if given) and --sha256 (if given) match.
Any FAIL: partial deleted, FETCH-FAILED printed, rc1.
Success: file moved to --out, PRESENT-VERIFIED line printed, rc0.
"""
import argparse, hashlib, os, re, sys, time, urllib.error, urllib.request, zipfile

ALLOWLIST = ("blob.samfw.com", "samfw.com", "fota-cloud-dn.ospserver.net",
             "www.sammobile.com", "sammobile.com", "samfrew.com",
             "fota-cloud-dn.binarynature.com")
DEFAULT_MAX_BYTES = 600 * 1024 * 1024
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) "
                   "Chrome/126.0 Safari/537.36"}


def _host_ok(host):
    if not host or host.startswith(".") or ".." in host:
        return False
    return host in ALLOWLIST or host.endswith(".binarynature.com")


class _RedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        try:
            p = urllib.request.urlparse(newurl)
            host = p.hostname or ""
            port = p.port
        except ValueError:
            raise urllib.error.URLError(f"invalid redirect URL {newurl!r}")
        if (p.scheme not in ("http", "https") or p.username is not None
                or p.password is not None
                or (port is not None and not 1 <= port <= 65535)
                or not _host_ok(host)):
            raise urllib.error.URLError(
                f"redirect to disallowed URL {newurl!r}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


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

    if any(ord(ch) <= 32 or ord(ch) == 127 for ch in a.url):
        return fail(f"invalid URL {a.url!r}: whitespace/control character")
    try:
        parsed = urllib.request.urlparse(a.url)
        host = parsed.hostname or ""
        port = parsed.port
    except ValueError as e:
        return fail(f"invalid URL {a.url!r}: {e}")
    if parsed.scheme not in ("http", "https"):
        return fail(f"scheme {parsed.scheme!r} not in ('http', 'https')")
    if parsed.username is not None or parsed.password is not None:
        return fail(f"userinfo not allowed in URL {a.url!r}")
    if port is not None and not 1 <= port <= 65535:
        return fail(f"port {port} out of range")
    if not _host_ok(host):
        return fail(f"host {host!r} not in allowlist {ALLOWLIST}")
    if not a.token:
        return fail("token must be non-empty")
    if a.token not in os.path.basename(parsed.path):
        return fail(f"token {a.token!r} not in URL basename")
    if a.token not in os.path.basename(a.out):
        return fail(f"token {a.token!r} not in out basename")
    if a.timeout < 1 or a.max_bytes < 1 or a.expect_size < 0:
        return fail(f"invalid timeout/max-bytes/expect-size "
                    f"{a.timeout}/{a.max_bytes}/{a.expect_size}")
    if a.expect_size and a.expect_size > a.max_bytes:
        return fail(f"expect-size {a.expect_size} > max-bytes {a.max_bytes}")
    try:
        member_re = re.compile(a.member_regex)
    except re.error as e:
        return fail(f"invalid --member-regex {a.member_regex!r}: {e}")
    if os.path.exists(a.out):
        return fail(f"out already exists: {a.out}")
    parent = os.path.dirname(os.path.abspath(a.out))
    if not os.path.isdir(parent):
        return fail(f"out parent not a directory: {parent}")

    part = a.out + ".part"
    if os.path.lexists(part):
        return fail(f"part already exists: {part}")
    sha = hashlib.sha256()
    total = 0
    clen_val = None
    part_created = False
    try:
        req = urllib.request.Request(a.url, headers=UA, method="GET")
        opener = urllib.request.build_opener(_RedirectHandler())
        deadline = time.monotonic() + a.timeout
        with opener.open(req, timeout=a.timeout) as r, \
                open(part, "xb") as f:
            part_created = True
            clen = r.headers.get("Content-Length")
            if clen is not None:
                try:
                    clen_val = int(clen)
                except ValueError:
                    f.close()
                    os.remove(part)
                    return fail(f"invalid Content-Length {clen!r}")
                if clen_val < 0:
                    f.close()
                    os.remove(part)
                    return fail(f"invalid Content-Length {clen!r}")
                if clen_val > a.max_bytes:
                    f.close()
                    os.remove(part)
                    return fail(f"Content-Length {clen} > max-bytes {a.max_bytes}")
            while True:
                if time.monotonic() > deadline:
                    f.close()
                    os.remove(part)
                    return fail(f"download exceeded timeout {a.timeout}s")
                chunk = r.read1(1 << 16) if hasattr(r, "read1") else r.read(1 << 16)
                if not chunk:
                    break
                total += len(chunk)
                if total > a.max_bytes:
                    f.close()
                    os.remove(part)
                    return fail(f"download exceeded max-bytes {a.max_bytes}")
                sha.update(chunk)
                f.write(chunk)
            if time.monotonic() > deadline:
                f.close()
                os.remove(part)
                return fail(f"download exceeded timeout {a.timeout}s")
            if clen_val is not None and total != clen_val:
                f.close()
                os.remove(part)
                return fail(f"size {total} != Content-Length {clen_val}")
    except Exception as e:
        if part_created and os.path.exists(part):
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
    if not any(member_re.search(m) for m in members):
        os.remove(part)
        return fail(f"no member matches {a.member_regex!r}; members={members[:10]}")
    os.replace(part, a.out)
    print(f"PRESENT-VERIFIED path={a.out} size={total} sha256={digest} "
          f"members={members}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
