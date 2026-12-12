#!/usr/bin/env python3
"""PITCAPTURE1 harness (host-only, stdlib only, `nice -n 10` <=60s/run).

Runs scripts/capture-pit.sh LIVE in tmp/phase-pitcapture1/ (self-cleaned
every exit) with a fake `heimdall` stub script in a scratch PATH dir.
Real heimdall is NEVER executed: tests a/b/d put the scratch stub dir
first on PATH; test (c) uses a PATH dir empty of heimdall (helper
symlinks only, /usr/bin excluded) so heimdall is unresolved.
  (a) stub prints junk 389B-like (live dump bytes) rc0 -> PIT-STOP rc2, rc2
  (b) stub prints minimal valid PIT (BOOT block count 16384) rc0
      -> PIT-GO BOOT_bytes=67108864 img=1517568, rc0
  (c) heimdall absent -> PIT-STOP-HEIMDALL rc=127, rc4, dump written
  (d) stub rc1 empty -> PIT-STOP-HEIMDALL rc=1, rc4
Live-state: parses the existing live dump (no heimdall execution here)
and asserts its parser rc equals the audit's `live-parse-rc=` token;
on the NOT-IN-DOWNLOAD path asserts junk rc2 `BOOT-SIZE-NOT-FOUND`.

--seed: copies PITCAPTURE1-AUDIT.md to scratch, flips 67108864 ->
67108865 in the copy; audit-token asserts on the copy must FAIL rc1.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing impl/audit).
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "capture-pit.sh"
AUDIT = ROOT / "PITCAPTURE1-AUDIT.md"
PARSER = ROOT / "scripts" / "pit-parse.py"
LIVE_DUMP = ROOT / "tmp" / "phase-flash-pit.txt"
IMG = ROOT / "out" / "Mu-a71-boot-bisect.img"
SCRATCH = ROOT / "tmp" / "phase-pitcapture1"
NICE = shutil.which("nice") or "/usr/bin/nice"
BASH = shutil.which("bash") or "/usr/bin/bash"
VALID_PIT = (b"--- Entry #1 ---\n"
             b"Partition Block Count: 16384\n"
             b"Partition Name: BOOT\n")
IMG_SIZE = 1517568
BOOT_BYTES = 16384 * 4096  # 67108864

TOKENS = [
    "PIT-GO BOOT_bytes=67108864 img=1517568",
    "PIT-STOP rc2",
    "PIT-STOP-TOO-SMALL",
    "PIT-STOP-HEIMDALL rc=",
    "BOOT-SIZE-NOT-FOUND",
    "parsed_int=16384",
    "BOOT_bytes=parsed_int*4096=67108864",
    "67108864",
    "16384",
    "1517568",
    "4096",
    "old_size=",
    "new_size=",
    "heimdall print-pit",
    "tmp/phase-flash-pit.txt",
    "out/Mu-a71-boot-bisect.img",
    "bash scripts/capture-pit.sh",
    "bash scripts/flash-a71-boot.sh out/Mu-a71-boot-bisect.img",
    "test (a)", "test (b)", "test (c)", "test (d)",
    "NOT-IN-DOWNLOAD", "live-parse-rc=2", "detect_rc=1",
    "5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b",
    "size=389",
    "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.",
]
FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def make_stub(bind, payload, rc):
    """Fake heimdall: cat payload file (if any), exit rc. #!/bin/sh."""
    bind.mkdir(parents=True, exist_ok=True)
    stub = bind / "heimdall"
    lines = ["#!/bin/sh"]
    if payload is not None:
        lines.append(f"cat -- '{payload}'")
    lines.append(f"exit {rc}")
    stub.write_text("\n".join(lines) + "\n")
    stub.chmod(0o755)
    return stub


def run_capture(out_file, path_env):
    import os
    env = dict(os.environ)
    env["PATH"] = path_env
    r = subprocess.run([NICE, "-n", "10", BASH, str(SCRIPT),
                        "--out", str(out_file), "--img", str(IMG)],
                       cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
    return r.returncode, r.stdout + r.stderr


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip 67108864 token in tmp audit copy; must FAIL rc1")
    args = ap.parse_args()
    if not SCRIPT.is_file() or not AUDIT.is_file():
        print(f"BLOCKED: missing script={SCRIPT.is_file()} audit={AUDIT.is_file()}",
              file=sys.stderr)
        return 2
    if SCRATCH.resolve().parent != (ROOT / "tmp").resolve():
        print(f"BLOCKED: scratch escapes tmp: {SCRATCH}", file=sys.stderr)
        return 2
    audit_before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if args.seed:
            copy = SCRATCH / "PITCAPTURE1-AUDIT-seed.md"
            seeded = AUDIT.read_text(errors="replace").replace("67108864", "67108865")
            copy.write_text(seeded)
            check("seed: flip applied in tmp audit copy (67108865 present, 67108864 gone)",
                  "67108865" in seeded and "67108864" not in seeded)
            missing = [t for t in TOKENS if t not in seeded]
            detected = bool(missing)
            check("seed: flipped token detected by audit-token asserts", detected,
                  str(missing[:3]))
            check("seed: production audit untouched",
                  hashlib.sha256(AUDIT.read_bytes()).hexdigest() == audit_before)
            print(f"RESULT {'FAIL' if detected else 'PASS'} (seed, expected FAIL): "
                  f"failures={FAILS}")
            return 1 if detected else 0

        # Static: script never flashes; heimdall only via print-pit.
        src = SCRIPT.read_text()
        check("static: no flash invocation in capture-pit.sh",
              "flash --BOOT" not in src and "exec heimdall" not in src)
        check("static: heimdall print-pit PATH-resolved", "heimdall print-pit" in src)
        check("static: defaults tmp/phase-flash-pit.txt + bisect img",
              "tmp/phase-flash-pit.txt" in src and "out/Mu-a71-boot-bisect.img" in src)
        check("static: PIT-GO/TOO-SMALL/HEIMDALL gates present",
              "PIT-GO BOOT_bytes=" in src and "PIT-STOP-TOO-SMALL" in src
              and "PIT-STOP-HEIMDALL rc=" in src)
        check("static: parser rc2 -> PIT-STOP rc$ exit 2", '"PIT-STOP rc$PIT_RC"' in src)

        stubbin = SCRATCH / "bin"
        real_path = "/usr/bin:/bin"

        # (a) junk 389B-like, stub rc0 -> parser rc2 -> PIT-STOP rc2 rc2
        if LIVE_DUMP.is_file():
            junk = LIVE_DUMP.read_bytes()
        else:
            junk = (b"Heimdall v2.2.2\nERROR: Protocol initialisation failed!\n"
                    + b"x" * 389)[:389]
        junk_file = SCRATCH / "junk.txt"
        junk_file.write_bytes(junk)
        make_stub(stubbin, junk_file, 0)
        out_a = SCRATCH / "cap-a.txt"
        out_a.write_bytes(b"o" * 111)  # pre-seed: old_size=111
        rc, out = run_capture(out_a, f"{stubbin}:{real_path}")
        print(f"test (a) rc={rc} out={out!r}")
        check("test (a): junk capture refuses rc2", rc == 2, f"rc={rc}")
        check("test (a): BOOT-SIZE-NOT-FOUND + PIT-STOP rc2",
              "BOOT-SIZE-NOT-FOUND" in out and "PIT-STOP rc2" in out)
        check("test (a): dump == junk bytes (fresh overwrite), old/new sizes",
              out_a.read_bytes() == junk and "old_size=111" in out
              and f"new_size={len(junk)}" in out)
        check("test (a): junk is 389B-like", len(junk) == 389, f"len={len(junk)}")

        # (b) minimal valid PIT, BOOT count 16384 -> PIT-GO rc0
        valid_file = SCRATCH / "valid.txt"
        valid_file.write_bytes(VALID_PIT)
        make_stub(stubbin, valid_file, 0)
        out_b = SCRATCH / "cap-b.txt"
        check("live: bisect img size 1517568",
              IMG.is_file() and IMG.stat().st_size == IMG_SIZE,
              f"got={IMG.stat().st_size if IMG.is_file() else None}")
        rc, out = run_capture(out_b, f"{stubbin}:{real_path}")
        print(f"test (b) rc={rc} out={out!r}")
        check("test (b): valid PIT -> PIT-GO rc0", rc == 0, f"rc={rc}")
        check("test (b): PIT-GO BOOT_bytes=67108864 img=1517568",
              "PIT-GO BOOT_bytes=67108864 img=1517568" in out)
        check("test (b): parsed_int=16384 x4096 quoted",
              "parsed_int=16384" in out and "BOOT_bytes=parsed_int*4096=67108864" in out
              and "BOOT raw_token=16384" in out)
        check("test (b): fresh dump == stub payload, sizes printed",
              out_b.read_bytes() == VALID_PIT and "old_size=0" in out
              and f"new_size={len(VALID_PIT)}" in out)

        # (c) heimdall absent: PATH dir empty of heimdall (symlinks only)
        absent = SCRATCH / "bin-absent"
        absent.mkdir(parents=True, exist_ok=True)
        for tool in ["python3", "stat", "mkdir", "dirname", "sed", "head"]:
            target = shutil.which(tool)
            if target:
                link = absent / tool
                if not link.exists():
                    link.symlink_to(target)
        check("test (c): absent-bin has no heimdall",
              not (absent / "heimdall").exists())
        out_c = SCRATCH / "cap-c.txt"
        rc, out = run_capture(out_c, str(absent))
        print(f"test (c) rc={rc} out={out!r}")
        check("test (c): heimdall absent -> rc4", rc == 4, f"rc={rc}")
        check("test (c): PIT-STOP-HEIMDALL rc=127", "PIT-STOP-HEIMDALL rc=127" in out)
        check("test (c): dump file still written for diagnosis",
              out_c.is_file() and out_c.stat().st_size > 0,
              f"exists={out_c.is_file()}")

        # (d) stub rc1 empty -> PIT-STOP-HEIMDALL rc=1 rc4
        make_stub(stubbin, None, 1)
        out_d = SCRATCH / "cap-d.txt"
        rc, out = run_capture(out_d, f"{stubbin}:{real_path}")
        print(f"test (d) rc={rc} out={out!r}")
        check("test (d): stub rc1 empty -> rc4", rc == 4, f"rc={rc}")
        check("test (d): PIT-STOP-HEIMDALL rc=1", "PIT-STOP-HEIMDALL rc=1" in out)
        check("test (d): dump file still written (empty)",
              out_d.is_file() and out_d.stat().st_size == 0)

        # Live-state: parser on existing live dump (no heimdall run here)
        # must match the rc the audit states.
        audit_text = AUDIT.read_text(errors="replace")
        m = re.search(r"live-parse-rc=(\d+)", audit_text)
        check("live: audit states live-parse-rc", m is not None)
        if LIVE_DUMP.is_file() and m:
            r = subprocess.run([NICE, "-n", "10", sys.executable, str(PARSER),
                                str(LIVE_DUMP)], cwd=ROOT, capture_output=True,
                               text=True, timeout=60)
            print(f"live parser rc={r.returncode} stdout={r.stdout!r} "
                  f"stderr={r.stderr!r} audit_rc={m.group(1)}")
            check("live: parser rc == audit live-parse-rc",
                  r.returncode == int(m.group(1)), f"rc={r.returncode}")
            if "NOT-IN-DOWNLOAD" in audit_text:
                check("live: NOT-IN-DOWNLOAD junk dump rc2 BOOT-SIZE-NOT-FOUND",
                      r.returncode == 2 and "BOOT-SIZE-NOT-FOUND" in r.stdout)
                check("live: dump size=389 and sha matches audit token",
                      LIVE_DUMP.stat().st_size == 389
                      and hashlib.sha256(LIVE_DUMP.read_bytes()).hexdigest()
                      in audit_text)

        # Audit tokens
        missing = [t for t in TOKENS if t not in audit_text]
        check("audit tokens present", not missing, str(missing))
        check("audit: production audit untouched",
              hashlib.sha256(AUDIT.read_bytes()).hexdigest() == audit_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"cleanup: scratch removed, exists={SCRATCH.exists()}")


if __name__ == "__main__":
    sys.exit(main())
