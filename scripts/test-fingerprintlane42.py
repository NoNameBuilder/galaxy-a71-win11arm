#!/usr/bin/env python3
"""FINGERPRINTLANE42 harness: QcTrEE7150.sys PE header/sections census (read-only).
Pins verbatim: PEoff 0xf0, machine 0xaa64 ARM64, 10 sections in order
TREE_ASM,TREE_CAC,.text,.rdata,.data,.pdata,PAGE,INIT,.rsrc,.reloc (with
vaddrs), TimeDateStamp 1750649340 (2025-06-23 UTC), DLL-like strings
HAL.dll x1 + WDFLDR.SYS x1 only (ascii runs <60).
Fuzz Random(0xF142) mutated scratch SYS-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips section count expectation 10->11 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane42/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane42"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
VERDICT = "FINGERPRINTLANE42-PE-SECTIONS10-AARCH64"
SECS = ["TREE_ASM", "TREE_CAC", ".text", ".rdata", ".data", ".pdata", "PAGE", "INIT", ".rsrc", ".reloc"]
VADDR = [0x1000, 0x2000, 0x3000, 0x29000, 0x2B000, 0x2D000, 0x2E000, 0x2F000, 0x30000, 0x31000]

def check_live(flip=False):
    b = SYS.read_bytes()
    pe = struct.unpack_from("<I", b, 0x3C)[0]
    assert pe == 0xF0 and b[pe:pe+4] == b"PE\x00\x00"
    mach = struct.unpack_from("<H", b, pe+4)[0]; nsec = struct.unpack_from("<H", b, pe+6)[0]
    ts = struct.unpack_from("<I", b, pe+8)[0]; optsz = struct.unpack_from("<H", b, pe+20)[0]
    exp_n = 11 if flip else 10
    assert mach == 0xAA64 and nsec == exp_n and ts == 1750649340, (hex(mach), nsec, ts, "seed flips section count to 11")
    soff = pe + 24 + optsz; names = []; vas = []
    for i in range(nsec if not flip else 10):
        o = soff + i*40
        names.append(b[o:o+8].rstrip(b"\x00").decode()); vas.append(struct.unpack_from("<I", b, o+12)[0])
    assert names == SECS and vas == VADDR, (names, vas)
    print(f"TASK1 PE verbatim: off0xf0 mach0xaa64 sections x10 {SECS} vaddrs {[hex(v) for v in VADDR]} timestamp1750649340")
    R = [m.group().decode() for m in re.finditer(rb"[ -~]{4,}", b)]
    dlls = sorted(set(s for s in R if ".dll" in s.lower() and len(s) < 60))
    syss = sorted(set(s for s in R if ".sys" in s.lower() and len(s) < 60))
    assert dlls == ["HAL.dll"] and syss == ["WDFLDR.SYS"], (dlls, syss)
    print("TASK1 DLL-like ascii strings verbatim: HAL.dll x1-set, WDFLDR.SYS x1-set (runs<60) plainly")
    print("TASK2 FUZZ rng=random.Random(0xF142) mutated scratch SYS-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb): return bb.count(b"TREE_ASM"), bb.count(b"HAL.dll")
    assert cnt(b) == (2, 1), cnt(b)
    print("  BASELINE verbatim SYS TREE_ASM x2 HAL.dll x1")
    rng = random.Random(0xF142); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(65536, len(b))]))
    for i in range(6):
        mm = bytearray(b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts2 = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts2
        assert el < 2.0 and c[0] <= 3 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} asm->{c[0]} hal->{c[1]} (base(2,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: section count expectation 10->11\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
