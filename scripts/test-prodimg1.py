#!/usr/bin/env python3
"""PRODIMG1 harness (stdlib only): runs tests a-e LIVE in scratch.

Scratch only tmp/phase-prodimg1/test/, removed on exit. Outputs are
scratch images only -- never the real out/ production image.
  a ISO absent (env WIN11ARM_ISO unset + nonexistent path) -> rc1
  b dry-run with synthetic ISO >= floor -> plan rc0, no out written
  c --execute synthetic at exact minimum size -> GPT re-parse matches plan
  d out-exists without --force -> rc1
  e undersize --size-bytes -> rc1
Seed: --seed-only flips a token in a tmp copy of PRODIMG1-AUDIT.md -> FAIL rc1.
Default run also does the seed sub-check in memory and asserts audit tokens.
"""
import hashlib
import os
import re
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-prodimg1" / "test"
TOOL = ROOT / "scripts" / "make-production-image.py"
AUDIT = ROOT / "PRODIMG1-AUDIT.md"
SEED_ONLY = "--seed-only" in sys.argv[1:]
FAILS = []

TOKENS = [
    "PRODIMG1",
    "838825984",
    "524288000",
    "61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65",
    "703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0",
    "IMPLEMENTATION-LIMIT",
    "WIN11ARM_ISO unset",
    "tests a-e",
]
ISO_BYTES = 524288001  # >524288000 floor class; windows sectors = ceil(/512)


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def audit_fails(text):
    return [t for t in TOKENS if t not in text]


def run_tool(args, env_unset_iso=True):
    env = dict(os.environ)
    if env_unset_iso:
        env.pop("WIN11ARM_ISO", None)
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(TOOL)] + args,
                       capture_output=True, text=True, cwd=str(ROOT), env=env, timeout=55)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def parse_plan(out_text):
    parts = {}
    order = []
    for ln in out_text.splitlines():
        m = re.match(r"PLAN (\S+) LBA \[(\d+),(\d+)\] sectors=(\d+) bytes=(\d+) offset=(\d+)", ln)
        if m:
            name = m.group(1)
            order.append(name)
            parts[name] = {"first": int(m.group(2)), "last": int(m.group(3)),
                           "sectors": int(m.group(4)), "bytes": int(m.group(5)),
                           "offset": int(m.group(6))}
    m = re.search(r"minimum_total_bytes=(\d+)", out_text)
    return order, parts, (int(m.group(1)) if m else None)


def parse_gpt(path):
    """Independent GPT re-parse: header CRC, entries CRC, name/first/last."""
    data = Path(path).read_bytes()
    total = len(data) // 512
    hdr = data[512:512 + 92]
    sig, _rev, hsz, hcrc, _r, my, alt, fu, lu, _g, elb, num, esz, ecrc = struct.unpack_from("<8sIIIIQQQQ16sQIII", hdr, 0)
    assert sig == b"EFI PART" and my == 1 and alt == total - 1, (sig, my, alt, total)
    calc = zlib.crc32(hdr[:16] + b"\0\0\0\0" + hdr[20:hsz]) & 0xFFFFFFFF
    assert hcrc == calc, f"header crc {hcrc:#x} != {calc:#x}"
    raw = data[elb * 512:elb * 512 + num * esz]
    assert zlib.crc32(raw) & 0xFFFFFFFF == ecrc, "entries crc mismatch"
    out = []
    for i in range(num):
        e = raw[i * esz:(i + 1) * esz]
        if e[:16] == b"\0" * 16:
            continue
        _t, _u, first, last, _a = struct.unpack_from("<16s16sQQQ", e, 0)
        name = e[56:].decode("utf-16-le").split("\0")[0]
        out.append((name, first, last))
    return out


def cleanup():
    shutil.rmtree(WORK, ignore_errors=True)
    try:
        WORK.parent.rmdir()
    except OSError:
        pass


def main():
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    try:
        if SEED_ONLY:
            text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
            bad = text.replace("838825984", "838825999")
            (WORK / "seed-audit.md").write_text(bad)
            fails = audit_fails(bad)
            # Seed mode asserts the (flipped) copy as if it were the audit:
            # the token assert FAILs -> rc1, proving the harness discriminates.
            check("seed-audit-token-eq-expected", not fails,
                  f"missing={fails} (flipped 838825984->838825999 in tmp copy; expected FAIL rc1)")
            print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
            return 1 if FAILS else 0

        # audit tokens (seed sub-check done in memory below)
        atext = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
        check("audit-tokens-present", not audit_fails(atext), f"missing={audit_fails(atext)}")
        flipped = atext.replace("838825984", "838825999")
        check("seed-subcheck-flipped-token-rejected", bool(audit_fails(flipped)),
              "838825984->838825999 rejected")

        # config var NAMES only: WIN11ARM_ISO must be absent (never print values)
        keys = []
        cfg = ROOT / "config" / "a71.env"
        if cfg.exists():
            keys = [ln.split("=", 1)[0].strip() for ln in cfg.read_text().splitlines()
                    if "=" in ln and not ln.strip().startswith("#")]
        check("config-no-WIN11ARM_ISO", "WIN11ARM_ISO" not in keys, f"config keys={keys}")

        synth_iso = WORK / "synth.iso"
        with open(synth_iso, "wb") as f:
            f.write(b"SYNTHETIC-PRODIMG1-ISO\n")
            f.truncate(ISO_BYTES)

        # (a) ISO absent: nonexistent path, and no --iso with env unset
        out_a = WORK / "a.img"
        rc, out = run_tool(["--iso", str(WORK / "nope.iso"), "--out", str(out_a)])
        print(out.rstrip())
        check("a-iso-absent-nonexistent-rc1", rc == 1 and "FAIL" in out and "ISO" in out
              and "Traceback" not in out and not out_a.exists(), f"rc={rc}")
        rc, out = run_tool(["--out", str(out_a)])
        print(out.rstrip())
        check("a-iso-unset-env-rc1", rc == 1 and "WIN11ARM_ISO unset" in out
              and "Traceback" not in out and not out_a.exists(), f"rc={rc}")
        tiny = WORK / "tiny.iso"
        tiny.write_bytes(b"x" * 1024)
        rc, out = run_tool(["--iso", str(tiny), "--out", str(out_a)])
        print(out.rstrip())
        check("a2-iso-below-floor-rc1", rc == 1 and "below minimum" in out
              and "Traceback" not in out and not out_a.exists(), f"rc={rc}")

        # (b) dry-run (default) with synthetic ISO >= floor
        out_b = WORK / "b.img"
        rc, out = run_tool(["--iso", str(synth_iso), "--out", str(out_b)])
        print(out.rstrip())
        order, parts, min_bytes = parse_plan(out)
        # Default total is 32 GiB, so userdata bytes in plan are the huge
        # remainder; the minimum-size userdata (incl future pe) is derived
        # from min_bytes: min_sectors - (34 + ESP + Windows + 34 tail).
        min_ud_sectors = (min_bytes // 512 - 68 - parts["ESP"]["sectors"]
                          - parts["Windows"]["sectors"]) if min_bytes and parts else None
        check("b-dry-run-plan-rc0-no-out", rc == 0 and order == ["ESP", "Windows", "userdata"]
              and min_ud_sectors == 1640380 and "838825984" in out
              and "includes future pe 1638332" in out
              and "deploy-winpe-pe.py" in out and "created later" in out
              and "DRY-RUN" in out and "Traceback" not in out and not out_b.exists(),
              f"rc={rc} order={order} min_bytes={min_bytes} min_ud={min_ud_sectors}")
        check("b-plan-layout-math", parts.get("ESP", {}).get("bytes") == 536870912
              and parts.get("Windows", {}).get("sectors") == (ISO_BYTES + 511) // 512
              and min_bytes is not None and min_bytes % 512 == 0, f"parts={parts}")

        # (c) execute at exact minimum size, GPT re-parse vs plan
        out_c = WORK / "c.img"
        rc, out = run_tool(["--iso", str(synth_iso), "--out", str(out_c),
                            "--size-bytes", str(min_bytes), "--execute"])
        print(out.rstrip())
        order_c, parts_c, _ = parse_plan(out)
        got = []
        parse_err = ""
        try:
            got = parse_gpt(out_c)
        except Exception as e:
            parse_err = str(e)
        expect = [(n, parts_c[n]["first"], parts_c[n]["last"]) for n in order_c]
        sizes_ok = all((l - f + 1) * 512 == parts_c[n]["bytes"] for n, f, l in got) if got else False
        marker_ok = False
        if out_c.exists() and got:
            # SEAMFIX1/PRODPAYLOAD1: placeholder marker lives at ESP start;
            # Windows slice start holds raw ISO bytes (payload copy).
            with open(out_c, "rb") as f:
                f.seek(parts_c["ESP"]["offset"])
                marker_ok = b"IMPLEMENTATION-LIMIT" in f.read(512)
        img_sha = sha256(out_c) if out_c.exists() else ""
        check("c-execute-gpt-reparse-matches-plan", rc == 0 and got == expect and sizes_ok
              and marker_ok and "Traceback" not in out,
              f"rc={rc} got={got} expect={expect} marker={marker_ok} err={parse_err}")
        check("c-execute-size-and-sha", out_c.exists() and out_c.stat().st_size == min_bytes
              and len(img_sha) == 64, f"size={out_c.stat().st_size if out_c.exists() else None} sha256={img_sha}")

        # (d) out exists without --force
        rc, out = run_tool(["--iso", str(synth_iso), "--out", str(out_c),
                            "--size-bytes", str(min_bytes), "--execute"])
        print(out.rstrip())
        check("d-out-exists-no-force-rc1", rc == 1 and "already exists" in out
              and "Traceback" not in out and sha256(out_c) == img_sha, f"rc={rc}")

        # (e) undersize --size-bytes
        out_e = WORK / "e.img"
        rc, out = run_tool(["--iso", str(synth_iso), "--out", str(out_e), "--size-bytes", "1048576"])
        print(out.rstrip())
        check("e-undersize-size-bytes-rc1", rc == 1 and "below minimum" in out
              and "Traceback" not in out and not out_e.exists(), f"rc={rc}")

        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
