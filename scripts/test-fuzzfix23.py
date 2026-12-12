#!/usr/bin/env python3
"""FUZZFIX23 harness. Stdlib only.

default                 validate FUZZ23-AUDIT.md + FUZZFIX23-AUDIT.md + logs +
                        live sha256 tokens, run live spots in
                        tmp/phase-fuzzfix23/ (traversal refused, valid
                        synthetic rc0, bomb cap), remove scratch, assert absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token audit copy under tmp/phase-fuzzfix23/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Any other mode leaves the scratch dir absent. Exit 0=PASS 1=FAIL.
"""
import gzip
import hashlib
import os
import shutil
import struct
import subprocess
import sys
import time
import uuid
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix23"
EXTRACT = ROOT / "scripts/extract-stock-drivers.py"
NEEDLES = [
    "20261235",
    "cases=154 violations=58",
    "VERDICT VIOLATIONS-FOUND",
    "cases=154 violations=0",
    "VERDICT NONE-FOUND",
    "wall_s=25.5",
    "wall_s=20.5",
    "65544",
    "extracted 42 drivers, missing 0: none",
    "out.parent / rel",
    "MAX_DECOMPRESSED",
    "67108864",
    "c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916",
    "refuse-write-before-parse",
    "symlink-traversal",
    "write-traceback",
    "bomb-cap",
    "input-inside-output",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix23-run-prefix.log": ["cases=154 violations=58", "VERDICT VIOLATIONS-FOUND"],
    "logs/phase-fuzzfix23-run-postfix.log": ["cases=154 violations=0", "VERDICT NONE-FOUND", "wall_s=20.5"],
    "logs/phase-fuzzfix23-bomb-prefix.log": ["child_maxrss_KiB=219428"],
    "logs/phase-fuzzfix23-bomb-postfix.log": ["exceeds 67108864-byte cap", "child_maxrss_KiB=153844"],
    "logs/phase-fuzzfix23-baseline.log": ["extracted 42 drivers, missing 0: none"],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def _section(kind, payload):
    s = struct.pack("<I", (4 + len(payload)) | (kind << 24)) + payload
    return s + b"\x00" * (-len(s) % 4)


def build_image(path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("extmod", EXTRACT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    entries, seed = [], 1
    for name in sorted(mod.DRIVERS):
        ui = name.encode("utf-16-le") + b"\x00\x00"
        pe = b"MZ" + bytes([seed % 251]) * 14
        dep = b"\x06" + bytes([seed % 251]) * 4
        body = b"".join([_section(0x15, ui), _section(0x10, pe), _section(0x13, dep)])
        hdr = bytearray(24)
        hdr[0:16] = uuid.UUID(int=seed).bytes_le
        hdr[0x12] = 0x07
        size = 24 + len(body)
        hdr[0x14] = size & 0xFF; hdr[0x15] = (size >> 8) & 0xFF; hdr[0x16] = (size >> 16) & 0xFF
        entries.append(bytes(hdr) + body); seed += 1
    for name in mod.RAWFILES:
        ui = name.encode("utf-16-le") + b"\x00\x00"
        body = _section(0x15, ui) + _section(0x19, b"RAW:" + name.encode())
        hdr = bytearray(24)
        hdr[0:16] = uuid.UUID(int=seed).bytes_le
        hdr[0x12] = 0x07
        size = 24 + len(body)
        hdr[0x14] = size & 0xFF; hdr[0x15] = (size >> 8) & 0xFF; hdr[0x16] = (size >> 16) & 0xFF
        entries.append(bytes(hdr) + body); seed += 1
    total = 0x10008
    fv = bytearray(total)
    struct.pack_into("<Q", fv, 0x20, total)
    fv[0x28:0x2C] = b"_FVH"
    struct.pack_into("<H", fv, 0x30, 56)
    p = 56
    for e in entries:
        fv[p:p + len(e)] = e
        p += (len(e) + 7) & ~7
    path.write_bytes(gzip.compress(bytes(fv)))
    return mod


def run(args, timeout=10):
    t = time.time()
    try:
        p = subprocess.run(["nice", "-n", "10", "python3"] + [str(a) for a in args],
                           capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr, time.time() - t
    except subprocess.TimeoutExpired:
        return -1, "", "TIMEOUT", time.time() - t


def live_cases(fails):
    work = SCRATCH / "live"
    work.mkdir(parents=True, exist_ok=True)
    img = work / "xbl.img"
    mod = build_image(img)

    def check(tag, cond, detail=""):
        print(f"{'ok  ' if cond else 'FAIL'} live {tag} {detail}")
        if not cond:
            fails.append(f"live:{tag}:{detail}")

    # 1. traversal member name refused-by-construction: valid FV inside a
    #    zip member named ../../evil extracts rc0 to safe paths only.
    zpath = work / "evil.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_STORED) as z:
        z.writestr("../../evil", img.read_bytes())
    out1 = work / "o1"
    rc, so, se, _ = run([EXTRACT, zpath, out1])
    efi = sorted(out1.rglob("*.efi"))
    check("zip-traversal-member", rc == 0 and len(efi) == 42 and "Traceback" not in se
          and not (work / "evil").exists() and not (ROOT / "tmp/evil").exists(),
          f"rc={rc} efi={len(efi)}")
    # 2. symlink in out tree refused, sentinel untouched, zero writes.
    out2 = work / "o2"; sent = work / "sentinel_dir"
    out2.mkdir(parents=True, exist_ok=True); sent.mkdir(exist_ok=True)
    (sent / "keep.txt").write_bytes(b"SENTINEL")
    os.symlink(sent, out2 / "TzDxe")
    rc, so, se, _ = run([EXTRACT, img, out2])
    check("symlink-traversal-refused", rc == 1 and "unsafe output path" in se
          and "Traceback" not in se and (sent / "keep.txt").read_bytes() == b"SENTINEL"
          and sorted(p.name for p in sent.iterdir()) == ["keep.txt"],
          f"rc={rc} err={se.strip()[:60]!r}")
    # 3. valid synthetic rc0 (FUZZFIX3 baseline shape).
    out3 = work / "o3"
    rc, so, se, _ = run([EXTRACT, img, out3])
    raw_ok = (work / "RawFiles" / "SecParti.cfg").is_file()
    check("valid-synthetic-rc0", rc == 0 and "extracted 42 drivers, missing 0: none" in so
          and len(list(out3.rglob("*.efi"))) == 42 and raw_ok, f"rc={rc}")
    # 4. garbage refuse leaves no out dir behind.
    bad = work / "bad.img"; bad.write_bytes(b"GARBAGE" * 64)
    out4 = work / "o4"
    rc, so, se, _ = run([EXTRACT, bad, out4])
    check("refuse-no-writes", rc == 1 and "no DXE firmware volume found" in se
          and not out4.exists(), f"rc={rc}")
    # 5. bomb cap: 100MB of zeros behind one gzip header.
    bomb = work / "bomb.img"
    bomb.write_bytes(gzip.compress(b"\x00" * 100_000_000, compresslevel=1, mtime=0))
    out5 = work / "o5"
    rc, so, se, dur = run([EXTRACT, bomb, out5], timeout=10)
    ok = rc == 1 and "exceeds 67108864-byte cap" in se and "Traceback" not in se and dur < 4 and not out5.exists()
    print(f"BOMB-CAP-{'OK' if ok else 'FAIL'} rc={rc} dur_s={dur:.2f} cap_token={'exceeds 67108864-byte cap' in se}")
    check("bomb-cap", ok, f"rc={rc} dur={dur:.2f}")
    _ = mod


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        t1 = read_or_fail(ROOT / "FUZZ23-AUDIT.md")
        t2 = read_or_fail(ROOT / "FUZZFIX23-AUDIT.md")
        if t1 is None or t2 is None:
            return 1
        text = t1 + t2
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(text.replace("cases=154 violations=0", "cases=154 violations=9"))
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped cases=154 violations=0->9 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        print("FAIL")
        return 1
    fails = []
    t1 = read_or_fail(ROOT / "FUZZ23-AUDIT.md")
    t2 = read_or_fail(ROOT / "FUZZFIX23-AUDIT.md")
    if t1 is None or t2 is None:
        print("FAIL")
        return 1
    fails += validate(t1 + t2)
    digest = hashlib.sha256(EXTRACT.read_bytes()).hexdigest()
    if digest not in (t1 + t2):
        print(f"FAIL missing live sha256 token {digest[:16]}...")
        fails.append("live-sha")
    flipped = (t1 + t2).replace("cases=154 violations=0", "cases=154 violations=9")
    if validate(flipped):
        print("ok   seed(internal): flipped violations=0->9 rejected")
    else:
        print("FAIL seed(internal): flipped violations accepted")
        fails.append("seed-internal")
    flipped2 = (t1 + t2).replace("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND")
    if validate(flipped2):
        print("ok   seed(internal): flipped verdict NONE-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    live_cases(fails)
    shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        print(f"FAIL scratch still present after cleanup: {SCRATCH}")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
