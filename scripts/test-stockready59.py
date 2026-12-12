#!/usr/bin/env python3
"""STOCKREADY59 harness: static re-validation of STOCK-READY.md. Stdlib only."""
import hashlib, os, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-stockready59"
AUDIT_DEFAULT = ROOT / "STOCKREADY59-AUDIT.md"
STOCK = ROOT / "STOCK-READY.md"
SHA = "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"
BL = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"

AUDIT_TOKENS = [
    "RUNBOOK-CURRENT", "STALE: 0", "SPEC-CURRENT",
    "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)",
    "SUPPLY-SOURCE-FOUND", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND",
    "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "SLOT-ORDER-PROVEN assignment map, WEBSTOCK1", "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
    "BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot",
    "CSC erases the phone, HOME_CSC keeps your data", "No temporal slot order asserted",
    "Odin fact (Windows only",
    "BL-PRESENT: YES", "AP-PRESENT: YES", "CP-PRESENT: NO", "CSC-PRESENT: NO",
    "HOME_CSC-PRESENT: NO", "slot readiness 2/4",
    "DL_CP_CSC_DXB1_COUNT=0", "DL_CP_CSC_ANY_COUNT=0",
    "Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP",
    "Gate: decompressed stock boot.img size must be \u2264 BOOT size else STOP",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall flash --BOOT out/stock-boot-DXB1.img",
    "42 lines", SHA,
    "48c32e66559a0783056b7e75e84bec406b473792", "48c32e6",
    "7564aa7ec437ca04f751583c3fcf84a77c224c98", "7564aa7",
    "2dd786ee093cd00cbae83662243f9d1343ab0442", "2dd786e",
    "62d86e9520239bfe2eca67df3c2bf5b4b7cf298c", "62d86e9",
    "e3a889c3ea8739e3022764b65fe7e9b6d64bb15f", "e3a889c",
    "675777aca4a5e95bbbb20a860ea43317ce3c2fcd", "675777a",
    "084b8602c93b7afb3c05d294901737e15c15b150", "084b860",
    "b05a20147283bc93b26ea093abdf3135f4655439", "b05a201",
    "23b1aab30056216d645b9d2b0308b74334e4c622", "23b1aab",
    "897e79cd00d160359fec77611728cadb8a8714a5", "897e79c",
    "451ba728982b6820e2fc14e4eb093ed23d8ac89c", "451ba72",
    BL, AP, "50958440", "5853721210",
    "tmp/phase-stockready59", "logs/phase-stockready59-*.log",
]

def check(cond, fails, msg):
    if not cond:
        fails.append(msg)

def validate(audit_path):
    fails = []
    try:
        audit = pathlib.Path(audit_path).read_text(encoding="utf-8", errors="ignore")
    except OSError as e:
        return [f"audit unreadable: {e}"]
    for t in AUDIT_TOKENS:
        check(t in audit, fails, f"audit missing token: {t!r}")
    try:
        raw = STOCK.read_bytes()
        text = raw.decode("utf-8", errors="ignore")
        lines = text.splitlines()
    except OSError as e:
        return fails + [f"STOCK-READY unreadable: {e}"]
    check(len(lines) == 42, fails, f"STOCK-READY lines={len(lines)} != 42")
    check(hashlib.sha256(raw).hexdigest() == SHA, fails, "STOCK-READY sha256 mismatch")
    l40 = lines[39] if len(lines) >= 40 else ""
    for t in ["Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)",
              "SLOT-ORDER-PROVEN assignment map, WEBSTOCK1",
              "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
              "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
              "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
              "BL-PRESENT: YES", "AP-PRESENT: YES", "CP-PRESENT: NO", "CSC-PRESENT: NO",
              "HOME_CSC-PRESENT: NO", "slot readiness 2/4",
              "BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot",
              "CSC erases the phone, HOME_CSC keeps your data", "No temporal slot order asserted"]:
        check(t in l40, fails, f"L40 missing: {t!r}")
    check("\u2264 BOOT" in lines[9], fails, "L10 <= BOOT gate missing")
    check("\u2264 BOOT" in lines[36], fails, "L37 <= BOOT gate missing")
    live = {
        "WEBSTOCK1-AUDIT.md": ["WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"],
        "WEBSTOCK2-AUDIT.md": ["WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"],
        "STOCKZIP1-AUDIT.md": ["DL_CP_CSC_DXB1_COUNT=0", "CP-PRESENT: NO"],
        "STOCKREADY58-AUDIT.md": ["RUNBOOK-CURRENT", "STALE: 0"],
        "STOCKSESS57-AUDIT.md": ["SPEC-CURRENT", "STALE: 0"],
        "PHONEREADY56-AUDIT.md": ["RUNBOOK-CURRENT"],
    }
    for name, toks in live.items():
        p = ROOT / name
        t = p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""
        for tok in toks:
            check(tok in t, fails, f"{name} missing: {tok!r}")
    dl = pathlib.Path.home() / "Downloads"
    try:
        names = os.listdir(dl)
    except OSError as e:
        fails.append(f"Downloads unreadable: {e}")
        names = []
    cp_csc = [n for n in names if n.startswith(("CP_", "CSC_", "HOME_CSC"))]
    dxb1 = [n for n in cp_csc if "A715FXXSBDXB1" in n or "DXB1" in n]
    check(len(dxb1) == 0, fails, f"DL_CP_CSC_DXB1_COUNT={len(dxb1)} != 0")
    check(len(cp_csc) == 0, fails, f"DL_CP_CSC_ANY_COUNT={len(cp_csc)} != 0")
    for name, size in [(BL, 50958440), (AP, 5853721210)]:
        p = dl / name
        check(p.exists() and p.stat().st_size == size, fails, f"Downloads stat {name} != {size}")
    return fails

def main():
    if "--seed" in sys.argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        copy = SCRATCH / "seed-audit.md"
        src = pathlib.Path(os.environ.get("STOCKREADY59_AUDIT", str(AUDIT_DEFAULT)))
        text = src.read_text(encoding="utf-8", errors="ignore")
        flipped = text.replace("SUPPLY-SOURCE-FOUND", "SUPPLY-SOURCE-NOT-FOUND")
        check(flipped != text, [], "seed flip no-op")
        copy.write_text(flipped, encoding="utf-8")
        fails = validate(copy)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        if fails:
            print(f"SEED FAIL rc1 expected: {len(fails)} failure(s); first: {fails[0]}")
            return 1
        print("SEED UNEXPECTED PASS")
        return 1
    audit = os.environ.get("STOCKREADY59_AUDIT", str(AUDIT_DEFAULT))
    fails = validate(audit)
    if fails:
        print("FAIL")
        for f in fails:
            print(f" - {f}")
        return 1
    print("PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
