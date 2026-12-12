#!/usr/bin/env python3
"""STOCKSESS24 harness. Stdlib only, `nice -n 10`, fast (stat/listdir/text only).
Asserts STOCKSESS24-AUDIT.md tokens (SPEC-CURRENT/STALE: 0, SLOT-ORDER-PROVEN
in WEBSTOCK1_VERDICT= form, SUPPLY-SOURCE-FOUND token form as in STOCK-READY L40 +
exact CP/CSC/HOME_CSC tokens, CP-PRESENT: NO token form as found, sizes, BL/AP names,
CP/CSC absent + user-supply, slot map + wipe/keep, super/vbmeta,
Odin-on-Windows + heimdall #502, STOP branches, <=BOOT gates,
GUIDE42/GUIDE43 cap-42, RUNBOOK-CURRENT, HEAD ee6509f/8418d2b/455ac0a/ae81de8/4481fe6/5fa9171/7239865/96d31c0/3a13fea/329b31e/2833b38/afac6fd/67566c6/4eb0bd0/9779394/010b817/734e6ab/d89975f/fd10e1e/6ba012e/f126b66/81a61ef/c10d4bc/de39483/8f7c518/a98e535/32c1a8d/4310784/d608253/833de04/cc38b5b/e2f0f37/d8f87e5/88539c5/c0e2c63/8c766bf)
plus live checks: BL/AP zip stat sizes, ~/Downloads CP/CSC DXB1 scan,
STOCK-READY.md 42 lines L40+L10/L37 gates,
WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS20/STOCKREADY20/STOCKSESS22/STOCKREADY22 tokens.
Audit path override STOCKSESS24_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stocksess24/, flip SUPPLY-SOURCE-FOUND ->
SUPPLY-SOURCE-NOT-FOUND, validate copy -> FAIL rc1 expected, copy removed.
Exit 0=PASS 1=FAIL.
"""
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKSESS24_AUDIT"]) if os.environ.get("STOCKSESS24_AUDIT") else ROOT / "STOCKSESS24-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stocksess24"
DL = Path.home() / "Downloads"
BL_NAME = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_NAME = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
CP_NAME = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_NAME = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_CSC_NAME = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
SUPPLY_FORM = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
FLIP_OLD = "SUPPLY-SOURCE-FOUND"
FLIP_NEW = "SUPPLY-SOURCE-NOT-FOUND"

NEEDLES = [
    "SPEC-CURRENT", "STALE: 0",
    "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510", "ee6509f",
    "8418d2bc6359b623c503d46559228c1565f6ea1f", "8418d2b",
    "455ac0a32fe78e7f2d379f28f5c4575b286f9230", "455ac0a",
    "ae81de85c30e2a5265484745f43c100df4dfb82a", "ae81de8",
    "4481fe66e71a1f7cd4d0548ef80120da930c76ce", "4481fe6",
    "5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e", "5fa9171",
    "7239865004e928306c729bdf495ce47e1eb37e12", "7239865",
    "96d31c0a3fe152080698bc9cd83d2ee00f9a65d2", "96d31c0",
    "3a13fea440d8c50295ae8aafbf9112c0821d7a5f", "3a13fea",
    "329b31ec857478b29510eb0e336f76d547dc5f0b", "329b31e",
    "2833b38d51106d1894d5cb548f5fa50b9e0f9c24", "2833b38",
    "afac6fd4f94dd2ead073879c58c213d6e3fff67b", "afac6fd",
    "67566c6d297be3c4ddb700d1294692d533bcf411", "67566c6",
    "4eb0bd0302050585f76168a26bdf5b7940336770", "4eb0bd0",
    "977939417929662d845c80a97eacc12ce922d913", "9779394",
    "010b8177d0ba24b3c1a23accaa5e1540a7774f51", "010b817",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d", "734e6ab",
    "d89975f1b3abdb7c7eabf63c33137f122be85991", "d89975f",
    "fd10e1ea54a120cda0bdddc00d653707e3d911b4", "fd10e1e",
    "6ba012e9a1378bd96f3a83325801fcd8ab7e1f35", "6ba012e",
    "f126b665e9719c4106ae0d35727b0cf772b92724", "f126b66",
    "81a61ef697866bde912abf4cabe3df993bfe2d26", "81a61ef",
    "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2", "c10d4bc",
    "de3948362bd730439c2c831342b6714c22606d04", "de39483",
    "8f7c5182865b59b64c8642c014e6b6817e86bc23", "8f7c518",
    "a98e535f2469e7af21b3d5e37414e3c68392b586", "a98e535",
    "32c1a8d8a76c0588da8f17704df887df88386cb4", "32c1a8d",
    "43107844183c2db253e5dc80dbba13461bbedc7f", "4310784",
    "d6082534691f6b80a3ef6f6f07087d28ff6b56cb", "d608253",
    "833de04f4028ba68b1c5e0a9177dd7489f63cb5b", "833de04",
    "cc38b5bb577b829aeac3ee33512d49beff0aa393", "cc38b5b",
    "e2f0f378e48cb02227fdeff5a667e41b9a825358", "e2f0f37",
    "d8f87e528cec20dd158bd5cbac672e2c0bd57567", "d8f87e5",
    "88539c51d96bc075d0d8d3593b4fab2a32d5b63c", "88539c5",
    "c0e2c639188cbcc371b5e4228f37469c50739356", "c0e2c63",
    "8c766bfb89689084da9d1e55b34c3a530088ac76", "8c766bf",
    "81c31db", "81c31db69e1547977e41dd4fb9ef935fbd3b32f3", "a1ac6c99", "1012d92",
    "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
    "RUNBOOK-CURRENT",
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN", "SLOT-ORDER-PROVEN",
    SUPPLY_FORM, "SUPPLY-SOURCE-FOUND", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND",
    CP_NAME, CSC_NAME, HOME_CSC_NAME,
    "user download same-package needed",
    BL_NAME, AP_NAME, "50958440", "5853721210",
    "A715FXXSBDXB1 / A715FXXSBDXB1", "SM-A715F", "SM-A716*",
    "BL-PRESENT: YES", "AP-PRESENT: YES",
    "CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO",
    "DL_CP_CSC_DXB1_COUNT=0", "DL_CP_CSC_ANY_COUNT=0", "slot readiness 2/4",
    "CP/CSC user-supply-needed", "map-proven-but-files-ABSENT",
    "need same-package CP+CSC files for 4-slot load",
    "STOP until supplied",
    "BL→BL", "AP→AP", "CP→CP", "CSC/HOME_CSC→CSC",
    "CSC erases the phone, HOME_CSC keeps your data",
    "No temporal slot order asserted",
    "SUPER-PRESENT: YES", "super.img.lz4:4963065115",
    "VBMETA-PRESENT: YES", "vbmeta.img.lz4:3339",
    "Odin fact (Windows only", "Odin on Windows", "Odin's internal",
    "https://github.com/Benjamin-Dobell/Heimdall/issues/502",
    "You can't send the compressed file to the device",
    "NO-EVIDENCE", "--AP", "AP slot",
    "STOP: wrong-variant AP", "≤ BOOT",
    "GUIDE42", "GUIDE43", "42 lines", "test-guide42.py",
]

fails = []
def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond

def validate_text(t):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in t]

def live_checks():
    try:
        bl, ap = DL / BL_NAME, DL / AP_NAME
        check(bl.exists() and bl.stat().st_size == 50958440, f"live BL zip stat 50958440 {bl}")
        check(ap.exists() and ap.stat().st_size == 5853721210, f"live AP zip stat 5853721210 {ap}")
        hits = [n for n in os.listdir(DL)
                if "A715FXXSBDXB1" in n and n.startswith(("CP_", "CSC_", "HOME_CSC_"))]
        check(hits == [], f"live Downloads CP/CSC DXB1 absent hits={hits}")
        sr = ROOT / "STOCK-READY.md"
        lines = sr.read_text(errors="replace").splitlines() if sr.exists() else []
        check(len(lines) == 42, f"live STOCK-READY.md 42 lines got={len(lines)}")
        l40 = lines[39] if len(lines) >= 40 else ""
        l38 = lines[37] if len(lines) >= 38 else ""
        check("SLOT-ORDER-PROVEN" in l40, "live STOCK-READY L40 SLOT-ORDER-PROVEN token")
        check(SUPPLY_FORM in l40, "live STOCK-READY L40 SUPPLY-SOURCE-FOUND form token")
        check(CP_NAME in l40 and CSC_NAME in l40 and HOME_CSC_NAME in l40, "live STOCK-READY L40 exact CP/CSC/HOME_CSC tokens")
        check("CP-PRESENT: NO" in l40 and "slot readiness 2/4" in l40, "live STOCK-READY L40 CP-PRESENT: NO form as found + 2/4")
        check("need same-package CP+CSC files for 4-slot load" in l40, "live STOCK-READY L40 CP/CSC user-supply token")
        check("user download same-package needed" in l40, "live STOCK-READY L40 user download token")
        check("No temporal slot order asserted" in l40, "live STOCK-READY L40 temporal token")
        check("Odin fact (Windows only" in l40, "live STOCK-READY L40 Odin fact (Windows only token")
        check("https://github.com/Benjamin-Dobell/Heimdall/issues/502" in l38, "live STOCK-READY L38 heimdall #502 token")
        check("You can't send the compressed file to the device" in l38, "live STOCK-READY L38 #502 maintainer quote token")
        check("≤ BOOT" in lines[9] and "≤ BOOT" in lines[36], "live STOCK-READY L10/L37 <=BOOT gates")
        ws = ROOT / "WEBSTOCK1-AUDIT.md"
        wt = ws.read_text(errors="replace") if ws.exists() else ""
        check("WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN" in wt, "live WEBSTOCK1 verdict token")
        check("https://github.com/Benjamin-Dobell/Heimdall/issues/502" in wt, "live WEBSTOCK1 #502 token")
        w2 = ROOT / "WEBSTOCK2-AUDIT.md"
        w2t = w2.read_text(errors="replace") if w2.exists() else ""
        check("WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND" in w2t, "live WEBSTOCK2 verdict token")
        check(CP_NAME in w2t, "live WEBSTOCK2 exact CP token")
        zz = ROOT / "STOCKZIP1-AUDIT.md"
        zt = zz.read_text(errors="replace") if zz.exists() else ""
        check("CP-PRESENT: NO" in zt and "DL_CP_CSC_DXB1_COUNT=0" in zt, "live STOCKZIP1 CP-PRESENT: NO + DL count tokens")
        s20 = ROOT / "STOCKSESS20-AUDIT.md"
        s20t = s20.read_text(errors="replace") if s20.exists() else ""
        check("SPEC-CURRENT" in s20t and "STALE: 0" in s20t and "329b31ec857478b29510eb0e336f76d547dc5f0b" in s20t, "live STOCKSESS20 SPEC-CURRENT @329b31e tokens")
        check("SUPPLY-SOURCE-FOUND" in s20t and "CP-PRESENT: NO" in s20t, "live STOCKSESS20 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        r20 = ROOT / "STOCKREADY20-AUDIT.md"
        r20t = r20.read_text(errors="replace") if r20.exists() else ""
        check("RUNBOOK-CURRENT" in r20t and "STALE: 0" in r20t and "96d31c0a3fe152080698bc9cd83d2ee00f9a65d2" in r20t, "live STOCKREADY20 RUNBOOK-CURRENT @96d31c0 tokens")
        check("SUPPLY-SOURCE-FOUND" in r20t and "CP-PRESENT: NO" in r20t, "live STOCKREADY20 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        s21 = ROOT / "STOCKSESS21-AUDIT.md"
        s21t = s21.read_text(errors="replace") if s21.exists() else ""
        check("SPEC-CURRENT" in s21t and "STALE: 0" in s21t and "96d31c0a3fe152080698bc9cd83d2ee00f9a65d2" in s21t, "live STOCKSESS21 SPEC-CURRENT @96d31c0 tokens")
        check("SUPPLY-SOURCE-FOUND" in s21t and "CP-PRESENT: NO" in s21t, "live STOCKSESS21 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        r21 = ROOT / "STOCKREADY21-AUDIT.md"
        r21t = r21.read_text(errors="replace") if r21.exists() else ""
        check("RUNBOOK-CURRENT" in r21t and "STALE: 0" in r21t and "7239865004e928306c729bdf495ce47e1eb37e12" in r21t, "live STOCKREADY21 RUNBOOK-CURRENT @7239865 tokens")
        check("SUPPLY-SOURCE-FOUND" in r21t and "CP-PRESENT: NO" in r21t, "live STOCKREADY21 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        s22 = ROOT / "STOCKSESS22-AUDIT.md"
        s22t = s22.read_text(errors="replace") if s22.exists() else ""
        check("SPEC-CURRENT" in s22t and "STALE: 0" in s22t and "7239865004e928306c729bdf495ce47e1eb37e12" in s22t, "live STOCKSESS22 SPEC-CURRENT @7239865 tokens")
        check("SUPPLY-SOURCE-FOUND" in s22t and "CP-PRESENT: NO" in s22t, "live STOCKSESS22 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        r22 = ROOT / "STOCKREADY22-AUDIT.md"
        r22t = r22.read_text(errors="replace") if r22.exists() else ""
        check("RUNBOOK-CURRENT" in r22t and "STALE: 0" in r22t and "5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e" in r22t, "live STOCKREADY22 RUNBOOK-CURRENT @5fa9171 tokens")
        check("SUPPLY-SOURCE-FOUND" in r22t and "CP-PRESENT: NO" in r22t, "live STOCKREADY22 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        s23 = ROOT / "STOCKSESS23-AUDIT.md"
        s23t = s23.read_text(errors="replace") if s23.exists() else ""
        check("SPEC-CURRENT" in s23t and "STALE: 0" in s23t and "ae81de85c30e2a5265484745f43c100df4dfb82a" in s23t, "live STOCKSESS23 SPEC-CURRENT @ae81de8 tokens")
        check("SUPPLY-SOURCE-FOUND" in s23t and "CP-PRESENT: NO" in s23t, "live STOCKSESS23 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        r24 = ROOT / "STOCKREADY24-AUDIT.md"
        r24t = r24.read_text(errors="replace") if r24.exists() else ""
        check("RUNBOOK-CURRENT" in r24t and "STALE: 0" in r24t and "8418d2bc6359b623c503d46559228c1565f6ea1f" in r24t, "live STOCKREADY24 RUNBOOK-CURRENT @8418d2b tokens")
        check("SUPPLY-SOURCE-FOUND" in r24t and "CP-PRESENT: NO" in r24t, "live STOCKREADY24 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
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
        seed = SCRATCH / "STOCKSESS24-AUDIT-seed.md"
        seed.write_text(text.replace(FLIP_OLD, FLIP_NEW))
        print(f"seed copy {seed} token {FLIP_OLD} -> {FLIP_NEW}")
        f = validate_text(seed.read_text(errors="replace"))
        for x in f:
            print(f"FAIL {x}")
        try:
            seed.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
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
        check(bool(validate_text(t.replace(FLIP_OLD, FLIP_NEW))), "seed: flipped SUPPLY-SOURCE-FOUND token rejected")
        check(bool(validate_text(t.replace("CP-PRESENT: NO", "CP-PRESENT: YES"))), "seed: flipped CP-PRESENT: NO token rejected")
        live_checks()
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
