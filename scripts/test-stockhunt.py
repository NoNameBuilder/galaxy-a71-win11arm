#!/usr/bin/env python3
"""STOCKHUNT NEGATIVE harness. Stdlib only.

default  NEGATIVE: stock path absent; embedded search counts match audit;
         BL zip re-inventory (no boot/recovery); live boot-stock-a715f.img
         disqualifiers (sha/os_version/kernel-date/Magisk ramdisk).
<image>  strict Android boot header parse + optional sha arg. Seed flips -> FAIL.
Exit 0=PASS 1=FAIL.
"""
import gzip, hashlib, io, struct, sys, tarfile, zipfile, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "stock-boot-DXB1.img"
AUDIT = ROOT / "STOCKHUNT-AUDIT.md"
BL_ZIP = Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_"
              "MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
BL_SHA = "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
WANTED = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_"
          "MULTI_CERT.tar.md5.zip")
LOOSE = Path("/home/signalss/a71-work/boot-stock-a715f.img")
LOOSE_SHA = "85ffbaad37307ac86c52ac80402525a58f103d77bad501b4534e6d27ee2e40e7"
LOOSE_KERN_SHA = "59159f273158eed38b62355f30c7e2bc77f11bd81a1eb8d74cb1cb7863ac1712"
# embedded search manifest (STOCKHUNT-AUDIT.md must record same numbers)
FILES_SCANNED = 868180
NAME_HITS = 266
BIG_ARCHIVES = 100
CANDIDATES = 101
A715F_SUBSTRING = 5
SAMSUNG_AP_LOOSE = 0
DOWNLOADS_SUBDIR_COUNTS = {"Archives": 129, "Images": 14, "Misc": 4}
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


def decode_os(v):
    return ((v >> 25) & 0x7FF, (v >> 18) & 0x7F, (v >> 11) & 0x7F,
            2000 + ((v >> 4) & 0x7F), v & 0xF)


def parse_header(data):
    if len(data) < 48:
        raise ValueError(f"short file {len(data)}")
    magic = data[0:8]
    if magic != b"ANDROID!":
        raise ValueError(f"bad magic {magic!r}")
    ks, ka, rs, ra, ss, sa, tags, page, w40 = struct.unpack_from("<9I", data, 8)
    ver = w40 if w40 in (1, 2, 3, 4) else 0
    osv = struct.unpack_from("<I", data, 44 if ver else 40)[0]
    if page < 512 or page > 65536 or page & (page - 1):
        raise ValueError(f"bad page_size {page}")
    if ks == 0:
        raise ValueError("kernel_size 0")
    align = lambda n: (n + page - 1) // page * page
    end = page + align(ks) + align(rs) + align(ss)
    if end > len(data):
        raise ValueError(f"sections end {end} > filesize {len(data)}")
    return dict(kernel_size=ks, ramdisk_size=rs, second_size=ss, page_size=page,
                header_version=ver, os_version=osv, os_decode=decode_os(osv),
                sections_end=end)


def check_image(path, expect_sha=None):
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    print(f"image {path} size={len(data)} sha256={sha}")
    h = parse_header(data)
    print("header", h)
    if expect_sha:
        check(sha == expect_sha, "sha256 matches expected")
    return h, sha


def seed_check():
    blob = bytearray(8192)
    struct.pack_into("<8s9I", blob, 0, b"ANDROID!", 4096, 0x80008000,
                     2048, 0x81000000, 0, 0, 0x80000100, 2048, 2)
    struct.pack_into("<I", blob, 44, 0)
    parse_header(bytes(blob))
    blob[0] = 0x58
    try:
        parse_header(bytes(blob))
    except ValueError:
        print("ok   seed: flipped magic rejected")
        return
    check(False, "seed: flipped magic rejected")


def negative_mode():
    check(not IMG.exists(), "no out/stock-boot-DXB1.img (negative case)")
    check(AUDIT.exists(), "STOCKHUNT-AUDIT.md present")
    t = AUDIT.read_text() if AUDIT.exists() else ""
    for needle in ("NEGATIVE", WANTED, "868180", "266", "100", "101",
                   "Archives 129", "Images 14", "Misc 4",
                   LOOSE_SHA, LOOSE_KERN_SHA, BL_SHA,
                   "536871339", "Nov 18 02:42:02 UTC 2026",
                   "heimdall flash --BOOT out/stock-boot-DXB1.img",
                   "sideload stock recovery in current recovery mode cannot restore boot",
                   "not ANDROID!", "A715F substring files (5)",
                   "Samsung-shaped loose AP files (`AP_*.tar*` / `AP_*.zip` / `AP_*.md5`): 0"):
        check(needle in t, f"audit records {needle[:70]}")

    check(BL_ZIP.exists(), "BL zip present")
    if BL_ZIP.exists():
        sha = hashlib.sha256(BL_ZIP.read_bytes()).hexdigest()
        check(sha == BL_SHA, f"BL zip sha256 {sha}")
        with zipfile.ZipFile(BL_ZIP) as z:
            names = z.namelist()
            raw = z.read(names[0])
        check(len(names) == 2, "BL zip 2 members")
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as tf:
            members = [m.name for m in tf.getmembers()]
        check(members == TAR_MEMBERS, "BL tar 21 members as audited")
        check(not any(m.endswith("boot.img") for m in members),
              "boot.img absent from BL tar")
        check(not any(m.endswith("recovery.img") for m in members),
              "recovery.img absent from BL tar")

    check(LOOSE.exists(), f"loose candidate present {LOOSE}")
    if LOOSE.exists():
        data = LOOSE.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        check(sha == LOOSE_SHA, f"loose sha256 {sha}")
        h = parse_header(data)
        print("loose header", h)
        check(h["os_decode"] == (16, 0, 0, 2026, 11),
              f"loose os_decode Android16/2026-11 {h['os_decode']}")
        check(h["page_size"] == 4096 and h["header_version"] == 2,
              "loose page/hv")
        align = lambda n: (n + h["page_size"] - 1) // h["page_size"] * h["page_size"]
        kern = data[h["page_size"]:h["page_size"] + h["kernel_size"]]
        raw = zlib.decompressobj(31).decompress(kern)
        check(hashlib.sha256(raw).hexdigest() == LOOSE_KERN_SHA,
              "loose kernel decompressed sha")
        check(b"Nov 18 02:42:02 UTC 2026" in raw, "loose kernel date Nov 2026")
        check(b"clang version 21" in raw, "loose kernel clang21 (not Samsung ship)")
        roff = h["page_size"] + align(h["kernel_size"])
        rraw = gzip.decompress(data[roff:roff + h["ramdisk_size"]])
        check(b"magisk" in rraw.lower(), "loose ramdisk Magisk strings")


def main():
    args = sys.argv[1:]
    try:
        seed_check()
        if args:
            expect = args[1].lower() if len(args) > 1 else None
            check_image(Path(args[0]), expect)
        else:
            negative_mode()
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
