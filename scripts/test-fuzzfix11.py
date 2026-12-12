"""FUZZFIX11 harness (stdlib): live layout spots for make-production-image.py.

Below-minimum size-bytes rc1 with exact-numbers message (incl. the fixed
--windows-bytes source label), execute GPT re-parse (NO pe entry, userdata
>=1640380 sectors, windows slice sha == ISO sha), oversize refused pre-write,
plan token. Audit tokens from FUZZFIX11-AUDIT.md. --seed flips the prodimg
sha token in a tmp copy of the audit -> FAIL rc1. Scratch self-cleans
(tmp/phase-fuzzfix11/test/); post-cleanup rerun PASS.
"""
import hashlib
import re
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "make-production-image.py"
AUDIT = ROOT / "FUZZFIX11-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-fuzzfix11" / "test"
TOKENS = ["1640380", "seed 20261223", "total_cases=163", "violations=0",
          "VERDICT CLEAN", "REHEARSAL-PASS steps=6", "1382023168",
          "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49"]
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def sha_file(p, off=0, n=None):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        f.seek(off)
        left = n
        while left is None or left > 0:
            c = f.read(1 << 20 if left is None else min(1 << 20, left))
            if not c:
                break
            h.update(c)
            if left is not None:
                left -= len(c)
    return h.hexdigest()


def run_tool(*args):
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(SCRIPT), *args],
                       cwd=ROOT, capture_output=True, text=True, timeout=30)
    return r.returncode, r.stdout + r.stderr


def gpt_names(img):
    with open(img, "rb") as f:
        f.seek(512)
        hdr = f.read(512)
        assert hdr[:8] == b"EFI PART"
        elba, nent, esz, ecrc = struct.unpack_from("<QIII", hdr, 72)
        f.seek(elba * 512)
        ents = f.read(nent * esz)
        assert zlib.crc32(ents) & 0xFFFFFFFF == ecrc
        out = []
        for i in range(nent):
            e = ents[i * esz:(i + 1) * esz]
            if e[:16] == b"\0" * 16:
                continue
            first, last = struct.unpack_from("<QQ", e, 32)
            out.append((e[56:128].decode("utf-16-le").rstrip("\0"), first, last))
    return out


def bad_tokens(text):
    return [t for t in TOKENS if t not in text]


def seed_mode():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    text = AUDIT.read_text()
    sha = "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49"
    flipped = ("0" if sha[0] != "0" else "1") + sha[1:]
    tmp = SCRATCH / "audit-seed.md"
    tmp.write_text(text.replace(sha, flipped))
    bad = bad_tokens(tmp.read_text())
    check("seed-token-flip-detected", bool(bad), f"bad={bad}")
    print("OVERALL FAIL (seed expected-fail run)")
    return 1


def main():
    if "--seed" in sys.argv[1:]:
        return seed_mode()
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        block = bytes(((i * 31 + (i >> 8) * 7 + 13) & 0xFF) for i in range(65536))
        iso = SCRATCH / "a.iso"
        with open(iso, "wb") as f:
            for _ in range(80):
                f.write(block)
        out = SCRATCH / "out.img"
        # below-floor: min(5MiB ISO)=2699264s=1382023168B; one sector under -> rc1 exact numbers
        rc, txt = run_tool("--iso", str(iso), "--out", str(out), "--allow-small-iso",
                           "--dry-run", "--size-bytes", "1382022656")
        check("belowfloor-rc1-exact-numbers",
              rc == 1 and "below minimum 1382023168 B (2699264 sectors)" in txt
              and "1640380" in txt and "Traceback" not in txt and not out.exists(), f"rc={rc}")
        # fixed label: explicit windows-bytes sector source in the message
        rc, txt = run_tool("--iso", str(iso), "--out", str(out), "--allow-small-iso",
                           "--dry-run", "--windows-bytes", "6291456",
                           "--size-bytes", "1382023168")
        check("belowfloor-wb-label",
              rc == 1 and "below minimum 1383071744 B (2701312 sectors)" in txt
              and "--windows-bytes 6291456 B ceil/512" in txt, f"rc={rc}")
        # execute (default sparse total): GPT no-pe, userdata floor, slice sha, plan token
        iso_sha = sha_file(iso)
        rc, txt = run_tool("--iso", str(iso), "--out", str(out), "--allow-small-iso", "--execute")
        parts = gpt_names(out) if rc == 0 and out.exists() else []
        ud = [p for p in parts if p[0] == "userdata"]
        win = [p for p in parts if p[0] == "Windows"]
        slice_ok = bool(win) and sha_file(out, win[0][1] * 512, 5242880) == iso_sha
        check("execute-gpt-no-pe", rc == 0 and [p[0] for p in parts] == ["ESP", "Windows", "userdata"],
              f"rc={rc} parts={parts}")
        check("execute-userdata-floor",
              bool(ud) and ud[0][2] - ud[0][1] + 1 >= 1640380, f"{ud}")
        check("execute-slice-sha", slice_ok, "")
        check("plan-token", "no pe GPT entry created by this tool" in txt
              and "PLAN userdata LBA" in txt and "Traceback" not in txt, "")
        # oversize refused pre-write
        over_out = SCRATCH / "over.img"
        rc, txt = run_tool("--iso", str(iso), "--out", str(over_out), "--allow-small-iso",
                           "--execute", "--windows-bytes", "5242368")
        check("oversize-refused-prewrite", rc == 1 and not over_out.exists()
              and "exceeds Windows partition capacity" in txt, f"rc={rc}")
        # audit tokens
        text = AUDIT.read_text() if AUDIT.exists() else ""
        check("audit-tokens", not bad_tokens(text), f"bad={bad_tokens(text)}")
        check("script-sha-current",
              hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
              == "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49", "")
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
