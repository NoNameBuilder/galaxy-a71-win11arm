#!/usr/bin/env python3
"""FINGERPRINTLANE56 harness: SYS VERSIONINFO/export-dir census vs INF DriverVer.
Pins verbatim: export RVA0 size0, resource RVA0x30000 size1032; VS_VERSIONINFO
x8 keys (Company..ProductVersion values in code), InternalName/OriginalFilename
QcTrEE8180.sys, FileVersion 1.0.2160.0000 == INF DriverVer; spec section asserted.
Fuzz Random(0xF156) mutated scratch SYS-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips InternalName expectation to 7150 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane56/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane56"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE56-SYS-VERSIONINFO-8180STEM-VER2160"
VALS = {"CompanyName\x00\x00Qualcomm Technologies, Inc.": 1,
        "FileDescription\x00\x00Qualcomm Trusted Execution Environment": 1,
        "FileVersion\x00\x001.0.2160.0000": 1}

def check_live(flip=False):
    b = (BASE/"QcTrEE7150.sys").read_bytes()
    pe = struct.unpack_from("<I", b, 0x3C)[0]
    exp_rva, exp_sz = struct.unpack_from("<II", b, pe+24+112)
    res_rva, res_sz = struct.unpack_from("<II", b, pe+24+112+16)
    assert (exp_rva, exp_sz) == (0, 0) and (res_rva, res_sz) == (0x30000, 1032), (exp_rva, exp_sz, hex(res_rva), res_sz)
    u = b.decode("utf-16le", errors="ignore")
    for k, v in VALS.items(): assert k in u, k
    exp_name = "QcTrEE7150.sys" if flip else "QcTrEE8180.sys"
    assert f"InternalName\x00{exp_name}" in u, ("seed flips InternalName to 7150 stem", exp_name)
    assert "OriginalFilename\x00QcTrEE8180.sys" in u and "ProductName\x00\x00Qualcomm Snapdragon" in u
    assert "ProductVersion\x001.0.2160.0000" in u
    print("TASK1 SYS VERSIONINFO verbatim: export empty, .rsrc 0x30000/1032, Company Qualcomm, FileDesc Trusted Execution Environment, FileVersion/ProductVersion 1.0.2160.0000, Internal/Original QcTrEE8180.sys")
    inf = (BASE/"QcTrEE7150.inf").read_bytes().decode("utf-16")
    assert "DriverVer   = 06/22/2025, 1.0.2160.0000" in inf
    print("TASK1 INF DriverVer verbatim 06/22/2025, 1.0.2160.0000 matches SYS FileVersion plainly; 8180 stems (PDB+VERSIONINFO) vs 7150 filename plainly")
    spec = SPEC.read_text()
    for tok in ["VERSIONINFO (lane56)", 'InternalName/OriginalFilename both "QcTrEE8180.sys"', "PE export directory empty (RVA0 size0)"]:
        assert tok in spec, tok
    print(f"TASK1 spec VERSIONINFO verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF156) mutated scratch SYS-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb):
        uu = bb.decode("utf-16le", errors="ignore")
        return uu.count("QcTrEE8180.sys")
    assert cnt(b) == 2, cnt(b)
    print("  BASELINE verbatim SYS VERSIONINFO QcTrEE8180.sys x2")
    rng = random.Random(0xF156); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(65536, len(b))]))
    for i in range(6):
        mm = bytearray(b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c <= 5, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} ver8180->{c} (base2) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: InternalName expectation 8180->7150\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
