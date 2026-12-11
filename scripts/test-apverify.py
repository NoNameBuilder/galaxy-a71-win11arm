#!/usr/bin/env python3
"""APVERIFY harness. Stdlib only, fast, re-runnable.

Live checks: exact zip sizes, central-directory member lists (both zips),
BL zip sha256 (streamed), _FirmwareInfo bytes sha + AP==BL identity,
AP tar first entry via zip-member stream (headers only, no extraction).
AP zip sha256 is audit-only: asserted as audit token, never recomputed
here (see APVERIFY-AUDIT.md tradeoff). Exit 0=PASS 1=FAIL.
"""
import hashlib, sys, tarfile, zipfile
from pathlib import Path

def find_root():
    here = Path(__file__).resolve().parent
    for d in [here, *here.parents]:
        if (d / "APVERIFY-AUDIT.md").exists():
            return d
    return Path.cwd()

ROOT = find_root()
AUDIT = ROOT / "APVERIFY-AUDIT.md"
AP_NAME = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
           "user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
BL_NAME = ("BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
           "user_low_ship_MULTI_CERT.tar.md5.zip")
AP_ZIP = Path("/home/signalss/Downloads") / AP_NAME
BL_ZIP = Path("/home/signalss/Downloads") / BL_NAME
AP_SIZE = 5853721210
BL_SIZE = 50958440
BL_SHA = "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
AP_SHA_AUDIT_ONLY = "e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00"
FW_SHA = "80daa81f48e8928827f804a34156f9d7cf2df2d7dc6160748d3b4296c674146f"
AP_MEMBERS = [
    ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
     "user_low_ship_MULTI_CERT_meta_OS13.tar.md5", 7367731322, 5853720324),
    ("_FirmwareInfo_Samfw.com.txt", 719, 276),
]
BL_MEMBERS = [
    ("BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
     "user_low_ship_MULTI_CERT.tar.md5", 64655472, 50957702),
    ("_FirmwareInfo_Samfw.com.txt", 719, 276),
]
fails = []

def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond

def sha256_stream(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def members(p):
    with zipfile.ZipFile(p) as z:
        return [(i.filename, i.file_size, i.compress_size) for i in z.infolist()]

def firmware(p):
    with zipfile.ZipFile(p) as z:
        return z.read("_FirmwareInfo_Samfw.com.txt")

def main():
    try:
        check(AP_ZIP.exists(), "AP zip present")
        check(BL_ZIP.exists(), "BL zip present")
        if AP_ZIP.exists():
            check(AP_ZIP.stat().st_size == AP_SIZE, f"AP zip size {AP_SIZE}")
        if BL_ZIP.exists():
            check(BL_ZIP.stat().st_size == BL_SIZE, f"BL zip size {BL_SIZE}")
            sha = sha256_stream(BL_ZIP)
            check(sha == BL_SHA, f"BL zip sha256 {sha}")
        if AP_ZIP.exists() and BL_ZIP.exists():
            check(members(AP_ZIP) == AP_MEMBERS, "AP members exact (name/file_size/compress_size)")
            check(members(BL_ZIP) == BL_MEMBERS, "BL members exact (name/file_size/compress_size)")
            fw_ap, fw_bl = firmware(AP_ZIP), firmware(BL_ZIP)
            check(len(fw_ap) == 719 and len(fw_bl) == 719, "FirmwareInfo 719B both zips")
            check(hashlib.sha256(fw_ap).hexdigest() == FW_SHA, "AP FirmwareInfo sha256 token")
            check(hashlib.sha256(fw_bl).hexdigest() == FW_SHA, "BL FirmwareInfo sha256 token")
            check(fw_ap == fw_bl, "FirmwareInfo bytes identical AP==BL")
            # AP tar first entry only: stream zip member, read first header, stop.
            with zipfile.ZipFile(AP_ZIP) as z:
                tar_name = AP_MEMBERS[0][0]
                with z.open(tar_name) as f:
                    with tarfile.open(fileobj=f, mode="r|*") as tf:
                        first = next(iter(tf), None)
                        got = (first.name, first.size) if first else None
            check(got == ("boot.img.lz4", 17972985),
                  f"AP tar first entry boot.img.lz4:17972985 got={got}")
        t = AUDIT.read_text() if AUDIT.exists() else ""
        check(bool(t), "APVERIFY-AUDIT.md present")
        for tok in (
            f"AP_SHA256_AUDIT_ONLY={AP_SHA_AUDIT_ONLY}",
            f"BL_SHA256={BL_SHA}",
            f"FIRMWAREINFO_SHA256={FW_SHA}",
            "BOOT_IMG_LZ4=boot.img.lz4:17972985",
            "BOOT_IMG_PLAIN=ABSENT",
            "must NOT re-hash AP",
            AP_NAME,
            "_meta_OS13",
        ):
            check(tok in t, f"audit token {tok[:64]}")
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
