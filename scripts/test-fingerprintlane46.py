#!/usr/bin/env python3
"""FINGERPRINTLANE46 harness: SYS PDB-8180 provenance proposal vs live SYS+spec.
Pins verbatim: PDB path x1 in SYS, QcTrEE7150.pdb x0, 7150 INF/CAT names
present; spec SYS PROVENANCE PROPOSAL section asserted (proposal only).
Fuzz Random(0xF146) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips PDB-hit expectation 1->2 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane46/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane46"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
SPEC = BASE / "ET713-SPI6-SPEC.txt"
CATSPEC = BASE / "QCTREE-CAT-REGEN-SPEC.txt"
VERDICT = "FINGERPRINTLANE46-PDB8180-PROPOSAL-TEXT-VERBATIM"
PDB = r"Z:\b\WP\Tree\rel\10.5\ARM64\Release\QcTrEE8180.pdb"

def check_live(flip=False):
    b = (BASE/"QcTrEE7150.sys").read_bytes()
    exp_pdb = 2 if flip else 1
    assert b.count(PDB.encode()) == exp_pdb, (b.count(PDB.encode()), "seed flips PDB-hit expectation to 2")
    assert b.count(b"QcTrEE7150.pdb") == 0
    print(f"TASK1 SYS PDB verbatim: {PDB} x1; QcTrEE7150.pdb x0 plainly (8180 stem only)")
    spec = SPEC.read_text()
    for tok in ["SYS PROVENANCE PROPOSAL (PDB stem; lane41/46 census, proposal only)",
                r"Z:\b\WP\Tree\rel\10.5\ARM64\Release\QcTrEE8180.pdb",
                "CAT must then be regenerated per", "No INF/HWID text"]:
        assert tok in spec, tok
    assert CATSPEC.read_text() != ""
    print(f"TASK1 spec provenance proposal verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}; CAT spec present")
    print("TASK1 proposal-only plainly: SYS binary read-only, no rebuild/rename performed; Windows-host vendor confirmation or 7150-built replacement, then CAT regen")
    print("TASK2 FUZZ rng=random.Random(0xF146) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    spec_b = SPEC.read_bytes(); (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("SYS PROVENANCE PROPOSAL"), txt.count("QcTrEE8180.pdb")
    assert cnt(spec) == (1, 1), cnt(spec)
    print("  BASELINE verbatim spec provenance x1 PDB8180 x1")
    rng = random.Random(0xF146); cases = []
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
        print(f"  FUZZ {nm} prov->{c[0]} pdb8180->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: PDB-hit expectation 1->2\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
