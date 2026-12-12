#!/usr/bin/env python3
"""GPU14LOADIMG1 harness: live re-scan qcdxkm7150.sys asserts GPU14LOADIMG1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu14loadimg1/ self-cleaned (all paths).
Seed: --seed flips DXKM sha prefix 02b3e5ab in a tmp copy of GPU14LOADIMG1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU14LOADIMG1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpu14loadimg1"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SC = 0x2a3ec8
FAILURES = []

def offs(data, tok):
    out, i = [], data.find(tok)
    while i != -1:
        out.append(i); i = data.find(tok, i + 1)
    return out

def cioffs(data, s):
    return [m.start() for m in re.finditer(re.escape(s.encode()), data, flags=re.I)]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPU14LOADIMG-NO-IMAGE-TOKENS", SHA, "2875504", "0x2a3ec8", "0x2a3ed8",
            "LoadAndReset", "TZ_AUTH", "ECDSA", "0x2ad4a0", "0x95d8", "38360",
            "0x2a3cd0", "PILActivation", "0x2a3cc0", "PILRegistration", "0x9376", "37750"]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU14LOADIMG1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = DXKM.read_bytes() if DXKM.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SHA,
              "DXKM size=2875504 sha256 MATCH 02b3e5ab...")

        exact = {
            "LoadImage": [], "AuthenticateImage": [], "VerifyImage": [], "SecureImage": [],
            "LoadAndReset": [0x2ad1e9, 0x2ad219, 0x2ad270, 0x2ad2b8, 0x2adef4, 0x2adf2c],
            "TZ_AUTH": [0x2ad248, 0x2ad290], "ECDSA": [],
            "certificate": [], "sign": [],
        }
        for tok, exp in exact.items():
            check(offs(data, tok.encode()) == exp and data.count(tok.encode("utf-16le")) == 0,
                  f"token {tok} exact x{len(exp)} offsets={[hex(x) for x in exp]} U x0")
        check(cioffs(data, "certificate") == [0x2bc144, 0x2bd2b1],
              "certificate ci x2 Certificate @0x2bc144,0x2bd2b1 (exact x0)")
        check(cioffs(data, "sign") == [0x1b53c4, 0x2a9fd4, 0x2b9fd6, 0x2baccc, 0x2bb0dc, 0x2bb131, 0x2bb207, 0x2bb4a1],
              "sign ci x8 Sign offsets (exact x0)")
        for tok in ["LoadImage", "AuthenticateImage", "VerifyImage", "SecureImage", "ECDSA"]:
            check(cioffs(data, tok) == [], f"{tok} ci x0")
        first_class = [o for t in ["LoadImage", "AuthenticateImage", "VerifyImage"] for o in offs(data, t.encode())]
        check(first_class == [], "LoadImage-class first-hit: none (no +-128B window)")

        check(offs(data, b"SecureUcodeLoad") == [SC] and offs(data, b"SecureUcodeAuthenticate") == [0x2a3ed8],
              "control SecureUcodeLoad x1 @0x2a3ec8 Authenticate x1 @0x2a3ed8")
        check(offs(data, b"LOAD_IMAGE") == [0x2ad4ad, 0x2ad57b, 0x2ad5b3, 0x2ad5fa, 0x2ad632]
              and offs(data, b"AUTH_IMAGE_AND_RESET") == [0x2ad24b, 0x2ad293],
              "underscore LOAD_IMAGE x5 AUTH_IMAGE_AND_RESET x2 (not LoadImage-class)")

        win = data[SC-512:SC+512]
        for tok in [b"IOCTL_PIL", b"PIL_TZ", b"IOCTL_PIL_TZ_LOAD_IMAGE",
                    b"IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET", b"IOCTL", b"LOAD_IMAGE", b"AUTH_IMAGE"]:
            check(win.count(tok) == 0, f"window[0x2a3cc8,0x2a40c8) {tok.decode()} x0")
        check(offs(win, b"PIL") == [0x2a3cd0 - (SC-512)] and data[0x2a3cd0:0x2a3cd0+3] == b"PIL" and data.find(b"PILActivation") == 0x2a3cd0,
              "window PIL x1 @0x2a3cd0 PILActivation")
        check(data.find(b"PILRegistration") == 0x2a3cc0 and 0x2a3cc0 == (SC-512) - 8,
              "edge PILRegistration @0x2a3cc0 = 8B before window start")

        check(offs(data, b"IOCTL_PIL") == [0x2ad23e, 0x2ad286, 0x2ad4a0, 0x2ad56e, 0x2ad5a6, 0x2ad5ee, 0x2ad626]
              and offs(data, b"IOCTL_PIL_TZ_LOAD_IMAGE") == [0x2ad4a0, 0x2ad56e, 0x2ad5a6]
              and offs(data, b"PIL_TZ") == [0x2ad244, 0x2ad28c, 0x2ad4a6, 0x2ad574, 0x2ad5ac],
              "whole-file IOCTL_PIL x7 / LOAD_IMAGE-token x3 / PIL_TZ x5")
        check(0x2ad4a0 - SC == 0x95d8 == 38360 and 0x2ad4a6 - SC == 0x95de
              and 0x2ad568 - SC == 0x96a0 and 0x2ad23e - SC == 0x9376 == 37750
              and data.find(b"IOCTL_PIL_TZ_LOAD_IMAGE") == 0x2ad4a0 and data.find(b"PIL_TZ_LOAD_IMAGE") == 0x2ad4a6,
              "distances: 0x2ad4a0-SC=0x95d8(38360) 0x2ad4a6=0x95de 0x2ad568=0x96a0 0x2ad23e=0x9376(37750)")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU14LOADIMG1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
