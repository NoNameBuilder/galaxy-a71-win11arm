#!/usr/bin/env python3
"""Stdlib harness for out/a71-winpe.img (real WINPEBUILD artifact).

Asserts embedded size/sha256, PMBR, GPT primary+backup headers/CRCs,
ESP+pe partition types/LBAs live, FAT32 boot-sector signatures at both
partition starts. Seed: tmp copy with flipped GPT header byte must FAIL
header verification (SEED-DETECTED). Seed scratch under
tmp/phase-winpebuild/test, self-cleaned. Exit 0 PASS, 1 FAIL.
"""
import hashlib, shutil, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "a71-winpe.img"
WORK = ROOT / "tmp" / "phase-winpebuild" / "test"
SEED_ONLY = "--seed-only" in sys.argv[1:]
EXPECTED_SIZE = 1600 * 1024 * 1024
EXPECTED_SHA = "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
PE_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def header_errors(path):
    """PMBR+GPT header/entry/partition/FAT-sig errors for path; [] if clean."""
    errs = []
    size = path.stat().st_size
    total = size // SECTOR

    def read_at(off, n):
        with open(path, "rb") as f:
            f.seek(off)
            return f.read(n)

    def hdr(lba):
        h = read_at(lba * SECTOR, SECTOR)
        if len(h) < 92:
            return None
        sig, _rev, hsz, hcrc = struct.unpack_from("<8sIII", h, 0)
        calc = (zlib.crc32(h[:16] + b"\0\0\0\0" + h[20:20 + hsz - 20]) & 0xFFFFFFFF
                if 92 <= hsz <= 512 else None)
        ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", h, 72)
        ents = read_at(ent_lba * SECTOR, n_ent * ent_sz) if 0 < n_ent * ent_sz <= 1 << 20 else b""
        return sig, hcrc, calc, ent_crc, ents, n_ent, ent_sz

    mbr = read_at(0, SECTOR)
    if not (len(mbr) == SECTOR and mbr[510:512] == b"\x55\xaa" and mbr[450] == 0xEE):
        errs.append("protective-mbr")
    r = hdr(1)
    if r is None:
        return errs + ["gpt-primary-short"]
    sig, hcrc, calc, ent_crc, ents, n_ent, ent_sz = r
    if sig != b"EFI PART":
        errs.append("gpt-primary-sig")
    if hcrc != calc:
        errs.append("gpt-primary-crc")
    if ent_crc != (zlib.crc32(ents) & 0xFFFFFFFF):
        errs.append("gpt-entries-crc")
    if not (n_ent == 32 and ent_sz == 128):
        errs.append("gpt-entries-shape")
    if total < 2:
        return errs + ["gpt-backup-missing"]
    r2 = hdr(total - 1)
    if r2 is None or r2[0] != b"EFI PART" or r2[1] != r2[2]:
        errs.append("gpt-backup-sig-crc")
    parts = []
    for i in range(len(ents) // 128):
        e = ents[i * 128:(i + 1) * 128]
        typ = uuid.UUID(bytes_le=e[0:16])
        if typ.int == 0:
            continue
        first, last, _a = struct.unpack_from("<QQQ", e, 32)
        name = e[56:128].decode("utf-16-le", "replace").rstrip("\0")
        parts.append((name, typ, first, last))
    want = [("ESP", ESP_TYPE, 34, 1638433), ("pe", PE_TYPE, 1638434, 3276765)]
    if parts != want:
        errs.append(f"gpt-partitions:{parts}")
    for name, _t, first, _l in want:
        boot = read_at(first * SECTOR, SECTOR)
        if not (len(boot) == SECTOR and boot[82:90] == b"FAT32   " and boot[510:512] == b"\x55\xaa"):
            errs.append(f"fat32-boot-{name}")
    return errs


def run_seed():
    if not check("seed-source-exists", IMG.is_file(), str(IMG)):
        return
    WORK.mkdir(parents=True, exist_ok=True)
    seed = WORK / "seed.img"
    try:
        shutil.copyfile(IMG, seed)
        clean = header_errors(seed)
        check("seed-copy-header-clean", clean == [], f"errors={clean}")
        with open(seed, "r+b") as f:
            f.seek(SECTOR)  # GPT header LBA1, first signature byte
            b = f.read(1)
            f.seek(SECTOR)
            f.write(bytes([b[0] ^ 0xFF]))
        bad = header_errors(seed)
        detected = bool(bad) and any("gpt-primary" in e for e in bad)
        check("seed-header-flip-fails", detected, f"errors={bad}")
        if detected:
            print("SEED-DETECTED header flip in tmp copy failed verification")
    finally:
        seed.unlink(missing_ok=True)
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            WORK.parent.rmdir()  # only if empty (post-cleanup self-clean)
        except OSError:
            pass


def main():
    print(f"INFO  winpebuild harness seed_only={SEED_ONLY} img={IMG}")
    if not SEED_ONLY:
        if not check("artifact-exists", IMG.is_file(), str(IMG)):
            print(f"\nFAILURES: {FAILS}")
            return 1
        check("artifact-size", IMG.stat().st_size == EXPECTED_SIZE,
              f"size={IMG.stat().st_size} expected={EXPECTED_SIZE}")
        check("artifact-sha256", sha256(IMG) == EXPECTED_SHA, f"expected={EXPECTED_SHA}")
        errs = header_errors(IMG)
        check("partition-headers-clean", errs == [], f"errors={errs}")
    run_seed()
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        sys.exit(1)
