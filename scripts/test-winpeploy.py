#!/usr/bin/env python3
"""Stdlib harness for WINPEDEPLOY audit (out/a71-winpe.img vs deploy plan).

Asserts artifact size/sha256, PMBR/GPT primary+backup CRCs/signatures,
ESP/pe type/LBA/sector-size (ESP 34-1638433, pe 1638434-3276765),
FAT32 BPB/FSInfo values (content accounting), and TEST-GUIDE Step 2 /
GUIDE2 tokens. Seed: sparse parse-copy in tmp/phase-winpeploy/test with
pe LastLBA flipped (-1 sector, GPT CRCs recalculated) must FAIL the
expected-size compare (SEED-DETECTED). Seed scratch self-cleaned.
Exit 0 PASS, 1 FAIL.
"""
import hashlib, shutil, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "a71-winpe.img"
GUIDE = ROOT / "TEST-GUIDE.md"
PIT = ROOT / "PIT-AUDIT.md"
BUILDER = ROOT / "scripts" / "make-winpe-image.py"
AUDIT = ROOT / "WINPEDEPLOY-AUDIT.md"
WORK = ROOT / "tmp" / "phase-winpeploy" / "test"
SEED_ONLY = "--seed-only" in sys.argv[1:]
EXPECTED_SIZE = 1677721600
EXPECTED_SHA = "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
PE_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
# name, type, first, last, sectors, bytes, BPB tot32, FSInfo free clusters
EXPECTED = [
    ("ESP", ESP_TYPE, 34, 1638433, 1638400, 838860800, 1638378, 369315),
    ("pe", PE_TYPE, 1638434, 3276765, 1638332, 838825984, 1636299, 373413),
]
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


def read_at(path, off, n):
    with open(path, "rb") as f:
        f.seek(off)
        return f.read(n)


def parse_gpt(path):
    """(structural_errors, parts) where parts are EXPECTED-shaped tuples."""
    errs = []
    size = path.stat().st_size
    total = size // SECTOR

    def hdr(lba):
        h = read_at(path, lba * SECTOR, SECTOR)
        if len(h) < 92:
            return None
        sig, _rev, hsz, hcrc = struct.unpack_from("<8sIII", h, 0)
        calc = (zlib.crc32(h[:16] + b"\0\0\0\0" + h[20:20 + hsz - 20]) & 0xFFFFFFFF
                if 92 <= hsz <= 512 else None)
        ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", h, 72)
        ents = read_at(path, ent_lba * SECTOR, n_ent * ent_sz) if 0 < n_ent * ent_sz <= 1 << 20 else b""
        return sig, hcrc, calc, ent_crc, ents, n_ent, ent_sz

    mbr = read_at(path, 0, SECTOR)
    if not (len(mbr) == SECTOR and mbr[510:512] == b"\x55\xaa" and mbr[450] == 0xEE):
        errs.append("protective-mbr")
    r = hdr(1)
    if r is None:
        return errs + ["gpt-primary-short"], []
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
        return errs + ["gpt-backup-missing"], []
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
        boot = read_at(path, first * SECTOR, SECTOR)
        tot32 = struct.unpack_from("<I", boot, 32)[0] if len(boot) >= 36 else -1
        fsinfo = read_at(path, (first + 1) * SECTOR, SECTOR)
        free_c = struct.unpack_from("<I", fsinfo, 488)[0] if len(fsinfo) >= 492 else -1
        if not (len(boot) == SECTOR and boot[82:90] == b"FAT32   " and boot[510:512] == b"\x55\xaa"):
            errs.append(f"fat32-boot-{name}")
        parts.append((name, typ, first, last, last - first + 1,
                      (last - first + 1) * SECTOR, tot32, free_c))
    return errs, parts


def compare_parts(parts):
    """Size/layout mismatches vs audit EXPECTED; [] if exact."""
    bad = []
    if len(parts) != len(EXPECTED):
        bad.append(f"count:{len(parts)}!=2")
    for got, want in zip(parts, EXPECTED):
        if got != want:
            bad.append(f"{want[0]}:got={got} want={want}")
    return bad


def run_seed():
    if not check("seed-source-exists", IMG.is_file(), str(IMG)):
        return
    WORK.mkdir(parents=True, exist_ok=True)
    seed = WORK / "seed.img"
    total = EXPECTED_SIZE // SECTOR
    try:
        # Sparse parse-copy: only sectors the parser reads.
        with open(seed, "wb") as out:
            out.truncate(EXPECTED_SIZE)
            sectors = [0, 1] + list(range(2, 34)) + list(range(total - 33, total))
            for _n, _t, first, _l, *_r in EXPECTED:
                sectors += [first, first + 1]
            with open(IMG, "rb") as src:
                for lba in sectors:
                    src.seek(lba * SECTOR)
                    out.seek(lba * SECTOR)
                    out.write(src.read(SECTOR))
        errs, parts = parse_gpt(seed)
        check("seed-copy-clean", errs == [] and compare_parts(parts) == [],
              f"errors={errs} mismatch={compare_parts(parts)}")
        # Flip pe LastLBA -1 in primary+backup entries, recalc GPT CRCs.
        ents = bytearray(read_at(seed, 2 * SECTOR, 32 * 128))
        last = struct.unpack_from("<Q", ents, 128 + 40)[0]
        struct.pack_into("<Q", ents, 128 + 40, last - 1)
        ent_crc = zlib.crc32(bytes(ents)) & 0xFFFFFFFF
        with open(seed, "r+b") as f:
            f.seek(2 * SECTOR)
            f.write(ents)
            f.seek((total - 33) * SECTOR)
            f.write(ents)
            for hlba in (1, total - 1):
                f.seek(hlba * SECTOR)
                h = bytearray(f.read(SECTOR))
                struct.pack_into("<I", h, 88, ent_crc)
                struct.pack_into("<I", h, 16, 0)
                hsz = struct.unpack_from("<I", h, 12)[0]
                hcrc = zlib.crc32(bytes(h[:16]) + b"\0\0\0\0" + bytes(h[20:20 + hsz - 20])) & 0xFFFFFFFF
                struct.pack_into("<I", h, 16, hcrc)
                f.seek(hlba * SECTOR)
                f.write(h)
        errs2, parts2 = parse_gpt(seed)
        mism = compare_parts(parts2)
        detected = errs2 == [] and bool(mism) and any(p[0] == "pe" for p in parts2 if p != EXPECTED[1])
        check("seed-pe-size-flip-fails", detected, f"errors={errs2} mismatch={mism}")
        if detected:
            print("SEED-DETECTED pe partition-size flip in tmp parse-copy failed expected-size compare")
    finally:
        seed.unlink(missing_ok=True)
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            WORK.parent.rmdir()
        except OSError:
            pass


def check_tokens(path, tokens, label):
    if not check(f"{label}-exists", path.is_file(), str(path)):
        return
    text = path.read_text(errors="replace")
    for tok in tokens:
        check(f"token-{label}:{tok[:48]}", tok in text)


def main():
    print(f"INFO  winpeploy harness seed_only={SEED_ONLY} img={IMG}")
    if not SEED_ONLY:
        if not check("artifact-exists", IMG.is_file(), str(IMG)):
            print(f"\nFAILURES: {FAILS}")
            return 1
        check("artifact-size", IMG.stat().st_size == EXPECTED_SIZE,
              f"size={IMG.stat().st_size} expected={EXPECTED_SIZE}")
        check("artifact-sha256", sha256(IMG) == EXPECTED_SHA, f"expected={EXPECTED_SHA}")
        errs, parts = parse_gpt(IMG)
        check("gpt-structure-clean", errs == [], f"errors={errs}")
        check("esp-pe-layout-exact", compare_parts(parts) == [],
              f"parts={parts}")
        # ponytail: live TEST-GUIDE uses computed U0s/U0e mkpart + concrete --size-mib 1600
        check_tokens(GUIDE, [
            "parted /dev/block/by-name/sda",
            "`(parted) print`",
            "twice before `rm`",
            "mkpart pe fat32 <U0e-1638331> <U0e>",
            "mkfs.fat -F32 -s1",
            "adb push <extracted>/. /mnt/pe/",
            "--size-mib 1600",
            "be `fastboot flash`ed",
            "push the *contents* of the WinPE tree",
            "heimdall print-pit > tmp/phase-flash-pit.txt",
        ], "guide")
        check_tokens(PIT, ["67108864", "4096 MiB", "USERDATA"], "pit")
        check_tokens(BUILDER, ["total - 34 - 1", "max(16, total_mib // 2)"], "builder")
        check("audit-exists", AUDIT.is_file(), str(AUDIT))
    run_seed()
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        sys.exit(1)
