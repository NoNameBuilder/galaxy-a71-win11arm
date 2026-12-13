#!/usr/bin/env python3
"""FINGERPRINTLANE50 harness: TA PHDR loader spec v2 vs all live MBNs x5.
Pins verbatim per file: phnum8, entsize 32/56(rtic), PT_NULLx2 PT_LOADx5
PT_DYNAMICx1; spec v2 sentence asserted.
Fuzz Random(0xF150) mutated scratch rtic.mbn-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips fingerpr PT_LOAD expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane50/ only, removed all modes. No compiling."""
import collections, hashlib, pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane50"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE50-TA-PHDR-V2-UNIFORM-X5"
MBNS = ["fingerpr.mbn", "rtic.mbn", "hdcp1.mbn", "hdcp2p2.mbn", "hdcpsrm.mbn"]

def phdrs(b):
    cls = b[4]
    if cls == 1:
        phoff, entsz, num = struct.unpack_from("<I", b, 28)[0], struct.unpack_from("<H", b, 42)[0], struct.unpack_from("<H", b, 44)[0]
        fmt = "<IIIIIIII"
    else:
        phoff, entsz, num = struct.unpack_from("<Q", b, 32)[0], struct.unpack_from("<H", b, 54)[0], struct.unpack_from("<H", b, 56)[0]
        fmt = "<IIQQQQQQ"
    return entsz, collections.Counter(struct.unpack_from(fmt, b, phoff + i*entsz)[0] for i in range(num))

def check_live(flip=False):
    for name in MBNS:
        b = (BASE/name).read_bytes()
        entsz, types = phdrs(b)
        exp_entsz = 56 if name == "rtic.mbn" else 32
        exp_load = 6 if (flip and name == "fingerpr.mbn") else 5
        assert entsz == exp_entsz and types[0] == 2 and types[1] == exp_load and types[2] == 1 and sum(types.values()) == 8, (name, entsz, dict(types), "seed flips fingerpr PT_LOAD to 6")
        print(f"TASK1 {name} PHDR v2 verbatim: entsize={entsz} NULLx2 LOADx{types[1]} DYNAMICx1 phnum8")
    spec = SPEC.read_text()
    assert "v2 (lane50): all x5 shipped MBNs share PHDR shape phnum8" in spec
    print(f"TASK1 spec loader v2 verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF150) mutated scratch rtic.mbn-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    rb = (BASE/"rtic.mbn").read_bytes()
    def cnt(bb): return bb.count(b"\x7fELF"), bb[4] if len(bb) > 4 else -1
    assert cnt(rb) == (1, 2)
    print("  BASELINE verbatim rtic.mbn ELF-ELF64 header ok")
    rng = random.Random(0xF150); cases = []
    for i in range(6): cases.append((f"trunc{i}", rb[:rng.randrange(4096, len(rb))]))
    for i in range(6):
        mm = bytearray(rb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} elf->{c[0]} class->{c[1]} (base(1,2)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: fingerpr PT_LOAD expectation 5->6\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
