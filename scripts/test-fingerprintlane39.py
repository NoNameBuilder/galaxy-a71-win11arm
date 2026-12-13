#!/usr/bin/env python3
"""FINGERPRINTLANE39 harness: shipped MBN ELF header census x5 (read-only).
Pins verbatim per file: ELF magic, class/data/ver, type ET_DYN=3, machine
(ARM 0x28 x4 / AArch64 0xb7 rtic only), entry 0, phoff 52/64, phnum 8 all.
Sizes pinned. No edit (binaries evidence). Fuzz Random(0xF139) mutated
scratch mbn-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips fingerpr machine expectation 0x28->0xb7 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane39/ only, removed all modes. No compiling."""
import pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane39"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE39-MBN-ELF-HEADERS-X5-VERBATIM"
EXP = {"fingerpr.mbn": (5364384, 1, 0x28, 52), "rtic.mbn": (304543, 2, 0xB7, 64),
       "hdcp1.mbn": (45124, 1, 0x28, 52), "hdcp2p2.mbn": (115462, 1, 0x28, 52), "hdcpsrm.mbn": (36610, 1, 0x28, 52)}

def hdr(b):
    cls = b[4]
    if cls == 1:
        return cls, struct.unpack_from("<H", b, 18)[0], struct.unpack_from("<H", b, 16)[0], struct.unpack_from("<I", b, 24)[0], struct.unpack_from("<I", b, 28)[0], struct.unpack_from("<H", b, 44)[0]
    return cls, struct.unpack_from("<H", b, 18)[0], struct.unpack_from("<H", b, 16)[0], struct.unpack_from("<Q", b, 24)[0], struct.unpack_from("<Q", b, 32)[0], struct.unpack_from("<H", b, 56)[0]

def check_live(flip=False):
    for name, (size, cls, mach, phoff) in EXP.items():
        b = (BASE/name).read_bytes()
        assert b[:4] == b"\x7fELF" and b[5] == 1 and b[6] == 1 and len(b) == size, name
        c, m, t, e, po, pn = hdr(b)
        exp_m = 0xB7 if (flip and name == "fingerpr.mbn") else mach
        assert (c, m, t, e, po, pn) == (cls, exp_m, 3, 0, phoff, 8), (name, (c, m, t, e, po, pn), "seed flips fingerpr machine to 0xb7")
        print(f"TASK1 {name} verbatim size={size} class={cls} mach={hex(m)} ET_DYN entry0 phoff={po} phnum=8")
    print("TASK1 census plainly: rtic.mbn sole ELF64/AArch64; fingerpr+hdcp x4 ELF32/ARM; all ET_DYN phnum8 entry0")
    print("TASK2 FUZZ rng=random.Random(0xF139) mutated scratch fingerpr.mbn-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    fb = (BASE/"fingerpr.mbn").read_bytes()
    def cnt(bb): return bb[:4] == b"\x7fELF" and bb[4] == 1
    assert cnt(fb)
    print("  BASELINE verbatim fingerpr.mbn ELF32 header ok")
    rng = random.Random(0xF139); cases = []
    for i in range(6): cases.append((f"trunc{i}", fb[:rng.randrange(65536, len(fb))]))
    for i in range(6):
        mm = bytearray(fb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        ok = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0, f"fuzz {nm} time"
        print(f"  FUZZ {nm} len={len(data)} elf32hdr={ok} (base True) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: fingerpr machine expectation 0x28->0xb7\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
