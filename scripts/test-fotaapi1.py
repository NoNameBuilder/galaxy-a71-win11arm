#!/usr/bin/env python3
"""FOTAAPI1 harness: audit tokens + fetcher binarynature allow + live AP/CP/CSC state."""
import importlib.util, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.environ.get("FOTAAPI1_AUDIT", os.path.join(ROOT, "FOTAAPI1-AUDIT.md"))
DL = "/home/signalss/Downloads"
AP = os.path.join(DL, "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")

TOKENS = [
 "CP_VERDICT FOTA-NO-ROUTE", "CSC_VERDICT FOTA-NO-ROUTE", "STOCK_SLOTS 2/4",
 "SM-A715F", "AUT", "OXM", "A715FXXSBDXB1", "A715FOXMBDXB1",
 "https://fota-cloud-dn.binarynature.com/firmware/SM-A715F/AUT/version.xml",
 "http://fota-cloud-dn.binarynature.com/firmware/SM-A715F/AUT/version.xml",
 "https://fota-cloud-dn.binarynature.com/firmware/SM-A715F/OXM/version.xml",
 "https://fota-cloud-dn.ospserver.net/firmware/SM-A715F/AUT/version.xml",
 "http://fota-cloud-dn.ospserver.net/firmware/SM-A715F/AUT/version.xml",
 "https://fota-cloud-dn.ospserver.net/firmware/SM-A715F/OXM/version.xml",
 "403", "AccessDenied", "timed out",
 "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5",
 "_FirmwareInfo_Samfw.com.txt", "5853721210", "7367731322",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip",
 "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip",
]

def validate(path):
    errs = []
    txt = open(path, encoding="utf-8").read()
    for t in TOKENS:
        if t not in txt: errs.append(f"missing token {t!r}")
    # fetcher: compiles, binarynature allowlisted
    fpath = os.path.join(ROOT, "scripts/fetch-stock-cp-csc.py")
    src = open(fpath, encoding="utf-8").read()
    try: compile(src, fpath, "exec")
    except SyntaxError as e: errs.append(f"fetcher compile: {e}")
    if "fota-cloud-dn.binarynature.com" not in src: errs.append("fetcher lacks binarynature host")
    if '.endswith(".binarynature.com")' not in src: errs.append("fetcher lacks *.binarynature.com rule")
    spec = importlib.util.spec_from_file_location("fetch_stock", fpath)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    if "fota-cloud-dn.binarynature.com" not in mod.ALLOWLIST: errs.append("ALLOWLIST lacks binarynature")
    # live AP zip: size + namelist only
    if not os.path.exists(AP): errs.append(f"AP zip absent {AP}")
    elif os.path.getsize(AP) != 5853721210: errs.append(f"AP size {os.path.getsize(AP)} != 5853721210")
    else:
        with zipfile.ZipFile(AP) as z:
            names = z.namelist()
        for want in ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5", "_FirmwareInfo_Samfw.com.txt"):
            if want not in names: errs.append(f"AP member missing {want}")
    # live CP/CSC: verify if present, absence ok only under FOTA-NO-ROUTE
    pat = {"CP": (r"CP_A715FXXSBDXB1.*\.tar\.md5$", "CP_VERDICT FOTA-NO-ROUTE"),
           "CSC": (r"CSC_OXM_A715FOXMBDXB1.*\.tar\.md5$", "CSC_VERDICT FOTA-NO-ROUTE")}
    for f in sorted(os.listdir(DL)):
        kind = "CP" if f.startswith("CP_A715FXXSBDXB1") else "CSC" if f.startswith("CSC_OXM_A715FOXMBDXB1") else None
        if not kind: continue
        p = os.path.join(DL, f)
        if pat[kind][1] in txt: errs.append(f"{kind} zip present {f} but audit verdict is FOTA-NO-ROUTE")
        try:
            with zipfile.ZipFile(p) as z:
                if z.testzip() is not None: errs.append(f"{f} testzip bad")
                elif not any(re.search(pat[kind][0], m) for m in z.namelist()): errs.append(f"{f} no matching member")
        except Exception as e: errs.append(f"{f} zip error {e}")
    return errs

def main():
    if "--seed" in sys.argv:
        scratch = os.path.join(ROOT, "tmp/phase-fotaapi1")
        os.makedirs(scratch, exist_ok=True)
        seed = os.path.join(scratch, "seed-audit.md")
        txt = open(AUDIT, encoding="utf-8").read().replace("STOCK_SLOTS 2/4", "STOCK_SLOTS 9/9")
        open(seed, "w", encoding="utf-8").write(txt)
        try:
            errs = validate(seed)
        finally:
            os.remove(seed)
            try: os.rmdir(scratch)
            except OSError: pass
        if errs:
            print(f"SEED FAIL rc1 expected: {errs[:3]}"); return 1
        print("SEED UNEXPECTED PASS"); return 0
    errs = validate(AUDIT)
    if errs:
        print("FAIL"); [print(" -", e) for e in errs]; return 1
    print("PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
