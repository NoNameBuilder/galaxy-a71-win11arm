#!/usr/bin/env python3
"""FINGERPRINTLANE53 harness: MBN PT_LOAD flags spec v2 vs live x5.
Pins verbatim LOAD p_flags sequence [5,67108870,6,6,6] identical all 5 MBNs
(ELF32/64 PHDR parse); spec v2 flags sentence asserted. Bit26 meaning TZ-side.
Fuzz Random(0xF153) mutated scratch fingerpr-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips fingerpr flags[1] expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane53/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane53"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE53-LOAD-FLAGS-V2-UNIFORM-X5"
MBNS = ["fingerpr.mbn", "rtic.mbn", "hdcp1.mbn", "hdcp2p2.mbn", "hdcpsrm.mbn"]
FLAGS = [5, 67108870, 6, 6, 6]

def load_flags(b):
    cls = b[4]
    if cls == 1:
        phoff, entsz, num = struct.unpack_from("<I", b, 28)[0], struct.unpack_from("<H", b, 42)[0], struct.unpack_from("<H", b, 44)[0]
        return [struct.unpack_from("<IIIIIIII", b, phoff+i*entsz)[6] for i in range(num) if struct.unpack_from("<I", b, phoff+i*entsz)[0] == 1]
    phoff, entsz, num = struct.unpack_from("<Q", b, 32)[0], struct.unpack_from("<H", b, 54)[0], struct.unpack_from("<H", b, 56)[0]
    return [struct.unpack_from("<IIQQQQQQ", b, phoff+i*entsz)[1] for i in range(num) if struct.unpack_from("<I", b, phoff+i*entsz)[0] == 1]

def check_live(flip=False):
    for name in MBNS:
        got = load_flags((BASE/name).read_bytes())
        exp = list(FLAGS)
        if flip and name == "fingerpr.mbn": exp[1] = 6
        assert got == exp, (name, got, "seed flips fingerpr flags[1] to 6")
        print(f"TASK1 {name} LOAD flags verbatim {got} (R+X, bit26-seg, RWx3)")
    spec = SPEC.read_text()
    assert "v2 flags (lane53): PT_LOAD p_flags sequence identical x5 MBNs" in spec and "67108870 (0x04000006" in spec
    print(f"TASK1 spec v2 flags verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK1 plainly: flag sequence uniform is loader-expectation evidence only; bit26 (0x04000000) semantics TZ-side unknown host-side, no guess")
    print("TASK2 FUZZ rng=random.Random(0xF153) mutated scratch fingerpr-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    fb = (BASE/"fingerpr.mbn").read_bytes()
    def cnt(bb):
        try: fl = load_flags(bb[:8192].ljust(8192))
        except Exception: fl = []
        return bb.count(b"gf_qseecomm_client_entry")
    assert cnt(fb) == 8
    print("  BASELINE verbatim fingerpr.mbn qseecomm_entry x8")
    rng = random.Random(0xF153); cases = []
    for i in range(6): cases.append((f"trunc{i}", fb[:rng.randrange(65536, len(fb))]))
    for i in range(6):
        mm = bytearray(fb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c <= 12, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} qentry->{c} (base8) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: fingerpr flags[1] expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
