#!/usr/bin/env python3
"""FINGERPRINTLANE47 harness: fingerpr.mbn PHDRs + service-name tokens vs spec.
Pins verbatim ELF32 PHDR x8 (type/off/va/filesz per index in code), shoff0
shnum0, tokens gf_qseecomm_client_entry x8 / goodix x4 / gf_ substring x4003 /
fingerpr substring x14; spec TA ELF SEGMENTS section asserted.
Fuzz Random(0xF147) mutated scratch mbn-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips PT_LOAD count expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane47/ only, removed all modes. No compiling."""
import collections, hashlib, pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane47"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE47-TA-PHDR8-SERVICE-NAME-VERBATIM"
PHDR = [(0, 0x0, 0x0, 0x134), (0, 0x1000, 0x51F000, 0x1B28), (1, 0x3000, 0x0, 0x207674),
        (1, 0x20A674, 0x208000, 0x92), (1, 0x20A710, 0x209000, 0x2F4160), (1, 0x4FE870, 0x4FE000, 0x218),
        (2, 0x4FEA88, 0x4FF000, 0xA8), (1, 0x4FEA88, 0x4FF000, 0x1F018)]

def check_live(flip=False):
    b = (BASE/"fingerpr.mbn").read_bytes()
    phoff, phentsize, phnum = struct.unpack_from("<I", b, 28)[0], struct.unpack_from("<H", b, 42)[0], struct.unpack_from("<H", b, 44)[0]
    assert (phoff, phentsize, phnum) == (52, 32, 8)
    got = []
    for i in range(phnum):
        typ, off, va, _pa, fsz, _msz, _fl, _al = struct.unpack_from("<IIIIIIII", b, phoff + i*phentsize)
        got.append((typ, off, va, fsz))
    assert got == PHDR, got
    types = collections.Counter(t for t, *_ in got)
    exp_load = 6 if flip else 5
    assert types[1] == exp_load and types[0] == 2 and types[2] == 1, (types, "seed flips PT_LOAD count to 6")
    shoff, shnum = struct.unpack_from("<I", b, 32)[0], struct.unpack_from("<H", b, 48)[0]
    assert shoff == 0 and shnum == 0
    print(f"TASK1 PHDR verbatim x8 types NULLx2 LOADx5 DYNAMICx1; idx2 off0x3000 va0x0 fsz0x207674; shoff0 shnum0 plainly")
    assert b.count(b"gf_qseecomm_client_entry") == 8
    assert b.lower().count(b"goodix") == 4 and b.lower().count(b"gf_") == 4003 and b.lower().count(b"fingerpr") == 14
    print("TASK1 service-name tokens verbatim: gf_qseecomm_client_entry x8, goodix x4, gf_ x4003, fingerpr-substring x14")
    spec = SPEC.read_text()
    for tok in ["TA ELF SEGMENTS + SERVICE NAME (lane47 census)", "PT_LOAD x5", "section headers x0", "gf_qseecomm_client_entry"]:
        assert tok in spec, tok
    print(f"TASK1 spec section verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF147) mutated scratch fingerpr.mbn-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb): return bb.count(b"gf_qseecomm_client_entry"), bb.lower().count(b"gf_")
    assert cnt(b) == (8, 4003), cnt(b)
    print("  BASELINE verbatim fingerpr.mbn qseecomm_entry x8 gf_ x4003")
    rng = random.Random(0xF147); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(65536, len(b))]))
    for i in range(6):
        mm = bytearray(b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 12 and c[1] <= 4500, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} qentry->{c[0]} gf_-> {c[1]} (base(8,4003)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: PT_LOAD count expectation 5->6\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
