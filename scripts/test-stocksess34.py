#!/usr/bin/env python3
"""STOCKSESS34 harness. Stdlib only, `nice -n 10`, fast (stat/listdir/text only).
Asserts STOCKSESS34-AUDIT.md tokens (SPEC-CURRENT/STALE: 0, SLOT-ORDER-PROVEN
in WEBSTOCK1_VERDICT= form, SUPPLY-SOURCE-FOUND token form as in STOCK-READY L40 +
exact CP/CSC/HOME_CSC tokens, CP-PRESENT: NO token form as found, sizes, BL/AP names,
CP/CSC absent + user-supply, slot map + wipe/keep, super/vbmeta,
Odin-on-Windows + heimdall #502, STOP branches, <=BOOT gates,
GUIDE42/GUIDE43 cap-42, RUNBOOK-CURRENT, HEAD d9d4d04/a3078cf/922e45f/7d53cd4/9f6aa7f)
plus live checks: BL/AP zip stat sizes, ~/Downloads CP/CSC DXB1 scan,
STOCK-READY.md 42 lines L40+L10/L37 gates,
WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS32/STOCKREADY35 tokens.
Audit path override STOCKSESS34_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stocksess34/, flip SUPPLY-SOURCE-FOUND ->
SUPPLY-SOURCE-NOT-FOUND, validate copy -> FAIL rc1 expected, copy removed.
Exit 0=PASS 1=FAIL.
"""
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKSESS34_AUDIT"]) if os.environ.get("STOCKSESS34_AUDIT") else ROOT / "STOCKSESS34-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stocksess34"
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
    "49b2ba07352a89f295970abaac9808fe93c69c1d", "49b2ba0",
    "43511cb63f493157bea60e95539d6c957073e8ad", "43511cb",
    "1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1", "1697f04",
    "d9d4d043dd335c2238209c6cd0811a5a7e02c3ca", "d9d4d04",
    "a3078cf82f89862211c657b8a780f5773d711774", "a3078cf",
    "922e45fc4ac9995de5bff6fe60388457b6404590", "922e45f",
    "7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f", "7d53cd4",
    "9f6aa7f446d6d734eb48143b6feb99d0d99c5a52", "9f6aa7f", "9f6aa7f4",
    "a2aa749d164da4df6faaab91f65fe6ef3becaf55", "a2aa749",
    "2e7d736edfa59509ec5025d7c664f8d6a2c4f77f", "2e7d736", "2e7d736e",
    "40d57714f1b59f7132a9eba0db8d054095780421", "40d5771",
    "67187280a58b5349dda8b4e67b6e7c73b024ab10", "6718728",
    "9a483dfe1cec786fc26dc355e25907ff7e03d99b", "9a483df",
    "178e77456dd6293acb52d7cb56d6aca2bd24464a", "178e774",
    "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8", "ec580bf",
    "b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f", "b0ba53a",
    "e4a84422b318396791844ca5145c050a64f6d06d", "e4a8442",
    "ef72667ca6c1926331402b69b3ece30be2c56a0f", "ef72667",
    "e276c21e949809d542cccb3b30e7c306f558fbc9", "e276c21",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a", "2a64f82",
    "15978e1ad645d28ea456b66d77dfd1746214739e", "15978e1",
    "9f1a63bbc616fb0cc4f5dc882052480826226c56", "9f1a63b",
    "437b933caa2ab39f2e68739c390f9240540a5a6b", "437b933",
    "9b82943028066302ccad63b343d586807c9932da", "9b82943",
    "253b0e49796818e2684e4449d04b18ab2a030281", "253b0e4",
    "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510", "ee6509f",
    "8418d2bc6359b623c503d46559228c1565f6ea1f", "8418d2b",
    "21075aadaf61351bb5a35ae4a086986483411e1b", "21075aa",
    "455ac0a32fe78e7f2d379f28f5c4575b286f9230", "455ac0a",
    "ae81de85c30e2a5265484745f43c100df4dfb82a", "ae81de8",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6", "debe2b9",
    "abaa5edc9a314386a75e4422dfe3fca5ed8b737c", "abaa5ed", "abaa5edc",
    "106f87e2628c54c5cf884cc8444c5c431adb8d8d", "106f87e",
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
    "BL\u2192BL", "AP\u2192AP", "CP\u2192CP", "CSC/HOME_CSC\u2192CSC",
    "CSC erases the phone, HOME_CSC keeps your data",
    "No temporal slot order asserted",
    "SUPER-PRESENT: YES", "super.img.lz4:4963065115",
    "VBMETA-PRESENT: YES", "vbmeta.img.lz4:3339",
    "Odin fact (Windows only", "Odin on Windows", "Odin's internal",
    "https://github.com/Benjamin-Dobell/Heimdall/issues/502",
    "You can't send the compressed file to the device",
    "NO-EVIDENCE", "--AP", "AP slot",
    "STOP: wrong-variant AP", "\u2264 BOOT",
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
        hits_any = [n for n in os.listdir(DL) if n.startswith(("CP_", "CSC_", "HOME_CSC_"))]
        check(hits_any == [], f"live Downloads CP/CSC ANY absent hits={hits_any}")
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
        check("Odin on Windows" in l38, "live STOCK-READY L38 Odin on Windows token")
        check("\u2264 BOOT" in lines[9] and "\u2264 BOOT" in lines[36], "live STOCK-READY L10/L37 <=BOOT gates")
        ws = ROOT / "WEBSTOCK1-AUDIT.md"
        wt = ws.read_text(errors="replace") if ws.exists() else ""
        check("WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN" in wt, "live WEBSTOCK1 verdict token")
        check("https://github.com/Benjamin-Dobell/Heimdall/issues/502" in wt, "live WEBSTOCK1 #502 token")
        w2 = ROOT / "WEBSTOCK2-AUDIT.md"
        w2t = w2.read_text(errors="replace") if w2.exists() else ""
        check("WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND" in w2t, "live WEBSTOCK2 verdict token")
        check(SUPPLY_FORM not in w2t or "SUPPLY-SOURCE-FOUND" in w2t, "live WEBSTOCK2 SUPPLY-SOURCE-FOUND token")
        check(CP_NAME in w2t, "live WEBSTOCK2 exact CP token")
        zz = ROOT / "STOCKZIP1-AUDIT.md"
        zt = zz.read_text(errors="replace") if zz.exists() else ""
        check("CP-PRESENT: NO" in zt and "DL_CP_CSC_DXB1_COUNT=0" in zt, "live STOCKZIP1 CP-PRESENT: NO + DL count tokens")
        s32 = ROOT / "STOCKSESS32-AUDIT.md"
        s32t = s32.read_text(errors="replace") if s32.exists() else ""
        check("SPEC-CURRENT" in s32t and "STALE: 0" in s32t and "a3078cf82f89862211c657b8a780f5773d711774" in s32t, "live STOCKSESS32 SPEC-CURRENT @a3078cf tokens")
        check("SUPPLY-SOURCE-FOUND" in s32t and "CP-PRESENT: NO" in s32t, "live STOCKSESS32 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        s33 = ROOT / "STOCKSESS33-AUDIT.md"
        s33t = s33.read_text(errors="replace") if s33.exists() else ""
        check("SPEC-CURRENT" in s33t and "STALE: 0" in s33t and "1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1" in s33t, "live STOCKSESS33 SPEC-CURRENT @1697f04 tokens")
        check("SUPPLY-SOURCE-FOUND" in s33t and "CP-PRESENT: NO" in s33t, "live STOCKSESS33 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        r36 = ROOT / "STOCKREADY36-AUDIT.md"
        r36t = r36.read_text(errors="replace") if r36.exists() else ""
        check("RUNBOOK-CURRENT" in r36t and "STALE: 0" in r36t and "49b2ba07352a89f295970abaac9808fe93c69c1d" in r36t and "49b2ba0" in r36t, "live STOCKREADY36 RUNBOOK-CURRENT @49b2ba0 tokens")
        check("SUPPLY-SOURCE-FOUND" in r36t and "CP-PRESENT: NO" in r36t, "live STOCKREADY36 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        r35 = ROOT / "STOCKREADY35-AUDIT.md"
        r35t = r35.read_text(errors="replace") if r35.exists() else ""
        check("RUNBOOK-CURRENT" in r35t and "STALE: 0" in r35t and "d9d4d043dd335c2238209c6cd0811a5a7e02c3ca" in r35t and "d9d4d04" in r35t, "live STOCKREADY35 RUNBOOK-CURRENT @d9d4d04 tokens")
        check("SUPPLY-SOURCE-FOUND" in r35t and "CP-PRESENT: NO" in r35t, "live STOCKREADY35 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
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
        seed = SCRATCH / "STOCKSESS34-AUDIT-seed.md"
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
