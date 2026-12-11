#!/usr/bin/env python3
"""Stdlib harness for ESPDEST audit (a71-winpe.img ESP dest/flow).

Live-rederives ESP+pe inventory from out/a71-winpe.img: GPT layout,
FAT32 BPB/FSInfo, pure-python FAT32 directory walk (LFN) and cluster-chain
hashes of boot files (BOOTAA64.EFI/bootmgfw.efi/BCD/FD/boot.wim/boot.sdi on
ESP; same minus FD/readme on pe), plus TEST-GUIDE/WINPEDEPLOY/WINPEBUILD/
WINPE-AUDIT/BOOTIMG token asserts. Seed: sparse tmp parse-copy with ESP
LastLBA flipped -1 (GPT CRCs recalculated) must FAIL expected-size compare
(SEED-DETECTED). Seed scratch tmp/phase-espdest/test self-cleaned.
Exit 0 PASS, 1 FAIL. Python stdlib only (no mtools dependency).
"""
import hashlib, shutil, struct, sys, uuid, zlib
from array import array
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "a71-winpe.img"
BOOTIMG = ROOT / "out" / "Mu-a71-boot.img"
WORK = ROOT / "tmp" / "phase-espdest" / "test"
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
SHA_BOOTMGFW = "501fbc16120c43027d8ecab4482f6571adbdc9dd75048472ffc3031662bb1be1"
SHA_BCD = "0865e42902204badb7f07f0b91bc30c8f58e7336f8f3a0687a355e933c70fc41"
SHA_BOOTWIM = "0b50165bf40ce64f0a5193a14439333aa78a498117846d5dbfa3169ef479925b"
SHA_FD = "eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4"
SHA_BOOTSDI = "cd2c00ce027687ce4a8bdc967f26a8ab82f651c9becd703658ba282ec49702bd"
SHA_README = "40fef1298a181fa6d57a4dccfb80b03a4f172c0bb73bdf09d8b9917537b174a9"
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha256_file(p):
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
    """(errors, parts) parts = EXPECTED-shaped tuples; GPT pattern reused
    from test-winpebuild/test-winpeploy (PMBR, primary+backup CRCs)."""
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
    bad = []
    if len(parts) != len(EXPECTED):
        bad.append(f"count:{len(parts)}!=2")
    for got, want in zip(parts, EXPECTED):
        if got != want:
            bad.append(f"{want[0]}:got={got} want={want}")
    return bad


class Fat32:
    """Read-only FAT32 walker over the image file (stdlib struct only)."""

    def __init__(self, f, first_lba):
        self.f = f
        self.base = first_lba * SECTOR
        f.seek(self.base)
        b = f.read(SECTOR)
        self.bps = struct.unpack_from("<H", b, 11)[0]
        self.spc = b[13]
        self.res = struct.unpack_from("<H", b, 14)[0]
        self.nfats = b[16]
        self.tot32 = struct.unpack_from("<I", b, 32)[0]
        self.fatsz = struct.unpack_from("<I", b, 36)[0]
        self.root = struct.unpack_from("<I", b, 44)[0]
        self.fatsz_bytes = self.fatsz * self.bps
        self.fat_off = self.base + self.res * self.bps
        self.data_off = self.base + (self.res + self.nfats * self.fatsz) * self.bps
        f.seek(self.fat_off)
        raw = f.read(self.fatsz_bytes)
        self.fat = array("I")
        self.fat.frombytes(raw[:len(raw) // 4 * 4])
        if sys.byteorder == "big":
            self.fat.byteswap()

    def chain(self, start):
        out, seen, c = [], set(), start
        while 2 <= c < 0x0FFFFFF8 and c not in seen:
            seen.add(c)
            out.append(c)
            c = self.fat[c] & 0x0FFFFFFF if c < len(self.fat) else 0x0FFFFFF8
        return out

    def clus_off(self, c):
        return self.data_off + (c - 2) * self.spc * self.bps

    def read_chain(self, start, size=None):
        data = bytearray()
        for c in self.chain(start):
            self.f.seek(self.clus_off(c))
            data += self.f.read(self.spc * self.bps)
            if size is not None and len(data) >= size:
                break
        return bytes(data[:size]) if size is not None else bytes(data)

    def sha_chain(self, start, size):
        """Hash a file by coalescing contiguous cluster runs."""
        h = hashlib.sha256()
        remaining = size
        run_start = None
        run_len = 0
        prev = None

        def flush():
            nonlocal remaining, run_start, run_len
            if run_start is None or remaining <= 0:
                run_start, run_len = None, 0
                return
            want = min(run_len * self.spc * self.bps, remaining)
            self.f.seek(self.clus_off(run_start))
            left = want
            while left > 0:
                chunk = self.f.read(min(1 << 20, left))
                if not chunk:
                    break
                h.update(chunk)
                left -= len(chunk)
            remaining -= want
            run_start, run_len = None, 0

        for c in self.chain(start):
            if prev is not None and c == prev + 1 and run_start is not None:
                run_len += 1
            else:
                flush()
                run_start, run_len = c, 1
            prev = c
        flush()
        return h.hexdigest()

    def walk(self, start, prefix=""):
        files = {}
        data = self.read_chain(start)
        lfn = {}
        for off in range(0, len(data), 32):
            e = data[off:off + 32]
            if len(e) < 32 or e[0] == 0x00:
                break
            if e[0] == 0xE5:
                lfn = {}
                continue
            attr = e[11]
            if attr == 0x0F:
                seq = e[0] & 0x1F
                chars = e[1:11] + e[14:26] + e[28:32]
                lfn[seq] = chars.decode("utf-16-le", "replace").rstrip("\uffff\x00")
                continue
            if attr & 0x08:  # volume label, not a file
                lfn = {}
                continue
            nm = e[0:8].decode("ascii", "replace").strip()
            ext = e[8:11].decode("ascii", "replace").strip()
            short = nm + ("." + ext if ext else "")
            name = "".join(lfn[k] for k in sorted(lfn)) if lfn else short
            lfn = {}
            if name in (".", ".."):
                continue
            fc = (struct.unpack_from("<H", e, 20)[0] << 16) | struct.unpack_from("<H", e, 26)[0]
            sz = struct.unpack_from("<I", e, 28)[0]
            path = (prefix + "/" + name) if prefix else name
            if attr & 0x10:
                files.update(self.walk(fc, path))
            else:
                files[path.lower()] = (sz, fc)
        return files


def check_tokens(path, tokens, label):
    if not check(f"{label}-exists", path.is_file(), str(path)):
        return
    text = path.read_text(errors="replace")
    for tok in tokens:
        check(f"token-{label}:{tok[:44]}", tok in text)


def inventory_checks(label, fat, files, want_count, want_sum, with_fd):
    check(f"{label}-file-count", len(files) == want_count,
          f"count={len(files)} expected={want_count}")
    total = sum(sz for sz, _c in files.values())
    check(f"{label}-content-sum", total == want_sum,
          f"sum={total} expected={want_sum}")
    want = {
        "efi/boot/bootaa64.efi": (1538888, SHA_BOOTMGFW),
        "efi/microsoft/boot/bootmgfw.efi": (1538888, SHA_BOOTMGFW),
        "efi/microsoft/boot/bcd": (16384, SHA_BCD),
        "sources/boot.wim": (593484575, SHA_BOOTWIM),
        "boot/boot.sdi": (3170304, SHA_BOOTSDI),
    }
    if with_fd:
        want["efi/boot/silicium_uefi.fd"] = (3145728, SHA_FD)
        want["a71winpe.txt"] = (506, SHA_README)
    for rel, (wsize, wsha) in want.items():
        got = files.get(rel)
        if not check(f"{label}-has-{rel}", got is not None, f"entry={got}"):
            continue
        sz, fc = got
        check(f"{label}-size-{rel}", sz == wsize, f"size={sz} expected={wsize}")
        check(f"{label}-sha-{rel}", fat.sha_chain(fc, sz) == wsha, f"expected={wsha[:12]}..")
    if not with_fd:
        check(f"{label}-fd-absent", "efi/boot/silicium_uefi.fd" not in files)
        check(f"{label}-readme-absent", "a71winpe.txt" not in files)


def run_seed():
    if not check("seed-source-exists", IMG.is_file(), str(IMG)):
        return
    WORK.mkdir(parents=True, exist_ok=True)
    seed = WORK / "seed.img"
    total = EXPECTED_SIZE // SECTOR
    try:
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
        # Flip ESP size token: ESP LastLBA -1 in both entry copies, CRCs fixed.
        ents = bytearray(read_at(seed, 2 * SECTOR, 32 * 128))
        last = struct.unpack_from("<Q", ents, 40)[0]  # entry0 (ESP) +40 = LastLBA
        struct.pack_into("<Q", ents, 40, last - 1)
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
        detected = errs2 == [] and bool(mism) and any(p[0] == "ESP" and p != EXPECTED[0] for p in parts2)
        check("seed-esp-size-flip-fails", detected, f"errors={errs2} mismatch={mism}")
        if detected:
            print("SEED-DETECTED ESP partition-size flip in tmp parse-copy failed expected-size compare")
    finally:
        seed.unlink(missing_ok=True)
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            WORK.parent.rmdir()
        except OSError:
            pass


def main():
    print(f"INFO  espdest harness seed_only={SEED_ONLY} img={IMG}")
    if not SEED_ONLY:
        if not check("artifact-exists", IMG.is_file(), str(IMG)):
            print(f"\nFAILURES: {FAILS}")
            return 1
        check("artifact-size", IMG.stat().st_size == EXPECTED_SIZE,
              f"size={IMG.stat().st_size} expected={EXPECTED_SIZE}")
        check("artifact-sha256", sha256_file(IMG) == EXPECTED_SHA, f"expected={EXPECTED_SHA}")
        errs, parts = parse_gpt(IMG)
        check("gpt-structure-clean", errs == [], f"errors={errs}")
        check("esp-pe-layout-exact", compare_parts(parts) == [], f"parts={parts}")
        # Live FAT inventories (re-derived from artifact, not docs).
        with open(IMG, "rb") as f:
            for (name, _t, first, _l, *_r), wc, ws, wfd in (
                    (EXPECTED[0], 56, 636816545, True),
                    (EXPECTED[1], 54, 633670311, False)):
                fat = Fat32(f, first)
                files = fat.walk(fat.root)
                inventory_checks(name, fat, files, wc, ws, wfd)
                if name == "ESP":
                    b = files.get("efi/boot/bootaa64.efi")
                    m = files.get("efi/microsoft/boot/bootmgfw.efi")
                    if b and m:
                        check("esp-bootmgfw-eq-bootaa64",
                              fat.sha_chain(b[1], b[0]) == fat.sha_chain(m[1], m[0]))
        # BOOT contradiction token: device BOOT holds Android bootimg, not FAT.
        if check("bootimg-exists", BOOTIMG.is_file(), str(BOOTIMG)):
            head = read_at(BOOTIMG, 0, SECTOR)
            check("bootimg-android-magic", head[:8] == b"ANDROID!", f"magic={head[:8]!r}")
            check("bootimg-not-fat32", head[82:90] != b"FAT32   ", f"sig82={head[82:90]!r}")
            check("bootimg-size-lt-esp", BOOTIMG.stat().st_size < EXPECTED[0][5],
                  f"bootimg={BOOTIMG.stat().st_size} ESP={EXPECTED[0][5]}")
        check_tokens(ROOT / "TEST-GUIDE.md", [
            "mount /dev/block/by-name/pe /mnt/pe",
            "adb push <extracted>/. /mnt/pe/",
            "mkpart pe fat32 <U0e-1638331> <U0e>",
            "dest UNKNOWN, skip if unknown, do not invent one",
            "Whole-image `dd` of `out/a71-winpe.img` to any",
            "fastboot boot out/Mu-a71-boot.img",
            "\\EFI\\BOOT\\BOOTAA64.EFI",
        ], "guide")
        check_tokens(ROOT / "WINPEDEPLOY-AUDIT.md", [
            "contents-push into a freshly parted+formatted `pe`",
            "ESP slice has no deploy dest",
            "ESP slice — commands exist, dest UNKNOWN (do not deploy)",
            "skip=34       count=1638400",
            "skip=1638434 count=1638332",
        ], "deploy")
        check_tokens(ROOT / "WINPEBUILD-AUDIT.md", [
            "FD embedded ESP-only",
            EXPECTED_SHA,
        ], "build")
        check_tokens(ROOT / "WINPE-AUDIT.md", [
            "reference/rescue copy",
            "standard EDK2 Boot####/BootOrder",
        ], "winpe")
        check_tokens(ROOT / "scripts" / "make-winpe-image.py", [
            "Mu/EDK2 default bootmgfw path",
            "::/EFI/BOOT/SILICIUM_UEFI.fd",
            "total - 34 - 1",
        ], "builder")
        check_tokens(ROOT / "BOOTIMG-AUDIT.md", [
            "ANDROID!",
            "Windows still needs an ISO ESP for bootmgfw",
        ], "bootimg")
        check("audit-exists", (ROOT / "ESPDEST-AUDIT.md").is_file(), "ESPDEST-AUDIT.md")
    run_seed()
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        sys.exit(1)
