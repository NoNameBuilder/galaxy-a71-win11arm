#!/usr/bin/env python3
"""FINGERPRINTLANE41 harness: QcTrEE7150.sys build-path strings census (read-only).
Pins verbatim ASCII runs: 21 .c paths Z:\\b\\WP\\Tree\\rel\\10.5\\*.c (set in
code), PDB Z:\\b\\WP\\Tree\\rel\\10.5\\ARM64\\Release\\QcTrEE8180.pdb x1
(8180 stem vs shipped 7150 plainly). No Biometric-named .c path plainly.
Fuzz Random(0xF141) mutated scratch SYS-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips .c-path count expectation 21->22 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane41/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane41"
SYS = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.sys"
VERDICT = "FINGERPRINTLANE41-SYS-BUILDPATHS21-PDB8180"
CS21 = ["Enumerate.c", "FileSystemListenerService.c", "GpFileSystemListenerService.c", "HdcpService.c",
        "InlineCryptoService.c", "ListenerServices.c", "MemShareService.c", "Memory.c", "PassThroughService.c",
        "PlayReadyService.c", "RpmbListenerService.c", "SecureAppService.c", "StandardInterface.c", "TPMService.c",
        "TZ.c", "TZArmV7.c", "TZArmV8.c", "TZOS.c", "TimeListenerService.c", "TrEE.c", "UefiVariablesService.c"]
PDB = r"Z:\b\WP\Tree\rel\10.5\ARM64\Release\QcTrEE8180.pdb"

def check_live(flip=False):
    b = SYS.read_bytes()
    R = [m.group().decode() for m in re.finditer(rb"[ -~]{6,}", b)]
    cs = sorted(s.rsplit("\\", 1)[-1] for s in R if s.startswith("Z:\\b\\WP\\Tree\\rel\\10.5\\") and s.endswith(".c"))
    exp_n = 22 if flip else 21
    assert len(cs) == exp_n and cs == sorted(CS21), (cs, "seed flips count to 22")
    pdbs = [s for s in R if s.endswith(".pdb")]
    assert pdbs == [PDB], pdbs
    assert not [c for c in cs if "biometr" in c.lower()]
    print(f"TASK1 SYS build paths verbatim: x21 .c under Z:\\b\\WP\\Tree\\rel\\10.5\\ {sorted(CS21)}; PDB x1 {PDB}")
    print("TASK1 plainly: PDB stem QcTrEE8180 differs from shipped QcTrEE7150.sys (vendor 8180 build reused/renamed, reason unknown host-side); no Biometric-named .c (SecureAppService.c is generic TA loader path)")
    print("TASK2 FUZZ rng=random.Random(0xF141) mutated scratch SYS-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb):
        rr = [m.group().decode() for m in re.finditer(rb"[ -~]{6,}", bb)]
        return len([s for s in rr if s.startswith("Z:\\b\\WP\\Tree\\rel\\10.5\\") and s.endswith(".c")]), bb.count(b"QcTrEE8180.pdb")
    assert cnt(b) == (21, 1), cnt(b)
    print("  BASELINE verbatim SYS buildpath .c x21 PDB8180 x1")
    rng = random.Random(0xF141); cases = []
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
        assert el < 2.0 and c[0] <= 25 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} cpaths->{c[0]} pdb->{c[1]} (base(21,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: .c-path count expectation 21->22\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
