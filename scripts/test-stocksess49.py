#!/usr/bin/env python3
"""STOCKSESS49 harness. Stdlib only, `nice -n 10`, fast (stat/listdir/text only).
Asserts STOCKSESS49-AUDIT.md tokens (SPEC-CURRENT/STALE: 0, SLOT-ORDER-PROVEN
in WEBSTOCK1_VERDICT= form, SUPPLY-SOURCE-FOUND token form as in STOCK-READY L40 +
exact CP/CSC/HOME_CSC tokens, CP-PRESENT: NO token form as found, sizes, BL/AP names,
CP/CSC absent + user-supply, slot map + wipe/keep, super/vbmeta,
Odin-on-Windows + heimdall #502, STOP branches, <=BOOT gates,
GUIDE42/GUIDE43 cap-42, RUNBOOK-CURRENT, HEAD 052739a/2651c07/1e2bc1a/c4c2eed/efb3602/90108f5/02b8b91/1684509/cf409d2/e49d1e3/5052183/b8c0526/a46b307/8b5323c/b87a07d/665422d/264f7b6/046a34b/cc7d3b7/5f90a4a/f84f38c/9e99e45/0a1a50d)
plus live checks: BL/AP zip stat sizes, ~/Downloads CP/CSC DXB1 scan,
STOCK-READY.md 42 lines L40+L10/L37 gates,
WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS48/STOCKREADY50 tokens.
Audit path override STOCKSESS49_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stocksess49/, flip SUPPLY-SOURCE-FOUND ->
SUPPLY-SOURCE-NOT-FOUND, validate copy -> FAIL rc1 expected, copy removed.
Exit 0=PASS 1=FAIL.
"""
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKSESS49_AUDIT"]) if os.environ.get("STOCKSESS49_AUDIT") else ROOT / "STOCKSESS49-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stocksess49"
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
    "SPEC-CURRENT", "SPEC-STALE", "STALE: 0", "052739acc5e0033be362b0cd9f55ceedf240a307", "052739a", "2651c077c5e64a976ab8f81b47167e13b2d0c94b", "2651c07", "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5", "1e2bc1a", "c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c", "c4c2eed",
    "efb36023bb45727d245b83479d39736c3a5250cd", "efb3602",
    "90108f5aabf8acbd276bb27956e3c9510a58f085", "90108f5",
    "02b8b911b30f575552769d24127ce2cc0b00c618", "02b8b91",
    "168450908fcc009dd38e9354535186e448ae90c5", "1684509",
    "cf409d2e149c0891a872f258aa3ba640863dab27", "cf409d2",
    "e49d1e39c00f724de7ab3d487144a3ec11a6e409", "e49d1e3",
    "5052183091236757247c70d546acdd4816f83e7a", "5052183",
    "b8c0526d6b57ea861315a1d973c8a16d2bd278f4", "b8c0526",
    "a46b3071d168a57264537c157d3ee805ef354f69", "a46b307",
    "8b5323cad066a27b19a7bdfde76b8de566e48cd6", "8b5323c",
    "b87a07d649c86db12d5c660d68a6fdccafe02101", "b87a07d",
    "665422da681519d4ce2d3dd39496efdf21e08213", "665422d",
    "264f7b626ea32d810e3d61b95503499060a5b7e9", "264f7b6",
    "046a34b9228f93cce79e75a876f78657bfd7aa2c", "046a34b",
    "cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502", "cc7d3b7",
    "5f90a4accbfacb0f80ce26c36d89a0763f912228", "5f90a4a",
    "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b", "feb60d1",
    "8aa079a3f3e44afeeba4351f2322b1c39e68e6ea", "8aa079a",
    "`CP-PRESENT: NO` token form as found",
    "SUPPLY-SOURCE-FOUND token form as found",
    "f84f38cf356fcb10d8dc0ec121b129b1e02f12b5", "f84f38c",
    "9e99e450a89a692f4df4c74cdd0f9071b978b7bf", "9e99e45",
    "0a1a50d0490fe816f3232a587f84af70e4927d56", "0a1a50d",
    "fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466", "fc7953c",
    "45cb09838371c3630578f654411dc52fe5c5a62e", "45cb098",
    "15b63f7062dd51c688103bc94a31935d64574298", "15b63f7",
    "284f6d29fdc953532a21600ef5806147f109bac4", "284f6d2",
    "602e99cc7348bc19f929ecffda51e51e50c3ee0b", "602e99c",
    "627871049c702d252f444767e810e6df7c1eb1ca", "6278710",
    "8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e", "8cedc7c",
    "21bbaf8a2caf9f324c745787262741a194301691", "21bbaf8",
    "36925baae5644921d928475fb7de253ab37776fd", "36925ba",
    "eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef", "eb4e9d3",
    "49b2ba07352a89f295970abaac9808fe93c69c1d", "49b2ba0",
    "43511cb63f493157bea60e95539d6c957073e8ad", "43511cb",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4", "ceb62d3",
    "80fde4b4462bc844b062c417a60634980ff70c55", "80fde4b",
    "f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2", "f5e76ef",
    "303e82028936ecff8c1f0aa0588822cfece1d4ce", "303e820",
    "6fcbe888d16a76a77953317f0918697dbc47a608", "6fcbe88",
    "a054e7cbd894af1e6326720647ec171a6dc00c55", "a054e7c",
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
        check("SUPPLY-SOURCE-FOUND" in w2t, "live WEBSTOCK2 SUPPLY-SOURCE-FOUND token")
        check(CP_NAME in w2t, "live WEBSTOCK2 exact CP token")
        zz = ROOT / "STOCKZIP1-AUDIT.md"
        zt = zz.read_text(errors="replace") if zz.exists() else ""
        check("CP-PRESENT: NO" in zt and "DL_CP_CSC_DXB1_COUNT=0" in zt, "live STOCKZIP1 CP-PRESENT: NO + DL count tokens")
        s47 = ROOT / "STOCKSESS48-AUDIT.md"
        s47t = s47.read_text(errors="replace") if s47.exists() else ""
        check("SPEC-CURRENT" in s47t and "STALE: 0" in s47t and "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5" in s47t and "1e2bc1a" in s47t, "live STOCKSESS48 SPEC-CURRENT @1e2bc1a tokens")
        check("SUPPLY-SOURCE-FOUND" in s47t and "CP-PRESENT: NO" in s47t, "live STOCKSESS48 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
        r49 = ROOT / "STOCKREADY50-AUDIT.md"
        r49t = r49.read_text(errors="replace") if r49.exists() else ""
        check("RUNBOOK-CURRENT" in r49t and "STALE: 0" in r49t and "052739acc5e0033be362b0cd9f55ceedf240a307" in r49t and "052739a" in r49t, "live STOCKREADY50 RUNBOOK-CURRENT @052739a tokens")
        check("SUPPLY-SOURCE-FOUND" in r49t and "CP-PRESENT: NO" in r49t, "live STOCKREADY50 SUPPLY-SOURCE-FOUND + CP-PRESENT: NO tokens")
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
        seed = SCRATCH / "STOCKSESS49-AUDIT-seed.md"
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
