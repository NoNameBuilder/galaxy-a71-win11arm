#!/usr/bin/env python3
"""Stock BOOT (DXB1) audit check. Stdlib only.

Modes:
  default        NEGATIVE mode when out/stock-boot-DXB1.img absent:
                 re-inventory BL tarball, assert boot.img/recovery.img absent,
                 assert STOCKBOOT-AUDIT.md records that finding.
                 If the image exists: strict Android boot header parse + sha256.
  <image> [sha]  strict-parse that image file (seed flips land here -> FAIL).
Exit 0 = PASS, 1 = FAIL.
"""
import hashlib, io, re, struct, sys, tarfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "stock-boot-DXB1.img"
AUDIT = ROOT / "STOCKBOOT-AUDIT.md"
BL_ZIP = Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_"
              "MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
BL_SHA256 = "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
AP_WANTED = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_"
             "MULTI_CERT.tar.md5.zip")
TAR_MEMBERS = [
    "abl.elf.lz4", "xbl.elf.lz4", "xbl_config.elf.lz4", "tz.mbn.lz4",
    "hyp.mbn.lz4", "devcfg.mbn.lz4", "aop.mbn.lz4", "bksecapp.mbn.lz4",
    "cmnlib.mbn.lz4", "cmnlib64.mbn.lz4", "keymaster64.mbn.lz4",
    "qupv3fw.elf.lz4", "sec.elf.lz4", "apdp.mbn.lz4", "msadp.mbn.lz4",
    "storsec.mbn.lz4", "vaultkeeper.mbn.lz4", "NON-HLOS.bin.lz4",
    "dspso.bin.lz4", "uefi_sec.mbn.lz4", "vbmeta.img.lz4",
]
fails = []


def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond


def decode_os_version(v):
    return ((v >> 25) & 0x7FF, (v >> 18) & 0x7F, (v >> 11) & 0x7F,
            2000 + ((v >> 4) & 0x7F), v & 0xF)


def parse_header(data):
    if len(data) < 48:
        raise ValueError(f"short file {len(data)}")
    magic = data[0:8]
    if magic != b"ANDROID!":
        raise ValueError(f"bad magic {magic!r}")
    (ks, ka, rs, ra, ss, sa, _tags, page,
     word40) = struct.unpack_from("<9I", data, 8)
    hv = word40  # v0 images have no header_version word here
    ver = hv if hv in (1, 2, 3, 4) else 0
    off = 44 if ver else 40
    (osv,) = struct.unpack_from("<I", data, off) if len(data) >= off + 4 else (0,)
    if page < 512 or page > 65536 or page & (page - 1):
        raise ValueError(f"bad page_size {page}")
    if ks == 0:
        raise ValueError("kernel_size 0")
    align = lambda n: (n + page - 1) // page * page
    end = page + align(ks) + align(rs) + align(ss)
    if end > len(data):
        raise ValueError(f"sections end {end} > filesize {len(data)}")
    return dict(magic=magic.decode(), kernel_size=ks, kernel_addr=ka,
                ramdisk_size=rs, ramdisk_addr=ra, second_size=ss,
                page_size=page, header_version=ver, os_version=osv,
                os_decode=decode_os_version(osv))


def check_image(path, expect_sha=None):
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    print(f"image {path} size={len(data)} sha256={sha}")
    h = parse_header(data)  # ValueError propagates -> FAIL
    print("header", h)
    if expect_sha:
        check(sha == expect_sha, "sha256 matches audit")
    return h, sha


def seed_check():
    # flipped magic on a synthetic valid header must be rejected
    blob = bytearray(8192)
    struct.pack_into("<8s9I", blob, 0, b"ANDROID!", 4096, 0x80008000,
                     2048, 0x81000000, 0, 0, 0x80000100, 2048, 2)
    struct.pack_into("<I", blob, 44, 0)
    parse_header(bytes(blob))
    blob[0] = 0x58  # 'A' -> 'X'
    try:
        parse_header(bytes(blob))
    except ValueError:
        print("ok   seed: flipped magic rejected")
        return
    check(False, "seed: flipped magic rejected")


def negative_mode():
    check(not IMG.exists(), "no out/stock-boot-DXB1.img (negative case)")
    check(BL_ZIP.exists(), f"BL zip present {BL_ZIP.name}")
    if not BL_ZIP.exists():
        return
    sha = hashlib.sha256(BL_ZIP.read_bytes()).hexdigest()
    check(sha == BL_SHA256, f"BL zip sha256 {sha}")
    with zipfile.ZipFile(BL_ZIP) as z:
        names = z.namelist()
        print("zip members:", names)
        check(len(names) == 2 and names[0].endswith(".tar.md5")
              and names[1].endswith("_FirmwareInfo_Samfw.com.txt"),
              "zip member list as audited")
        tar_name = names[0]
        raw = z.read(tar_name)
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as tf:
        members = [m.name for m in tf.getmembers()]
    print("tar members:", members)
    check(members == TAR_MEMBERS, "tar member list == audited 21 members")
    check(not any(m == "boot.img" or m.endswith("/boot.img") for m in members),
          "boot.img absent from BL tar")
    check(not any(m == "recovery.img" or m.endswith("/recovery.img") for m in members),
          "recovery.img absent from BL tar")
    check(AUDIT.exists(), "STOCKBOOT-AUDIT.md present")
    if AUDIT.exists():
        t = AUDIT.read_text()
        for needle in ("NEGATIVE", AP_WANTED, "boot.img", "recovery.img",
                       BL_SHA256, "heimdall flash --BOOT out/stock-boot-DXB1.img",
                       "BOOT only was flashed"):
            check(needle in t, f"audit records {needle[:60]}")


def main():
    args = sys.argv[1:]
    try:
        seed_check()
        if args:
            expect = None
            if len(args) > 1:
                expect = args[1].lower()
            elif AUDIT.exists() and IMG.as_posix() == Path(args[0]).resolve().as_posix():
                m = re.search(r"boot\.img sha256:\s*`?([0-9a-f]{64})",
                              AUDIT.read_text())
                expect = m.group(1) if m else None
            check_image(Path(args[0]), expect)
        elif IMG.exists():
            expect = None
            if AUDIT.exists():
                m = re.search(r"boot\.img sha256:\s*`?([0-9a-f]{64})",
                              AUDIT.read_text())
                expect = m.group(1) if m else None
            check_image(IMG, expect)
        else:
            negative_mode()
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
