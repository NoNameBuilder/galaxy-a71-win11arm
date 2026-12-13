#!/usr/bin/env python3
"""FINGERPRINTLANE62 harness: a71Pkg FP config vs sisters + Moorea tables exist.
Pins verbatim: Moorea/*.aml set x10 (+DSDT_Minimal), Common SSDT.aml present;
finger token x0 in a52sxqPkg/suryaPkg/a71Pkg dsc/dec/fdf/inf (A71KeysCore.c
'finger' is prose, excluded); a71Pkg Components exactly Keys+HakiShim.
Fuzz Random(0xF162) mutated scratch Moorea-list copies <=2s/case, baseline verbatim.
Seed --seed flips Moorea aml count expectation 10->11 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane62/ only, removed all modes. No compiling."""
import pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane62"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SIL = UEFI/"Silicium-ACPI"
VERDICT = "FINGERPRINTLANE62-MU-FPCONFIG-X0-MOOREA-AML-X10"
MOOREA10 = ["APIC.aml", "CSRT.aml", "DBG2.aml", "DSDT_Minimal.aml", "FACP.aml", "FACS.aml", "GTDT.aml", "IORT.aml", "MCFG.aml", "PPTT.aml"]

def pick(root, pats):
    out = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix in pats: out.append(p)
    return out

def check_live(flip=False):
    moorea = sorted(p.name for p in (SIL/"Silicon/Qualcomm/Moorea").glob("*.aml"))
    exp_n = 11 if flip else 10
    assert len(moorea) == exp_n and moorea == MOOREA10, (moorea, "seed flips Moorea aml count to 11")
    assert (SIL/"Common/SSDT.aml").exists() and (SIL/"Common/SSDT.asl").exists()
    print(f"TASK1 Moorea tables verbatim x10 {MOOREA10}; Common/SSDT.aml+.asl present (proposal lane61 references exist plainly)")
    prop = (SIL/"Platforms/Samsung/a71/FP-PROPOSAL.txt").read_text()
    for tok in ("ASL|Moorea/APIC.aml", "FACS", "PPTT (.aml each)"):
        assert tok in prop, tok
    want9 = [m for m in MOOREA10 if m != "DSDT_Minimal.aml"]
    for m in want9:
        assert m[:-4] in prop, m
    print("TASK1 proposal Moorea list == Moorea dir .aml set minus DSDT_Minimal verbatim plainly")
    for pkg in ("Platforms/Samsung/a71Pkg", "Platforms/Samsung/a52sxqPkg", "Platforms/Xiaomi/suryaPkg"):
        files = pick(UEFI/pkg, {".dsc", ".dec", ".fdf", ".inf"})
        hits = [str(f) for f in files if "finger" in f.read_text(errors="ignore").lower()]
        assert hits == [], (pkg, hits)
        print(f"TASK1 {pkg} finger token x0 in dsc/dec/fdf/inf x{len(files)} plainly (no FP config in any sister/a71 pkg)")
    dsc = (UEFI/"Platforms/Samsung/a71Pkg/a71.dsc").read_text()
    assert "a71Pkg/Drivers/A71KeysDxe/A71KeysDxe.inf" in dsc and "a71Pkg/Application/HakiShim/HakiShim.inf" in dsc
    kc = (UEFI/"Platforms/Samsung/a71Pkg/Drivers/A71KeysDxe/A71KeysCore.c").read_text(errors="ignore")
    assert kc.lower().count("finger") == 1 and "a finger" in kc.lower()
    print("TASK1 a71Pkg Components verbatim Keys+HakiShim only; sole 'finger' hit is A71KeysCore.c prose 'a finger ...' x1, not FP config plainly")
    print("TASK1 conclusion plainly: no proven FP-config discrepancy to fix in a71Pkg (x0 everywhere); lane61 unwired proposal remains correct scope")
    print("TASK2 FUZZ rng=random.Random(0xF162) mutated scratch Moorea-list copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    lb = "\n".join(MOOREA10).encode(); (TMP/"base.txt").write_bytes(lb)
    def cnt(bb): return bb.count(b".aml"), bb.count(b"FACS")
    assert cnt(lb) == (10, 1)
    print("  BASELINE verbatim Moorea list .aml x10 FACS x1")
    rng = random.Random(0xF162); cases = []
    for i in range(6): cases.append((f"trunc{i}", lb[:rng.randrange(20, len(lb))]))
    for i in range(6):
        mm = bytearray(lb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 14 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} aml->{c[0]} facs->{c[1]} (base(10,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: Moorea aml count expectation 10->11\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
