#!/usr/bin/env python3
"""FINGERPRINTLANE45 harness: ET713 spec TA LOADER EXPECTATIONS vs live MBN/INF.
Pins fingerpr.mbn ELF (class1 data1 ver1 type3 mach0x28 entry0 phoff52
phnum8 size5364384) + INF Biometric AppName/FileName/SecureApp/LoadApp/Enabled
verbatim; spec section asserted. Loader behavior TZ-side plainly stated.
Fuzz Random(0xF145) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips phnum expectation 8->9 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane45/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane45"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE45-TA-LOADER-EXPECTATIONS-VERBATIM"

def check_live(flip=False):
    b = (BASE/"fingerpr.mbn").read_bytes()
    assert b[:4] == b"\x7fELF" and len(b) == 5364384
    cls, typ, mach, entry, phoff, phnum = b[4], struct.unpack_from("<H", b, 16)[0], struct.unpack_from("<H", b, 18)[0], struct.unpack_from("<I", b, 24)[0], struct.unpack_from("<I", b, 28)[0], struct.unpack_from("<H", b, 44)[0]
    exp_ph = 9 if flip else 8
    assert (cls, b[5], b[6], typ, mach, entry, phoff, phnum) == (1, 1, 1, 3, 0x28, 0, 52, exp_ph), ((cls, typ, mach, entry, phoff, phnum), "seed flips phnum to 9")
    print("TASK1 fingerpr.mbn ELF verbatim: class1 LE ver1 ET_DYN mach0x28 entry0 phoff52 phnum8 size5364384")
    inf = (BASE/"QcTrEE7150.inf").read_bytes().decode("utf-16")
    for tok in ['%BiometricService.RegKey%, Enabled,        %REG_DWORD%,    1',
                '%BiometricService.RegKey%, SecureApp,      %REG_DWORD%,    1',
                '%BiometricService.RegKey%, LoadApp,        %REG_DWORD%,    1',
                '%BiometricService.RegKey%, AppName,,                       "fingerpr"',
                '%BiometricService.RegKey%, FileName,,                      "fingerpr.mbn"']:
        assert tok in inf, tok
    print("TASK1 INF Biometric loader keys verbatim: Enabled1 SecureApp1 LoadApp1 AppName fingerpr FileName fingerpr.mbn")
    spec = SPEC.read_text()
    for tok in ["TA LOADER EXPECTATIONS (fingerpr.mbn; lane39/45 census, proposal text)",
                "phoff 52, phnum 8", "sha256 in QCTREE-CAT-REGEN-SPEC.txt", "entry-point/segment relocation is TZ-side"]:
        assert tok in spec, tok
    print(f"TASK1 spec loader section verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF145) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    spec_b = SPEC.read_bytes(); (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("TA LOADER EXPECTATIONS"), txt.count("phnum 8")
    assert cnt(spec) == (1, 1), cnt(spec)
    print("  BASELINE verbatim spec loader-section x1 phnum8 x1")
    rng = random.Random(0xF145); cases = []
    for i in range(6): cases.append((f"trunc{i}", spec_b[:rng.randrange(300, len(spec_b))]))
    for i in range(6):
        mm = bytearray(spec_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes().decode(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} loader->{c[0]} phnum8->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: phnum expectation 8->9\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
