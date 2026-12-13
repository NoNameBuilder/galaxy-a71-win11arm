#!/usr/bin/env python3
"""FINGERPRINTLANE64 harness: Mu wiring spec v2 vs surya inf + Moorea/Common files.
Pins verbatim: surya [Binaries] ASL lines x11 parsed; each non-DSDT resolves
exists (Common/SSDT.aml, Moorea x9); a71/DSDT.aml absent (blocked compile);
proposal WIRING SPEC v2 section + PackagesPath roots asserted.
Fuzz Random(0xF164) mutated scratch proposal copies <=2s/case, baseline verbatim.
Seed --seed flips Moorea count expectation 9->10 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane64/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane64"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SIL = UEFI/"Silicium-ACPI"
PROP = SIL/"Platforms/Samsung/a71/FP-PROPOSAL.txt"
VERDICT = "FINGERPRINTLANE64-MU-WIRING-V2-X11-RESOLVED-X10"
EXPECT11 = ["DSDT.aml", "Common/SSDT.aml"] + [f"Moorea/{n}.aml" for n in
    ("APIC", "CSRT", "DBG2", "FACP", "FACS", "GTDT", "IORT", "MCFG", "PPTT")]

def check_live(flip=False):
    inf = (SIL/"Platforms/Xiaomi/surya/AcpiTables.inf").read_text()
    lines = [l.strip()[4:] for l in inf.splitlines() if l.strip().startswith("ASL|")]
    assert lines == EXPECT11, lines
    moorea = [l for l in lines if l.startswith("Moorea/")]
    exp_m = 10 if flip else 9
    assert len(moorea) == exp_m, ("seed flips Moorea count to 10", moorea)
    for rel in lines[1:]:
        cands = [SIL/rel, SIL/"Silicon/Qualcomm"/rel]
        assert any(c.exists() for c in cands), rel
    assert (SIL/"Common/SSDT.asl").exists()
    print(f"TASK1 surya Binaries verbatim x11 parsed; x10 non-DSDT resolve on disk (Common SSDT.aml + Moorea x9) plainly")
    assert not (SIL/"Platforms/Samsung/a71/DSDT.aml").exists()
    assert not (SIL/"Platforms/Samsung/a71/AcpiTables.inf").exists()
    names64 = sorted(p.name for p in (SIL/"Platforms/Samsung/a71").iterdir())
    assert "FP-PROPOSAL.txt" in names64, names64
    print(f"TASK1 a71/ dir {names64} (BT-PROPOSAL.txt is sibling-domain lane file, not FP); DSDT.aml+AcpiTables.inf absent = missing artifacts, compile BLOCKED plainly (no IASL run)")
    prop = PROP.read_text()
    for tok in ["WIRING SPEC v2 (lane64; exact sister resolution, compile step BLOCKED)",
                "ASL|DSDT.aml            -> Platforms/Xiaomi/surya/DSDT.aml (device-local)",
                "ASL|Common/SSDT.aml     -> Silicium-ACPI/Common/SSDT.aml (exists)",
                "Moorea/<9>.aml", "DSDT_Minimal.aml/",
                "a71/AcpiTables.inf   NEW, copy surya [Defines]+[Binaries] verbatim",
                "BLOCKED here: no-compile rule, no IASL run."]:
        assert tok in prop, tok
    db = (UEFI/"Platforms/Samsung/a71Pkg/DeviceBuild.py").read_text()
    assert '"Silicium-ACPI",' in db and '"Silicium-ACPI/Silicon/Qualcomm"' in db
    print(f"TASK1 proposal v2 verbatim present sha={hashlib.sha256(PROP.read_bytes()).hexdigest()[:8]}; PackagesPath roots verbatim DeviceBuild.py")
    print("TASK2 FUZZ rng=random.Random(0xF164) mutated scratch proposal copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    pb = PROP.read_bytes(); (TMP/"base.txt").write_bytes(pb)
    def cnt(bb): return bb.count(b"ASL|"), bb.count(b".aml")
    assert cnt(pb) == (6, 18), cnt(pb)
    print("  BASELINE verbatim proposal ASL-pipe x6 .aml x18")
    rng = random.Random(0xF164); cases = []
    for i in range(6): cases.append((f"trunc{i}", pb[:rng.randrange(300, len(pb))]))
    for i in range(6):
        mm = bytearray(pb)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 10 and c[1] <= 25, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} aslpipe->{c[0]} aml->{c[1]} (base(6,18)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: Moorea count expectation 9->10\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
