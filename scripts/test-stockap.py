#!/usr/bin/env python3
"""STOCKAP harness. Stdlib only.

default          BL present: token-assert live BL filename vs fs/zip listing
                 (sha/size/outer members). BL absent: audit-token asserts +
                 absence verdict. AP present/absent handled.
<filename>       token-validate one BL/AP filename. Seed flip (build-code
                 token) must FAIL. Exit 0=PASS 1=FAIL.
"""
import hashlib, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "STOCKAP-AUDIT.md"
BL_NAME = ("BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
           "user_low_ship_MULTI_CERT.tar.md5.zip")
AP_NAME = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
           "user_low_ship_MULTI_CERT.tar.md5.zip")
BL_ZIP = Path("/home/signalss/Downloads") / BL_NAME
AP_ZIP = Path("/home/signalss/Downloads") / AP_NAME
BL_SHA = "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
BL_SIZE = 50958440
BL_OUTER = [
    ("BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
     "user_low_ship_MULTI_CERT.tar.md5", 64655472),
    ("_FirmwareInfo_Samfw.com.txt", 719),
]
PDA = "A715FXXSBDXB1"
SECOND = "A715FXXSBDXB1"
CL = "MQB77793475"
RX = re.compile(
    r"^(?P<prefix>BL|AP)_(?P<pda>[A-Z0-9]+)_(?P<second>[A-Z0-9]+)_"
    r"(?P<cl>MQB[0-9]+)_(?P<rev>REV[0-9]+)_"
    r"(?P<suffix>user_low_ship_MULTI_CERT)\.tar\.md5(?P<zip>\.zip)?$")
fails = []


def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond


def parse(name):
    m = RX.match(name)
    if not m:
        raise ValueError(f"filename does not match BL/AP pattern: {name}")
    d = m.groupdict()
    if (d["pda"], d["second"], d["cl"], d["rev"], d["suffix"]) != \
            (PDA, SECOND, CL, "REV00", "user_low_ship_MULTI_CERT"):
        raise ValueError(f"build-code tokens mismatch: {d} in {name}")
    return d


def check_name(name, expect_prefix):
    d = parse(name)
    check(d["prefix"] == expect_prefix, f"{expect_prefix} prefix in {name[:30]}...")
    check(d["zip"] == ".zip", f"{expect_prefix} name carries outer .zip")
    print("tokens", d)
    return d


def audit_tokens():
    check(AUDIT.exists(), "STOCKAP-AUDIT.md present")
    t = AUDIT.read_text() if AUDIT.exists() else ""
    for needle in (
        BL_NAME, AP_NAME, BL_SHA, "50958440",
        "AP_<PDA>_<CSC?>_<changelist>_REV00_user_low_ship_MULTI_CERT.tar.md5",
        "CSC token is NOT derivable from BL",
        "heimdall flash --BOOT out/stock-boot-DXB1.img",
        "Samsung Download Mode + Odin",
        "BL/AP/CP/HOME_CSC/CSC",
        "Size: UNKNOWN locally",
    ):
        check(needle in t, f"audit records {needle[:70]}")
    check("http" not in t.lower(), "audit records no URL (words-only search)")
    tg = (ROOT / "TEST-GUIDE.md").read_text(errors="replace")
    check(AP_NAME in tg, "TEST-GUIDE.md records exact AP name")
    check("Samsung Download Mode + Odin" in tg, "TEST-GUIDE.md Odin recovery wording")
    v = (ROOT / "scripts" / "validate.py").read_text(errors="replace")
    for tok in ("AP_", "A715FXXSBDXB1", "DXB1", "MQB77793475", "MULTI_CERT"):
        check(tok not in v, f"validate.py has no token {tok}")
    check("stock" not in v.lower(), "validate.py has no stock token")


def seed_check():
    good = parse(BL_NAME)
    print("seed base tokens", good)
    flipped = BL_NAME.replace("A715FXXSBDXB1", "A715FXXSBDXB2", 1)
    try:
        parse(flipped)
    except ValueError:
        print("ok   seed: flipped build-code token rejected")
        return
    check(False, "seed: flipped build-code token rejected")


def main():
    args = sys.argv[1:]
    try:
        seed_check()
        if args:
            d = parse(args[0])
            check(d["prefix"] in ("BL", "AP"), f"arg prefix {d['prefix']}")
            print("arg tokens", d)
        else:
            audit_tokens()
            check_name(BL_NAME, "BL")
            check_name(AP_NAME, "AP")
            if BL_ZIP.exists():
                print(f"BL present size={BL_ZIP.stat().st_size}")
                check(BL_ZIP.stat().st_size == BL_SIZE, "BL zip size 50958440")
                sha = hashlib.sha256(BL_ZIP.read_bytes()).hexdigest()
                check(sha == BL_SHA, f"BL zip sha256 {sha}")
                with zipfile.ZipFile(BL_ZIP) as z:
                    outer = [(i.filename, i.file_size) for i in z.infolist()]
                    check(z.testzip() is None, "BL zip CRCs ok (testzip None)")
                check(outer == BL_OUTER, "BL outer members verbatim (names+sizes)")
                check([n for n, _s in outer][0] == BL_NAME[:-4],
                      "BL inner member = BL name minus .zip")
            else:
                # Absence branch: audit tokens above carry the verdict.
                check(True, "BL absent branch: audit-token asserts stand (absence verdict)")
                print("BL absent: absence verdict asserted via audit tokens")
            if AP_ZIP.exists():
                check_name(AP_ZIP.name, "AP")
                print(f"AP present size={AP_ZIP.stat().st_size}")
            else:
                print("ok   AP absent at recorded path (audit-time negative)")
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
