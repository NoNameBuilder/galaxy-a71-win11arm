#!/usr/bin/env python3
"""Live spots for FUZZFIX30 (scripts/deploy-winpe-pe.py), scratch only.

Spots: corrupt header-CRC --execute refuses rc1 with full logical sha256
(sparse-aware) unchanged and no .bak-gpt; valid seam-geometry scratch
image --execute rc0 then independent reparse pe=[1060898,2699229]
1638332 sectors, userdata shrunk exactly, other entries unchanged,
sentinels unchanged. Audit-token checks pin FUZZFIX30-AUDIT.md to the
live deploy sha256.

--seed: flip first hex digit of the deploy sha in a scratch copy of
the audit text used for token checks -> OVERALL FAIL rc1 (expected).
Scratch tmp/phase-fuzzfix30/ removed at exit; absent-after is checked.
Exit 0 PASS, 1 FAIL, 2 BLOCKED. Stdlib only, nice -n 10 subprocesses.
"""
import argparse, hashlib, os, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEPLOY = ROOT / "scripts/deploy-winpe-pe.py"
AUDIT = ROOT / "FUZZFIX30-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-fuzzfix30"
LIVE = SCRATCH / "live"
SECTOR = 512
TOTAL = 2699264
SHRINK = 1638332
HDR_FMT = "<8sIIIIQQQQ16sQIII"
FAILURES = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok: FAILURES.append(name)
    return ok

def crc(b): return zlib.crc32(b) & 0xFFFFFFFF

def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()

def sha_sparse(p):
    """Full logical sha256; holes fed as zero chunks via SEEK_DATA/HOLE."""
    size = p.stat().st_size
    h = hashlib.sha256(); zero = b"\0" * (1 << 20)
    fd = os.open(p, os.O_RDONLY)
    try:
        try: os.lseek(fd, 0, os.SEEK_DATA)
        except OSError: os.lseek(fd, 0, os.SEEK_SET)
        pos = 0
        while pos < size:
            try: data_at = os.lseek(fd, pos, os.SEEK_DATA)
            except OSError: data_at = size
            if data_at > pos:
                n = data_at - pos
                while n > 0:
                    m = min(n, len(zero)); h.update(zero[:m]); n -= m
                pos = data_at
            if pos >= size: break
            try: hole_at = os.lseek(fd, pos, os.SEEK_HOLE)
            except OSError: hole_at = size
            os.lseek(fd, pos, os.SEEK_SET)
            left = hole_at - pos
            while left > 0:
                chunk = os.read(fd, min(left, 1 << 20))
                if not chunk: break
                h.update(chunk); left -= len(chunk)
            pos = hole_at
    finally:
        os.close(fd)
    return h.hexdigest()

def entry(typ, uniq_int, first, last, name):
    e = struct.pack("<16s16sQQQ", typ.bytes_le, uuid.UUID(int=uniq_int).bytes_le, first, last, 0)
    return e + name.encode("utf-16-le").ljust(72, b"\0")

def header(my, alt, ent_lba, guid, ent_crc):
    h = struct.pack(HDR_FMT, b"EFI PART", 0x10000, 92, 0, 0, my, alt, 34, TOTAL - 34,
                    guid.bytes_le, ent_lba, 32, 128, ent_crc)
    return h[:16] + struct.pack("<I", crc(h)) + h[20:]

def build(path):
    esp_t = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
    win_t = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
    ents = entry(esp_t, 1, 34, 1048609, "ESP")
    ents += entry(win_t, 2, 1048610, 1058849, "Windows")
    ents += entry(win_t, 3, 1058850, 2699229, "userdata")
    ents = ents.ljust(128 * 32, b"\0")
    ecrc = crc(ents); guid = uuid.UUID(int=0xA71)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        f.truncate(TOTAL * SECTOR)
        f.seek(510); f.write(b"\x55\xaa")
        f.seek(SECTOR); f.write(header(1, TOTAL - 1, 2, guid, ecrc))
        f.seek(2 * SECTOR); f.write(ents)
        f.seek((TOTAL - 33) * SECTOR); f.write(ents)
        f.seek((TOTAL - 1) * SECTOR); f.write(header(TOTAL - 1, 1, TOTAL - 33, guid, ecrc))
        for lba in (34, 1058850, 2699229):
            f.seek(lba * SECTOR); f.write(b"SENT" + struct.pack("<Q", lba) + b"\0" * 500)

def run_deploy(args):
    nice = shutil.which("nice")
    cmd = ([nice, "-n", "10"] if nice else []) + [sys.executable, str(DEPLOY)] + [str(a) for a in args]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    for ln in (r.stdout + r.stderr).splitlines(): print("  | " + ln)
    return r

def reparse(path):
    """Independent GPT reader (92 B headers, major fields + CRCs)."""
    with open(path, "rb") as f:
        def hdr(lba):
            f.seek(lba * SECTOR); raw = f.read(SECTOR)
            v = struct.unpack_from(HDR_FMT, raw, 0)
            z = raw[:16] + b"\0" * 4 + raw[20:v[2]]
            return v, crc(z) == v[3]
        pv, pok = hdr(1); bv, bok = hdr(TOTAL - 1)
        f.seek(pv[10] * SECTOR); praw = f.read(pv[11] * pv[12])
        f.seek(bv[10] * SECTOR); braw = f.read(bv[11] * bv[12])
        ents = []
        for i in range(pv[11]):
            e = praw[i * pv[12]:(i + 1) * pv[12]]
            if e[:16] == b"\0" * 16: continue
            _t, _u, first, last, _a = struct.unpack_from("<16s16sQQQ", e, 0)
            ents.append((i, e[56:].decode("utf-16-le").split("\0")[0], first, last))
    ok = pok and bok and crc(praw) == pv[13] and crc(braw) == bv[13] and praw == braw
    return ok, ents

def sentinels_ok(path):
    with open(path, "rb") as f:
        for lba in (34, 1058850, 2699229):
            f.seek(lba * SECTOR)
            if f.read(SECTOR) != b"SENT" + struct.pack("<Q", lba) + b"\0" * 500: return False
    return True

def token_checks(text, live_sha):
    check("audit-token-cases188", "cases=188" in text)
    check("audit-token-violations0", "violations=0" in text)
    check("audit-token-pe-range", "pe=[1060898,2699229]" in text)
    check("audit-token-deploy-sha-live", live_sha in text, f"live={live_sha}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    a = ap.parse_args()
    if not DEPLOY.is_file() or not AUDIT.is_file():
        print("BLOCKED missing deploy/audit"); return 2
    live_sha = sha_file(DEPLOY)
    text = AUDIT.read_text()
    if a.seed:
        flipped = ("0" if live_sha[0] != "0" else "1") + live_sha[1:]
        seed_copy = text.replace(live_sha, flipped)
        (SCRATCH / "seed-audit.md").parent.mkdir(parents=True, exist_ok=True)
        (SCRATCH / "seed-audit.md").write_text(seed_copy)
        print(f"SEED flipped deploy-sha token {live_sha[:8]}.. -> {flipped[:8]}.. in scratch copy")
        text = seed_copy
    rc = 1
    try:
        token_checks(text, live_sha)
        # Spot 1: corrupt header CRC, --execute must refuse, image unchanged.
        corrupt = LIVE / "corrupt.img"; build(corrupt)
        with open(corrupt, "r+b") as f:
            f.seek(SECTOR + 16); b = f.read(1); f.seek(SECTOR + 16); f.write(bytes([b[0] ^ 1]))
        before = sha_sparse(corrupt)
        r = run_deploy([corrupt, "--execute"])
        check("corrupt-crc-rc1", r.returncode == 1, f"rc={r.returncode}")
        check("corrupt-crc-no-traceback", "Traceback" not in (r.stdout + r.stderr))
        check("corrupt-crc-refuse-img-unchanged", sha_sparse(corrupt) == before and not Path(str(corrupt) + ".bak-gpt").exists())
        # Spot 2: valid seam image, --execute rc0 + independent reparse.
        valid = LIVE / "valid.img"; build(valid)
        r = run_deploy([valid, "--execute"])
        check("valid-deploy-rc0", r.returncode == 0, f"rc={r.returncode}")
        ok, ents = reparse(valid)
        by_name = {n: (first, last) for _i, n, first, last in ents}
        pe = by_name.get("pe")
        check("valid-reparse-crcs", ok, str(ents))
        check("valid-deploy-pe-range-token", pe == (1060898, 2699229), str(ents))
        print(f"pe=[1060898,2699229] sectors={pe[1] - pe[0] + 1 if pe else '?'} reparse-pe-sectors=1638332")
        check("valid-pe-sectors1638332", bool(pe) and pe[1] - pe[0] + 1 == SHRINK)
        check("valid-userdata-shrunk-exact", by_name.get("userdata") == (1058850, 1060897), str(by_name.get("userdata")))
        check("valid-others-unchanged", by_name.get("ESP") == (34, 1048609) and by_name.get("Windows") == (1048610, 1058849))
        check("valid-sentinels-unchanged", sentinels_ok(valid))
        check("valid-bak-gpt-written", Path(str(valid) + ".bak-gpt").is_file())
        rc = 1 if FAILURES else 0
        print("OVERALL PASS" if rc == 0 else f"OVERALL FAIL ({len(FAILURES)} checks)")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    check("cleanup-scratch-absent", not SCRATCH.exists())
    if FAILURES: rc = 1
    return rc

if __name__ == "__main__":
    sys.exit(main())
