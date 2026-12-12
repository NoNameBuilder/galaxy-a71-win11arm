"""FUZZFIX28 harness (stdlib): live spots for make-production-image.py.

Capacity+1 payload refused rc1 pre-write; valid synthetic execute rc0
with windows-slice sha256 == ISO sha256; empty ISO refused rc1
"is empty (0 B)" (Fix 1); non-UTF8 surrogate-named ISO dry rc0
(Fix 2). Audit tokens from FUZZFIX28-AUDIT.md (incl. end sha).
--seed flips the end-sha token in a tmp copy of the audit -> FAIL rc1.
Scratch self-cleans (tmp/phase-fuzzfix28/test/); post-cleanup rerun PASS.
"""
import hashlib
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "make-production-image.py"
AUDIT = ROOT / "FUZZFIX28-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-fuzzfix28" / "test"
END_SHA = "24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7"
START_SHA = "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49"
EXEC_SB = "2147745792"
TOKENS = ["1640380", "seed 20261240", "total_cases=220", "violations=0",
          "VERDICT CLEAN", "REHEARSAL-PASS steps=6", "1382023168",
          END_SHA]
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


def gpt_parts(img):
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
    flipped = ("0" if END_SHA[0] != "0" else "1") + END_SHA[1:]
    tmp = SCRATCH / "audit-seed.md"
    tmp.write_text(text.replace(END_SHA, flipped))
    bad = bad_tokens(tmp.read_text())
    check("seed-token-flip-detected", bool(bad), f"bad={bad}")
    # expected-fail run: detection must trip, overall FAIL rc1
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
        iso_sha = sha_file(iso)
        # capacity+1: ISO 5242881 B vs windows-bytes 5242880 -> refuse rc1, no out
        over = SCRATCH / "over.iso"
        with open(over, "wb") as f:
            for _ in range(80):
                f.write(block)
            f.write(b"X")
        over_out = SCRATCH / "over.img"
        rc, txt = run_tool("--iso", str(over), "--out", str(over_out),
                           "--allow-small-iso", "--execute",
                           "--windows-bytes", "5242880", "--size-bytes", EXEC_SB)
        check("capacity-plus1-refused", rc == 1 and not over_out.exists()
              and "exceeds Windows partition capacity" in txt
              and "Traceback" not in txt, f"rc={rc}")
        # valid synthetic execute rc0, slice sha == ISO sha
        out = SCRATCH / "out.img"
        rc, txt = run_tool("--iso", str(iso), "--out", str(out),
                           "--allow-small-iso", "--execute",
                           "--size-bytes", EXEC_SB)
        parts = gpt_parts(out) if rc == 0 and out.exists() else []
        win = [p for p in parts if p[0] == "Windows"]
        slice_ok = bool(win) and sha_file(out, win[0][1] * 512, 5242880) == iso_sha
        check("valid-execute-slice-sha", rc == 0 and slice_ok
              and [p[0] for p in parts] == ["ESP", "Windows", "userdata"]
              and "Traceback" not in txt, f"rc={rc} parts={parts}")
        # Fix 1: empty ISO refused rc1 dry+execute, no out
        zero = SCRATCH / "zero.iso"
        zero.write_bytes(b"")
        zout = SCRATCH / "zero.img"
        rc, txt = run_tool("--iso", str(zero), "--out", str(zout),
                           "--allow-small-iso", "--dry-run")
        check("empty-iso-dry-refused", rc == 1 and "is empty (0 B)" in txt
              and not zout.exists() and "Traceback" not in txt, f"rc={rc}")
        rc, txt = run_tool("--iso", str(zero), "--out", str(zout),
                           "--allow-small-iso", "--execute")
        check("empty-iso-exec-refused", rc == 1 and "is empty (0 B)" in txt
              and not zout.exists() and "Traceback" not in txt, f"rc={rc}")
        # Fix 2: non-UTF8 (surrogateescape) ISO name dry rc0
        surr_b = str(SCRATCH).encode() + b"/bad\xff.iso"
        surr = surr_b.decode("utf-8", "surrogateescape")
        with open(surr, "wb") as f:
            for _ in range(80):
                f.write(block)
        bout = str(SCRATCH / "surr.img").encode()
        r = subprocess.run([b"nice", b"-n", b"10", sys.executable.encode(),
                            str(SCRIPT).encode(), b"--allow-small-iso",
                            b"--iso", surr_b, b"--out", bout, b"--dry-run"],
                           cwd=str(ROOT), capture_output=True, timeout=30)
        txt = (r.stdout + r.stderr).decode("utf-8", "replace")
        check("surrogate-iso-dry-rc0", r.returncode == 0
              and "Traceback" not in txt and "PLAN Windows LBA" in txt,
              f"rc={r.returncode}")
        # audit tokens + current script sha
        text = AUDIT.read_text() if AUDIT.exists() else ""
        check("audit-tokens", not bad_tokens(text), f"bad={bad_tokens(text)}")
        check("script-sha-current",
              hashlib.sha256(SCRIPT.read_bytes()).hexdigest() == END_SHA, "")
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
