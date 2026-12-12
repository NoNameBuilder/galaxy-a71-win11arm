#!/usr/bin/env python3
"""FUZZFIX29 harness. Stdlib only.

default                 validate FUZZ29-AUDIT.md + FUZZFIX29-AUDIT.md + logs,
                        live stub spots (bad-URL refuse 0 stub hits; truncated
                        body rc1 out-absent; redirect-to-evil rc1 out-absent;
                        valid stub body rc0 installs; FUZZ8 IPv6 minimized rc1),
                        scratch must be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs).
--seed                  flipped-token tmp copy under tmp/phase-fuzzfix29/,
                        must FAIL; exits 1 by design (pre-cleanup; remove
                        scratch, write cleanup log, rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import hashlib, io, os, shutil, socket, subprocess, sys, threading, time, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix29"
NICE = shutil.which("nice") or "/usr/bin/nice"
PY = sys.executable
TOKEN = "CP_A715FXXSBDXB1"
PRE_SHA = "244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd"
POST_SHA = "e68a5e8739e930a399276d93a2f1e835952416b9a8a773cba7fd01cd60ebf828"
NEEDLES_FIX = [
    "SUMMARY cases=164 viol_cases=0 kind_viol={} rc_dist={1: 133, 0: 24, 2: 7} maxdur=2.17 wall=28.1",
    "VERDICT NONE-FOUND", "seed 20261241", PRE_SHA, POST_SHA,
    "_RedirectHandler", "redirect to disallowed URL",
    "download exceeded timeout", "!= Content-Length",
    "invalid --member-regex", "part already exists",
    "out parent not a directory", "token must be non-empty",
    "userinfo not allowed", "BASELINES PASS fails=0",
]
NEEDLES_FUZZ = [
    "SUMMARY cases=164 viol_cases=40 kind_viol={'A': 18, 'B': 9, 'C': 13} rc_dist={1: 109, 0: 47, 2: 7} maxdur=5.03 wall=32.2",
    "VERDICT VIOLATIONS-FOUND", PRE_SHA,
    "Any FAIL: partial deleted, FETCH-FAILED printed, rc1.",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix29-fuzz.log": ["cases=164 viol_cases=40", "VERDICT VIOLATIONS-FOUND"],
    "logs/phase-fuzzfix29-rerun.log": [
        "SUMMARY cases=164 viol_cases=0 kind_viol={} rc_dist={1: 133, 0: 24, 2: 7} maxdur=2.17 wall=28.1",
        "VERDICT NONE-FOUND"],
    "logs/phase-fuzzfix29-baselines.log": [
        "fuzzfix8-minimized-ipv6 rc=1", "loopback-closed-port rc=1", "BASELINES PASS fails=0"],
}
SHIM = '''import http.client, os, socket, urllib.request, urllib.error
_port = os.environ.get("FF29_STUB_PORT"); _log = os.environ.get("FF29_STUB_LOG")
def _record(s):
    if _log:
        try:
            with open(_log, "a") as f: f.write(s + "\\n")
        except Exception: pass
if _port:
    def _connect(self):
        _record(f"CONNECT {self.host}:{self.port}")
        self.sock = socket.create_connection(("127.0.0.1", int(_port)), timeout=getattr(self, "timeout", 30))
    http.client.HTTPConnection.connect = _connect
    http.client.HTTPSConnection.connect = _connect
    _orig_open = urllib.request.OpenerDirector.open
    def _patched(self, fullurl, data=None, timeout=30):
        url = fullurl.full_url if isinstance(fullurl, urllib.request.Request) else str(fullurl)
        scheme = urllib.request.urlparse(url).scheme.lower()
        if scheme in ("http", "https"):
            return _orig_open(self, fullurl, data=data, timeout=timeout)
        _record(f"BLOCKED {scheme} {url}")
        raise urllib.error.URLError(f"FF29 stub blocked scheme {scheme!r}")
    urllib.request.OpenerDirector.open = _patched
'''


def validate(text, needles):
    return [f"missing token: {n[:80]}" for n in needles if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def makezip():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        z.writestr(f"{TOKEN}_CP26043001_MQB77793475.tar.md5", b"A715F-STUB-CP-DATA-" * 64)
        z.writestr("README.txt", "hello")
    return buf.getvalue()


class Stub:
    def __init__(self, body):
        self.body = body; self.mode = "valid"; self.hits = 0; self.lock = threading.Lock()
        self.srv = socket.socket(); self.srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.srv.bind(("127.0.0.1", 0)); self.srv.listen(20); self.srv.settimeout(0.5)
        self.port = self.srv.getsockname()[1]; self.alive = True
        threading.Thread(target=self.loop, daemon=True).start()

    def reset(self, mode):
        with self.lock:
            self.mode = mode; self.hits = 0

    def handle(self, conn):
        try:
            conn.settimeout(3); data = b""
            while b"\r\n\r\n" not in data and len(data) < 65536:
                c = conn.recv(4096)
                if not c:
                    break
                data += c
            with self.lock:
                self.hits += 1; mode = self.mode
            if mode == "redir":
                resp = (f"HTTP/1.1 301 Redirect\r\nLocation: https://evil.com/dl/{TOKEN}_X.zip\r\n"
                        "Content-Length: 0\r\nConnection: close\r\n\r\n").encode()
                conn.sendall(resp)
            elif mode == "trunc":
                head = f"HTTP/1.1 200 OK\r\nContent-Length: {len(self.body)}\r\nConnection: close\r\n\r\n".encode()
                conn.sendall(head + self.body[:len(self.body) // 2])
            else:
                head = f"HTTP/1.1 200 OK\r\nContent-Length: {len(self.body)}\r\nConnection: close\r\n\r\n".encode()
                conn.sendall(head + self.body)
        except Exception:
            pass
        finally:
            try:
                conn.close()
            except Exception:
                pass

    def loop(self):
        while self.alive:
            try:
                c, _ = self.srv.accept()
            except socket.timeout:
                continue
            except Exception:
                break
            threading.Thread(target=self.handle, args=(c,), daemon=True).start()

    def stop(self):
        self.alive = False
        try:
            self.srv.close()
        except Exception:
            pass


def spot_check(fails):
    spot = SCRATCH / "spotcheck"
    stub = None
    try:
        site = spot / "stubsite"; site.mkdir(parents=True, exist_ok=True)
        (site / "sitecustomize.py").write_text(SHIM)
        body = makezip(); want_sha = hashlib.sha256(body).hexdigest()
        stub = Stub(body)
        shimlog = spot / "shim.log"; shimlog.write_text("")
        env = dict(os.environ)
        for k in [k for k in env if k.lower().endswith("_proxy")]:
            del env[k]
        env.update({"PYTHONPATH": str(site), "PYTHONDONTWRITEBYTECODE": "1",
                    "FF29_STUB_PORT": str(stub.port), "FF29_STUB_LOG": str(shimlog), "no_proxy": "*"})
        fetch = ROOT / "scripts/fetch-stock-cp-csc.py"
        base = f"https://samfw.com/dl/{TOKEN}_X.zip"

        def run(name, url, mode, want_rc):
            stub.reset(mode); shimlog.write_text("")
            out = spot / f"out_{name}_{TOKEN}.zip"
            t0 = time.monotonic()
            r = subprocess.run([NICE, "-n", "10", PY, str(fetch), "--url", url, "--out", str(out),
                                "--token", TOKEN, "--member-regex", TOKEN + r".*\.tar\.md5$",
                                "--timeout", "2"],
                               cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=15)
            dur = time.monotonic() - t0; txt = r.stdout + r.stderr
            shim = shimlog.read_text(errors="replace")
            print(f"spot: {name} rc={r.returncode} dur={dur:.2f} hits={stub.hits} shim={shim.strip()!r} out={txt.strip().splitlines()[-1][:120] if txt.strip() else ''!r}")
            return r, txt, out, shim

        r, txt, out, shim = run("badurl-ftp", f"ftp://samfw.com/dl/{TOKEN}_X.zip", "valid", 1)
        if r.returncode != 1 or "Traceback" in txt or shim.strip() or stub.hits != 0 or out.exists() or Path(str(out) + ".part").exists():
            print("FAIL spot: bad-URL ftp not refused pre-connect with 0 stub hits"); fails.append("spot-badurl")
        else:
            print("ok   spot: bad-URL ftp refuse rc1, 0 stub hits, out absent")

        r, txt, out, shim = run("ipv6", f"https://[::1/x/{TOKEN}.zip", "valid", 1)
        if r.returncode != 1 or "Traceback" in txt or "Invalid IPv6 URL" not in txt or shim.strip() or out.exists():
            print("FAIL spot: FUZZ8 IPv6 minimized not clean rc1"); fails.append("spot-ipv6")
        else:
            print("ok   spot: FUZZ8 IPv6 minimized clean rc1, 0 hits")

        r, txt, out, shim = run("trunc", base, "trunc", 1)
        if r.returncode != 1 or "Traceback" in txt or stub.hits != 1 or out.exists() or Path(str(out) + ".part").exists():
            print("FAIL spot: truncated body not clean rc1 out-absent"); fails.append("spot-trunc")
        else:
            print("ok   spot: truncated body rc1, out absent, .part absent")

        r, txt, out, shim = run("redir-evil", base, "redir", 1)
        if r.returncode != 1 or "Traceback" in txt or stub.hits != 1 or out.exists() or Path(str(out) + ".part").exists():
            print("FAIL spot: redirect-to-evil not refused rc1 out-absent"); fails.append("spot-redir")
        else:
            print("ok   spot: redirect-to-evil rc1 after 1 hit, out absent")

        r, txt, out, shim = run("valid", base, "valid", 0)
        ok = (r.returncode == 0 and "PRESENT-VERIFIED" in txt and out.exists()
              and hashlib.sha256(out.read_bytes()).hexdigest() == want_sha
              and not Path(str(out) + ".part").exists())
        if not ok:
            print("FAIL spot: valid stub body did not install rc0"); fails.append("spot-valid")
        else:
            print("ok   spot: valid stub body installs rc0, bytes verified")
    except Exception as e:
        print(f"FAIL spot-check error: {e}")
        fails.append("spot-error")
    finally:
        if stub:
            stub.stop()
        shutil.rmtree(spot, ignore_errors=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX29-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(text.replace("viol_cases=0", "viol_cases=21"))
        fails = validate(seed_path.read_text(errors="replace"), NEEDLES_FIX)
        print(f"seed: flipped viol_cases=0->21 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text, NEEDLES_FIX)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text_fix = read_or_fail(ROOT / "FUZZFIX29-AUDIT.md")
    if text_fix is None:
        return 1
    fails += validate(text_fix, NEEDLES_FIX)
    text_fuzz = read_or_fail(ROOT / "FUZZ29-AUDIT.md")
    if text_fuzz is None:
        return 1
    for f in validate(text_fuzz, NEEDLES_FUZZ):
        print(f"FAIL fuzz-audit {f}"); fails.append(f"fuzz:{f}")
    for label, old, new in [("summary", "viol_cases=0", "viol_cases=21"),
                            ("post-sha", POST_SHA, "0" * 64)]:
        if validate(text_fix.replace(old, new), NEEDLES_FIX):
            print(f"ok   seed(internal): flipped {label} rejected")
        else:
            print(f"FAIL seed(internal): flipped {label} accepted"); fails.append(f"seed-internal-{label}")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}"); continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}"); fails.append(f"log:{rel}:{n[:40]}")
    preexisting = SCRATCH.exists() and any(SCRATCH.iterdir())
    if preexisting:
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending; remove it, then rerun)")
        fails.append("scratch-present")
    else:
        spot_check(fails)
        if SCRATCH.exists():
            print(f"FAIL scratch still present after spot-check cleanup: {SCRATCH}")
            fails.append("scratch-present-after-spot")
        else:
            print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
