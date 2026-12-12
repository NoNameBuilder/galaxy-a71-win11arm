#!/usr/bin/env python3
"""STOCKZIP1 harness. Stdlib only, `nice -n 10`, fast (BL tar ~1s).
Asserts STOCKZIP1-AUDIT.md tokens (zip names/sizes, every BL/AP entry
name:size, CP/CSC-absent + super/vbmeta present tokens,
SLOT-ORDER-PROVEN map token, recorded sha) plus live checks: BL/AP
zip stat + zipfile namelist, BL tar member names (tarfile r|
streaming), ~/Downloads CP/CSC DXB1 scan.
Tradeoff: does NOT re-stream AP tar (exceeds 60s cap past entry 10);
AP entries 11-12 asserted as recorded census tokens.
Audit path override STOCKZIP1_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stockzip1/, flip member token
super.img.lz4:4963065115 -> :4963065116, validate copy -> FAIL rc1.
Exit 0=PASS 1=FAIL.
"""
import io, os, sys, tarfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKZIP1_AUDIT"]) if os.environ.get("STOCKZIP1_AUDIT") else ROOT / "STOCKZIP1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stockzip1"
DL = Path.home() / "Downloads"
BL_NAME = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_NAME = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
BL_INNER = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_INNER = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
FLIP_OLD = "super.img.lz4:4963065115"
FLIP_NEW = "super.img.lz4:4963065116"

BL_ENTRIES = [
    ("abl.elf.lz4", 1194380), ("xbl.elf.lz4", 2752506),
    ("xbl_config.elf.lz4", 23169), ("tz.mbn.lz4", 829007),
    ("hyp.mbn.lz4", 235374), ("devcfg.mbn.lz4", 20979),
    ("aop.mbn.lz4", 107425), ("bksecapp.mbn.lz4", 52034),
    ("cmnlib.mbn.lz4", 300079), ("cmnlib64.mbn.lz4", 352759),
    ("keymaster64.mbn.lz4", 143483), ("qupv3fw.elf.lz4", 21261),
    ("sec.elf.lz4", 3539), ("apdp.mbn.lz4", 3262),
    ("msadp.mbn.lz4", 3262), ("storsec.mbn.lz4", 9518),
    ("vaultkeeper.mbn.lz4", 875695), ("NON-HLOS.bin.lz4", 41544433),
    ("dspso.bin.lz4", 16088910), ("uefi_sec.mbn.lz4", 71794),
    ("vbmeta.img.lz4", 3339),
]
AP_ENTRIES = [
    ("boot.img.lz4", 17972985), ("recovery.img.lz4", 31707720),
    ("dtbo.img.lz4", 870998), ("userdata.img.lz4", 1568179110),
    ("persist.img.lz4", 1651), ("misc.bin.lz4", 2530),
    ("vbmeta.img.lz4", 3339), ("vbmeta_samsung.img.lz4", 2588),
    ("metadata.img.lz4", 1287), ("super.img.lz4", 4963065115),
    ("meta-data", 0), ("meta-data/fota.zip", 785908564),
]
NEEDLES = [
    BL_NAME, AP_NAME, BL_INNER, AP_INNER,
    "50958440", "5853721210", "64655472", "7367731322",
    "_FirmwareInfo_Samfw.com.txt",
    "BL_TAR_COUNT=21", "AP_TAR_LIVE_REACHED=10/12", "AP_TAR_RECORDED_COUNT=12",
    "DL_CP_CSC_DXB1_COUNT=0",
    "CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO",
    "BL-PRESENT: YES", "AP-PRESENT: YES",
    "SUPER-PRESENT: YES", "VBMETA-PRESENT: YES",
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN", "SLOT-ORDER-PROVEN",
    "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50",
    "e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00",
    "NO-EVIDENCE", "You can't send the compressed file to the device",
    "does not re-stream the AP tar",
] + [f"{n}:{s}" for n, s in BL_ENTRIES + AP_ENTRIES]

fails = []
def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond

def validate_text(t):
    f = []
    for n in NEEDLES:
        if n not in t:
            f.append(f"missing token: {n[:80]}")
    return f

def live_checks():
    try:
        bl, ap = DL / BL_NAME, DL / AP_NAME
        check(bl.exists() and bl.stat().st_size == 50958440, f"live BL zip stat 50958440 {bl}")
        check(ap.exists() and ap.stat().st_size == 5853721210, f"live AP zip stat 5853721210 {ap}")
        if bl.exists():
            with zipfile.ZipFile(bl) as z:
                check(z.namelist() == [BL_INNER, "_FirmwareInfo_Samfw.com.txt"], "live BL zip namelist")
                with z.open(BL_INNER) as raw:
                    fobj = io.BufferedReader(raw, buffer_size=8 * 1024 * 1024)
                    with tarfile.open(fileobj=fobj, mode="r|") as tf:
                        got = [(m.name, m.size) for m in tf]
                check(got == BL_ENTRIES, f"live BL tar names+sizes count={len(got)}")
        if ap.exists():
            with zipfile.ZipFile(ap) as z:
                check(z.namelist() == [AP_INNER, "_FirmwareInfo_Samfw.com.txt"], "live AP zip namelist")
        hits = [n for n in os.listdir(DL)
                if "A715FXXSBDXB1" in n and n.startswith(("CP_", "CSC_", "HOME_CSC_"))]
        check(hits == [], f"live Downloads CP/CSC DXB1 absent hits={hits}")
    except Exception as e:
        print(f"FAIL exception live: {e}")
        fails.append(str(e))

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--seed":
        try:
            text = AUDIT.read_text(errors="replace")
        except Exception as e:
            print(f"FAIL cannot read {AUDIT}: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "STOCKZIP1-AUDIT-seed.md"
        seed.write_text(text.replace(FLIP_OLD, FLIP_NEW))
        print(f"seed copy {seed} member token {FLIP_OLD} -> {FLIP_NEW}")
        t = seed.read_text(errors="replace")
        f = validate_text(t)
        for x in f:
            print(f"FAIL {x}")
        try:
            seed.unlink(missing_ok=True)
            print("ok   seed copy removed")
        except Exception as e:
            print(f"FAIL seed cleanup: {e}")
        print("PASS" if not f else "FAIL")
        return 1 if f else 0
    try:
        check(AUDIT.exists(), f"audit present {AUDIT}")
        t = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
        for n in NEEDLES:
            check(n in t, f"audit token {n[:80]}")
        # internal flipped-token rejection (no live checks needed)
        check(bool(validate_text(t.replace(FLIP_OLD, FLIP_NEW))), "seed: flipped member token rejected")
        live_checks()
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
