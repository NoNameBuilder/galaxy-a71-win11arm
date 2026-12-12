#!/usr/bin/env python3
"""FUZZFIX31 harness. Stdlib only.

default                 validate FUZZ31-AUDIT.md + FUZZFIX31-AUDIT.md + logs +
                        fixed pusher sha; live spots in tmp/phase-fuzzfix31/
                        (inverted-pe refuse rc1 image-unchanged; valid scratch
                        push rc0 slice-sha match + outside-slice untouched);
                        then remove scratch and assert absent. PASS.
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix31/,
                        validate must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import hashlib, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix31"
LIVE = SCRATCH / "live"
SECTOR = 512
TOTAL = 8192

FUZZ_NEEDLES = [
    "seed=20261243",
    "cases_total=166 cases_by_class={'A': 86, 'B': 44, 'C': 10, 'R': 26}",
    "violations_total=23 violations_by_kind={'argparse-rc2': 5, 'refusal-changed-image': 10, 'unexpected-refuse-or-badrc': 4, 'unexpected-success-or-badrc': 4}",
    "violating_cases=19 rc_dist={'0': 36, '1': 125, '2': 5}",
    "fuzz_wall_s=8.0",
    "VERDICT VIOLATIONS-FOUND",
    "b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca",
    "b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b",
    "wrote 1056768 B, pe-image was 1048576 B",
    "img-\\xff.bin",
]
FIX_NEEDLES = [
    "VERDICT FIXED",
    "VERDICT NONE-FOUND",
    "cases_total=166 cases_by_class={'A': 86, 'B': 44, 'C': 10, 'R': 26}",
    "violations_total=0",
    "rc_dist={'0': 36, '1': 130} max_case_s=0.58 fuzz_wall_s=7.4",
    "0a1a38acd711c1026efe29be7c0b598af44e97217c8701871b3a8b9b6a83b9b8",
    "b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca",
    "RESULT PASS: 0 failure(s), 48 checks",
    "4fe590374f0b4239f100b9e448014d94058d3128486d05d354e0d65f0597566f",
    "REAL-SPOT-PASS",
    "inverted_pe=REFUSED-RC1-CLEAN",
    "valid_push=RC0-SLICE-SHA-MATCH",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix31-run.log": ["cases_total=166", "violations_total=23", "VERDICT VIOLATIONS-FOUND"],
    "logs/phase-fuzzfix31-run-post.log": ["violations_total=0", "VERDICT NONE-FOUND", "fuzz_wall_s=7.4"],
    "logs/phase-fuzzfix31-baseline-winpepush1.log": ["RESULT PASS: 0 failure(s), 48 checks"],
    "logs/phase-fuzzfix31-baseline-real.log": ["REAL-SPOT-PASS", "4fe590374f0b4239f100b9e448014d94058d3128486d05d354e0d65f0597566f"],
    "logs/phase-fuzzfix31-seed.log": ["seed: flipped violations_total=0->9", "RESULT FAIL (seed, expected)"],
}
PUSHER_SHA = "0a1a38acd711c1026efe29be7c0b598af44e97217c8701871b3a8b9b6a83b9b8"

def validate(text, needles):
    return [f"missing token: {n[:80]}" for n in needles if n not in text]

def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()

def sha_range(p, off, n):
    h = hashlib.sha256(); left = n
    with open(p, "rb") as f:
        f.seek(off)
        while left > 0:
            c = f.read(min(1 << 20, left))
            if not c: break
            h.update(c); left -= len(c)
    return h.hexdigest()

def crc(b): return zlib.crc32(b) & 0xFFFFFFFF

def build_gpt(path, entries):
    raw = bytearray(128 * 128)
    for i, (name, first, last) in enumerate(entries):
        struct.pack_into("<16s16sQQQ", raw, i * 128,
                         uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7").bytes_le,
                         uuid.UUID(int=i + 1).bytes_le, first, last, 0)
        raw[i * 128 + 56:(i + 1) * 128] = name.encode("utf-16-le").ljust(72, b"\0")
    ecrc = crc(bytes(raw))
    def hdr(my, alt, ent_lba):
        h = bytearray(SECTOR)
        struct.pack_into("<8sIIIIQQQQ16sQIII", h, 0, b"EFI PART", 0x00010000, 92, 0, 0,
                         my, alt, 34, TOTAL - 34, uuid.UUID(int=0xA71).bytes_le, ent_lba, 128, 128, ecrc)
        struct.pack_into("<I", h, 16, crc(bytes(h[:92])))
        return bytes(h)
    with open(path, "wb") as f:
        f.truncate(TOTAL * SECTOR)
        f.seek(2 * SECTOR); f.write(bytes(raw))
        f.seek((TOTAL - 33) * SECTOR); f.write(bytes(raw))
        f.seek(SECTOR); f.write(hdr(1, TOTAL - 1, 2))
        f.seek((TOTAL - 1) * SECTOR); f.write(hdr(TOTAL - 1, 1, TOTAL - 33))

def push(img, pay, execute=True):
    cmd = ["nice", "-n", "10", sys.executable, str(ROOT / "scripts/push-winpe-contents.py"),
           str(img), "--pe-image", str(pay)] + (["--execute"] if execute else [])
    return subprocess.run(cmd, capture_output=True, text=True, timeout=20, cwd=str(ROOT))

def run_live():
    fails = []
    LIVE.mkdir(parents=True, exist_ok=True)
    pay = LIVE / "pay.bin"
    pay.write_bytes((b"FUZZ31-LIVE-PAYLOAD" * 700)[:12345])
    # spot 1: inverted pe refused rc1 clean, image unchanged
    inv = LIVE / "inv.img"
    build_gpt(inv, [("ESP", 34, 2047), ("userdata", 2048, 4095), ("pe", 5000, 4999)])
    sha0 = sha256(inv)
    r = push(inv, pay)
    out = r.stdout + r.stderr
    if r.returncode == 1 and "Traceback" not in out and sha256(inv) == sha0:
        print("ok   live inverted-pe refuse rc=1 clean image-unchanged (inverted_pe=REFUSED-RC1-CLEAN)")
    else:
        print(f"FAIL live inverted-pe rc={r.returncode} out={out.strip()[-300:]!r}")
        fails.append("live-inverted-pe")
    # spot 2: valid push rc0, slice sha == payload sha, outside untouched
    ok = LIVE / "ok.img"
    build_gpt(ok, [("ESP", 34, 2047), ("userdata", 2048, 4095), ("pe", 4096, 6143)])
    off = 4096 * SECTOR; n = pay.stat().st_size
    pre = sha_range(ok, 0, off); suf = sha_range(ok, off + n, ok.stat().st_size - off - n)
    r = push(ok, pay)
    out = r.stdout + r.stderr
    slice_ok = sha_range(ok, off, n) == sha256(pay)
    outside_ok = sha_range(ok, 0, off) == pre and sha_range(ok, off + n, ok.stat().st_size - off - n) == suf
    if r.returncode == 0 and slice_ok and outside_ok and "Traceback" not in out:
        print("ok   live valid push rc=0 slice-sha==payload outside-untouched (valid_push=RC0-SLICE-SHA-MATCH)")
    else:
        print(f"FAIL live valid-push rc={r.returncode} slice_ok={slice_ok} outside_ok={outside_ok} out={out.strip()[-300:]!r}")
        fails.append("live-valid-push")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    fix_text = read_or_fail(ROOT / "FUZZFIX31-AUDIT.md")
    if arg == "--seed":
        if fix_text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(fix_text.replace("violations_total=0", "violations_total=9"))
        fails = validate(seed_path.read_text(errors="replace"), FIX_NEEDLES)
        print(f"seed: flipped violations_total=0->9 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    fails = []
    fuzz_text = read_or_fail(ROOT / "FUZZ31-AUDIT.md")
    if fuzz_text is not None:
        ff = validate(fuzz_text, FUZZ_NEEDLES)
        for f in ff: print(f"FAIL FUZZ31 {f}")
        fails += [f"fuzz31:{x}" for x in ff]
    if fix_text is not None:
        ff = validate(fix_text, FIX_NEEDLES)
        for f in ff: print(f"FAIL FUZZFIX31 {f}")
        fails += [f"fuzzfix31:{x}" for x in ff]
    got = sha256(ROOT / "scripts/push-winpe-contents.py")
    if got == PUSHER_SHA:
        print(f"ok   sha256 scripts/push-winpe-contents.py == {PUSHER_SHA[:16]}...")
    else:
        print(f"FAIL sha256 pusher: got {got} want {PUSHER_SHA}")
        fails.append("sha:pusher")
    if fix_text is not None:
        if validate(fix_text.replace("violations_total=0", "violations_total=9"), FIX_NEEDLES):
            print("ok   seed(internal): flipped violations_total=0->9 rejected")
        else:
            print("FAIL seed(internal): flipped violations accepted"); fails.append("seed-internal")
    for relpath, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / relpath)
        if lt is None:
            fails.append(f"log-missing:{relpath}"); continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {relpath}: {n[:80]}")
                fails.append(f"log:{relpath}:{n[:40]}")
    try:
        fails += run_live()
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH}")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
