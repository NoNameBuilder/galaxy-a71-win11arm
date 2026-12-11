#!/usr/bin/env python3
"""RECOVERYALT harness. Stdlib only.

default      audit mode: AP_WANTED constant; BL zip re-parsed with zipfile
             (FirmwareInfo txt tokens + sha/len + absence of A715F/DXB1/model
             id in that txt; A715F/DXB1 in BL/AP filenames; BL tar 21 members,
             abl/xbl present, no boot/recovery); RECOVERYALT-AUDIT.md needles;
             loose boot-stock-a715f.img disqualifiers re-checked live.
<txtfile>    validate one FirmwareInfo txt copy with same token asserts.
             Seed (tampered txt copy in tmp) must FAIL here.
Exit 0=PASS 1=FAIL.
"""
import gzip, hashlib, io, struct, sys, tarfile, zipfile, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RECOVERYALT-AUDIT.md"
BL_ZIP = Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_"
              "MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
BL_SHA = "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
AP_WANTED = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_"
             "MULTI_CERT.tar.md5.zip")
TXT_NAME = "_FirmwareInfo_Samfw.com.txt"
TXT_LEN = 719
TXT_SHA = "80daa81f48e8928827f804a34156f9d7cf2df2d7dc6160748d3b4296c674146f"
TXT_TOKENS = [
    "https://samfw.com ~~ Samsung Firmware Download",
    "https://mifirm.net ~~ Xiaomi Firmware Download",
    "This firmware is official from Samsung Cloud Server.",
    "Uploaded and sharing in Samfw.com.",
    "USE AT YOUR OWN RISK",
]
TXT_FORBIDDEN = ["A715F", "DXB1", "MQB77793475"]
TAR_MEMBERS = [
    "abl.elf.lz4", "xbl.elf.lz4", "xbl_config.elf.lz4", "tz.mbn.lz4",
    "hyp.mbn.lz4", "devcfg.mbn.lz4", "aop.mbn.lz4", "bksecapp.mbn.lz4",
    "cmnlib.mbn.lz4", "cmnlib64.mbn.lz4", "keymaster64.mbn.lz4",
    "qupv3fw.elf.lz4", "sec.elf.lz4", "apdp.mbn.lz4", "msadp.mbn.lz4",
    "storsec.mbn.lz4", "vaultkeeper.mbn.lz4", "NON-HLOS.bin.lz4",
    "dspso.bin.lz4", "uefi_sec.mbn.lz4", "vbmeta.img.lz4",
]
LOOSE = Path("/home/signalss/a71-work/boot-stock-a715f.img")
LOOSE_SHA = "85ffbaad37307ac86c52ac80402525a58f103d77bad501b4534e6d27ee2e40e7"
LOOSE_TOKENS = ["Android 16", "Magisk", "clang version 21",
                "Nov 18 02:42:02 UTC 2026"]
fails = []


def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond


def txt_failures(data):
    out = []
    try:
        t = data.decode("utf-8")
    except Exception as e:
        return [f"txt utf8 decode: {e}"]
    if len(data) != TXT_LEN:
        out.append(f"txt len {len(data)} != {TXT_LEN}")
    if hashlib.sha256(data).hexdigest() != TXT_SHA:
        out.append("txt sha256 mismatch")
    for tok in TXT_TOKENS:
        if tok not in t:
            out.append(f"txt missing token: {tok}")
    for tok in TXT_FORBIDDEN:
        if tok in t:
            out.append(f"txt forbidden token present: {tok}")
    return out


def decode_os(v):
    return ((v >> 25) & 0x7FF, (v >> 18) & 0x7F, (v >> 11) & 0x7F,
            2000 + ((v >> 4) & 0x7F), v & 0xF)


def parse_header(data):
    if len(data) < 48:
        raise ValueError(f"short file {len(data)}")
    if data[0:8] != b"ANDROID!":
        raise ValueError(f"bad magic {data[0:8]!r}")
    ks, ka, rs, ra, ss, sa, tags, page, w40 = struct.unpack_from("<9I", data, 8)
    ver = w40 if w40 in (1, 2, 3, 4) else 0
    osv = struct.unpack_from("<I", data, 44 if ver else 40)[0]
    if page < 512 or page > 65536 or page & (page - 1):
        raise ValueError(f"bad page_size {page}")
    if ks == 0:
        raise ValueError("kernel_size 0")
    return dict(kernel_size=ks, ramdisk_size=rs, page_size=page,
                header_version=ver, os_decode=decode_os(osv))


def seed_check():
    good = b" ".join(x.encode() for x in TXT_TOKENS)
    # genuine-length tamper: swap a required token, add forbidden id
    bad = bytearray(good)
    bad = bytes(bad).replace(b"samfw.com", b"evil.example", 1)
    bad += b" A715FXXSBDXB1"
    check(bool(txt_failures(bad)), "seed: tampered txt rejected (token assert)")


def audit_mode():
    check(AP_WANTED == "AP_A715FXXSBDXB1_A715FXXSBDXB1_"
          "MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip",
          "AP filename constant exact")
    check("A715F" in AP_WANTED and "DXB1" in AP_WANTED,
          "A715F/DXB1 present in AP_WANTED constant")
    check(not (Path("/home/signalss/Downloads") / AP_WANTED).exists(),
          "AP zip absent at Downloads path (negative case)")
    check(AUDIT.exists(), "RECOVERYALT-AUDIT.md present")
    t = AUDIT.read_text() if AUDIT.exists() else ""
    for needle in (AP_WANTED, TXT_SHA, BL_SHA,
                   "https://samfw.com ~~ Samsung Firmware Download",
                   "https://mifirm.net ~~ Xiaomi Firmware Download",
                   "This firmware is official from Samsung Cloud Server.",
                   "USE AT YOUR OWN RISK",
                   "heimdall flash --BOOT out/stock-boot-DXB1.img",
                   "boot.img.lz4", "recovery.img", "UNKNOWN",
                   LOOSE_SHA, *LOOSE_TOKENS,
                   "(a) loose boot-stock-a715f.img",
                   "(b) stock recovery sideload OTA",
                   "(c) current recovery adb pull",
                   "(d) CSC/OJM-only",
                   "AP here", "A715FXXSBDXB1"):
        check(needle in t, f"audit records {needle[:70]}")

    check(BL_ZIP.exists(), "BL zip present")
    if not BL_ZIP.exists():
        return
    check("A715F" in BL_ZIP.name and "DXB1" in BL_ZIP.name,
          "A715F/DXB1 present in BL zip filename (not in FirmwareInfo txt)")
    sha = hashlib.sha256(BL_ZIP.read_bytes()).hexdigest()
    check(sha == BL_SHA, f"BL zip sha256 {sha}")
    with zipfile.ZipFile(BL_ZIP) as z:
        names = z.namelist()
        check(names == ["BL_A715FXXSBDXB1_A715FXXSBDXB1_"
                         "MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
                         TXT_NAME], "zip members as audited")
        check("A715F" in names[0] and "DXB1" in names[0],
              "A715F/DXB1 present in inner tar member name")
        txt = z.read(TXT_NAME)
        raw = z.read(names[0])
    for f in txt_failures(txt):
        check(False, f)
    check(not txt_failures(txt), "FirmwareInfo txt tokens/sha/len exact, no model/PDA id")
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as tf:
        members = [m.name for m in tf.getmembers()]
    check(members == TAR_MEMBERS, "BL tar 21 members as audited")
    check("abl.elf.lz4" in members and "xbl.elf.lz4" in members
          and "vbmeta.img.lz4" in members, "BL tar abl/xbl/vbmeta present (context)")
    check(not any(m.endswith("boot.img") for m in members),
          "boot.img absent from BL tar")
    check(not any(m.endswith("recovery.img") for m in members),
          "recovery.img absent from BL tar")

    check(LOOSE.exists(), f"loose candidate present {LOOSE}")
    if LOOSE.exists():
        data = LOOSE.read_bytes()
        check(hashlib.sha256(data).hexdigest() == LOOSE_SHA,
              "loose sha256 (disqualifier)")
        h = parse_header(data)
        print("loose header", h)
        check(h["os_decode"] == (16, 0, 0, 2026, 11),
              f"loose os_decode Android16/2026-11 {h['os_decode']}")
        align = lambda n: (n + h["page_size"] - 1) // h["page_size"] * h["page_size"]
        kern = data[h["page_size"]:h["page_size"] + h["kernel_size"]]
        kraw = zlib.decompressobj(31).decompress(kern)
        check(b"Nov 18 02:42:02 UTC 2026" in kraw, "loose kernel date Nov 2026")
        check(b"clang version 21" in kraw, "loose kernel clang21")
        roff = h["page_size"] + align(h["kernel_size"])
        rraw = gzip.decompress(data[roff:roff + h["ramdisk_size"]])
        check(b"magisk" in rraw.lower(), "loose ramdisk Magisk")


def main():
    args = sys.argv[1:]
    try:
        seed_check()
        if args:
            data = Path(args[0]).read_bytes()
            bad = txt_failures(data)
            for f in bad:
                check(False, f)
            check(not bad, f"txt token asserts for {args[0]}")
        else:
            audit_mode()
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
