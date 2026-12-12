#!/usr/bin/env python3
"""STOCKDL1 harness: audit tokens + fetcher live check + any present
CP/CSC zip re-verified live (zip testzip + sha256 vs audit token).
Absent CP/CSC accepted ONLY if audit verdict is FETCH-FAILED.
Seed: flip BL sha256 token in a tmp copy -> FAIL rc1 expected."""
import hashlib, os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STOCKDL1-AUDIT.md")
FETCHER = os.path.join(ROOT, "scripts", "fetch-stock-cp-csc.py")
DOWNLOADS = "/home/signalss/Downloads"
SCRATCH = os.path.join(ROOT, "tmp", "phase-stockdl1")
BL_SHA = "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
AP_SHA = "e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00"
CP_NAME = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
CSC_NAME = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
TOKENS = ["CP_VERDICT FETCH-FAILED", "CSC_VERDICT FETCH-FAILED",
 "STOCK_SLOTS 2/4", "scripts/fetch-stock-cp-csc.py", CP_NAME, CSC_NAME,
 f"BL_SHA256 {BL_SHA}", f"AP_SHA256 {AP_SHA}",
 "blob.samfw.com", "fota-cloud-dn.ospserver.net", "samfw.com",
 "sammobile.com", "samfrew.com", "A715FXXSBDXB1/A715FOXMBDXB1/A715FXXSBDXB1",
 "Kies2.0_FUS", "FETCH-FAILED URLError", "testzip"]
FETCHER_TOKENS = ["blob.samfw.com", "samfw.com",
 "fota-cloud-dn.ospserver.net", "www.sammobile.com", "samfrew.com",
 "600 * 1024 * 1024", "FETCH-FAILED", "PRESENT-VERIFIED", "testzip",
 "ALLOWLIST"]


def sha256_of(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_audit(path, text=None):
    if text is None:
        text = open(path, encoding="utf-8", errors="replace").read()
    return [t for t in TOKENS if t not in text], text


def live_fails(text):
    fails = []
    if not os.path.exists(FETCHER):
        fails.append("fetcher missing")
    else:
        ft = open(FETCHER, encoding="utf-8", errors="replace").read()
        fails += [f"fetcher token {t!r}" for t in FETCHER_TOKENS
                  if t not in ft]
    for label, name in (("CP", CP_NAME), ("CSC", CSC_NAME)):
        p = os.path.join(DOWNLOADS, name)
        if os.path.exists(p):
            m = re.search(rf"{label}_SHA256 ([0-9a-f]{{64}})", text)
            if not m:
                fails.append(f"{label} zip present but no {label}_SHA256 "
                             "token in audit")
                continue
            if sha256_of(p) != m.group(1):
                fails.append(f"{label} sha256 mismatch vs audit")
            try:
                with zipfile.ZipFile(p) as z:
                    if z.testzip() is not None:
                        fails.append(f"{label} testzip bad member")
            except Exception as e:
                fails.append(f"{label} zip error: {e}")
        elif f"{label}_VERDICT FETCH-FAILED" not in text:
            fails.append(f"{label} zip absent but audit verdict is not "
                         "FETCH-FAILED")
    return fails


def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read()
        text = text.replace(BL_SHA, "0" * 64)
        open(seed, "w", encoding="utf-8").write(text)
        fails, _ = check_audit(seed)
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails, text = check_audit(AUDIT)
    fails += live_fails(text)
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS CP_VERDICT FETCH-FAILED CSC_VERDICT FETCH-FAILED "
          "STOCK_SLOTS 2/4 fetcher-ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
