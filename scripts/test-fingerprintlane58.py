#!/usr/bin/env python3
"""FINGERPRINTLANE58 harness: SYS PE debug-directory census vs lane42 stamp.
Pins verbatim: debug RVA0x29db0 size56 = x2 entries; [0] type2 size75 RSDS
PDB8180, [1] type13 REPRO size584 section names; both ts 1750649340.
Fuzz Random(0xF158) mutated scratch SYS-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips entry[1] type expectation 13->2 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane58/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane58"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE58-SYS-DEBUG-X2-CODEVIEW-REPRO"
PDB = r"Z:\b\WP\Tree\rel\10.5\ARM64\Release\QcTrEE8180.pdb"

def entries(b):
    pe = struct.unpack_from("<I", b, 0x3C)[0]
    rva, sz = struct.unpack_from("<II", b, pe+24+112+6*8)
    # .rdata vaddr 0x29000 rawptr 0x26400 (lane42)
    off = 0x26400 + (rva - 0x29000)
    out = []
    for i in range(sz // 28):
        _ch, ts, _maj, _minv, typ, s1, _addr, ptr = struct.unpack_from("<IIHHIIII", b, off + i*28)
        out.append((ts, typ, s1, ptr))
    return rva, sz, out

def check_live(flip=False):
    b = (BASE/"QcTrEE7150.sys").read_bytes()
    rva, sz, ent = entries(b)
    assert (rva, sz, len(ent)) == (0x29DB0, 56, 2), (hex(rva), sz, ent)
    exp_t1 = 2 if flip else 13
    assert ent[0][1] == 2 and ent[0][2] == 75 and ent[1][1] == exp_t1 and ent[1][2] == 584, (ent, "seed flips REPRO type to 2")
    assert ent[0][0] == ent[1][0] == 1750649340
    ptr0 = ent[0][3]
    assert b[ptr0:ptr0+4] == b"RSDS" and b[ptr0+24:b.find(b"\x00", ptr0+24)].decode() == PDB
    repro = b[ent[1][3]:ent[1][3]+584]
    for tok in (b"TREE_ASM", b"TREE_CACHE_ASM", b".kmdfclassbind$a", b".rsrc$01"):
        assert tok in repro, tok
    print(f"TASK1 debug dir verbatim: RVA0x29db0 size56 x2; [0] CODEVIEW/RSDS size75 PDB8180; [1] REPRO size584 names TREE_ASM..rsrc$01; ts both 1750649340")
    pe = struct.unpack_from("<I", b, 0x3C)[0]
    assert struct.unpack_from("<I", b, pe+8)[0] == 1750649340
    print("TASK1 PE TimeDateStamp verbatim 1750649340 == both debug stamps (lane42 consistent) plainly")
    spec = SPEC.read_text()
    for tok in ["DEBUG DIR (lane58)", "type2 CODEVIEW size75 RSDS", "type13 REPRO size584", ".kmdfclassbind$a-d"]:
        assert tok in spec, tok
    print(f"TASK1 spec debug-dir verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF158) mutated scratch SYS-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb): return bb.count(b"RSDS"), bb.count(b".kmdfclassbind$a")
    assert cnt(b) == (1, 1), cnt(b)
    print("  BASELINE verbatim SYS RSDS x1 kmdfclassbind$a x1")
    rng = random.Random(0xF158); cases = []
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
        print(f"  FUZZ {nm} len={len(data)} rsds->{c[0]} kmdfbind->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: REPRO type expectation 13->2\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
