#!/usr/bin/env python3
"""FINGERPRINTLANE57 harness: shipped CAT signer census vs regen spec (read-only).
Pins verbatim via openssl pkcs7 parse: Subject CN=Windows On Andromeda KMCI
Codesigning, Issuer CN=Windows On Andromeda Production PCA 2023, validity
Jan 15 2023..Dec 31 2039; PKCS7 head bytes + sha256 OID present in .cat.
Fuzz Random(0xF157) mutated scratch CAT copies <=2s/case, baseline verbatim.
Seed --seed flips Issuer year expectation 2023->2024 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane57/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane57"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
CAT = BASE / "QcTrEE7150.cat"
SPEC = BASE / "QCTREE-CAT-REGEN-SPEC.txt"
VERDICT = "FINGERPRINTLANE57-CAT-SIGNER-ANDROMEDA-PCA2023"
OID_SHA256 = bytes.fromhex("0609608648016503040201")

def check_live(flip=False):
    cat_b = CAT.read_bytes()
    assert cat_b[:4].hex() == "30822b18" and OID_SHA256 in cat_b
    r = subprocess.run(["openssl", "pkcs7", "-inform", "DER", "-in", str(CAT),
                        "-print_certs", "-text", "-noout"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[:200]
    exp_iss = "CN=Windows On Andromeda Production PCA 2024" if flip else "CN=Windows On Andromeda Production PCA 2023"
    assert exp_iss in r.stdout, ("seed flips Issuer year to 2024", exp_iss)
    assert "CN=Windows On Andromeda KMCI Codesigning" in r.stdout
    assert "Not Before: Jan 15 21:50:20 2023 GMT" in r.stdout and "Not After : Dec 31 23:59:59 2039 GMT" in r.stdout
    print("TASK1 CAT signer verbatim: Subject CN=Windows On Andromeda KMCI Codesigning; Issuer CN=Windows On Andromeda Production PCA 2023; validity 2023-01-15..2039-12-31")
    assert "pkcs7-signedData" not in cat_b.decode(errors="ignore")  # binary OID form, text form x0 plainly
    spec = SPEC.read_text()
    for tok in ["SIGNER CENSUS (lane57, openssl pkcs7 read-only parse of shipped .cat):",
                "Subject CN=Windows On Andromeda KMCI Codesigning",
                "Issuer CN=Windows On Andromeda Production PCA 2023",
                "value not reproduced here"]:
        assert tok in spec, tok
    print(f"TASK1 CAT spec signer section verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK1 plainly: signer identity is original-chain evidence only; regen needs production KMCI chain accepted by target policy (Windows host)")
    print("TASK2 FUZZ rng=random.Random(0xF157) mutated scratch CAT copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.cat").write_bytes(cat_b)
    def cnt(bb): return bb.count(OID_SHA256), bb.count(b"Windows On Andromeda")
    assert cnt(cat_b) == (12, 4), cnt(cat_b)
    print("  BASELINE verbatim CAT sha256-OID x12 Andromeda-name x4")
    rng = random.Random(0xF157); cases = []
    for i in range(6): cases.append((f"trunc{i}", cat_b[:rng.randrange(512, len(cat_b))]))
    for i in range(6):
        mm = bytearray(cat_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.cat"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 16 and c[1] <= 8, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} oid->{c[0]} andromeda->{c[1]} (base(12,4)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: Issuer year expectation 2023->2024\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
