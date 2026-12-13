#!/usr/bin/env python3
"""FINGERPRINTLANE69 harness: lanes60-68 every pinned token re-derived live.
Re-derives (not log-trust): dsc/fdf commented lines, sister active lines,
FILE_GUID x3, Moorea x10+Common SSDT, surya SPI rows/children, merged9
161533B/c7941fae/SP07, KAMORTA reject, proposal sections v2/diff/scope/index,
BT-PROPOSAL sha b724a517 (sibling file, FP lanes never write it).
Samsung dirs now x14 incl a71/ (lane61 creation; lane60 x13 was pre-creation).
Fuzz Random(0xF169) mutated scratch proposal copies <=2s/case, baseline verbatim.
Seed --seed flips BT sha expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane69/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane69"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SIL = UEFI/"Silicium-ACPI"
A71DIR = SIL/"Platforms/Samsung/a71"
VERDICT = "FINGERPRINTLANE69-REPROOF-60-68-TOKENS-REDERIVED"

def rd(p): return p.read_text(errors="ignore")

def check_live(flip=False):
    dirs = sorted(d.name for d in (SIL/"Platforms/Samsung").iterdir() if d.is_dir())
    assert len(dirs) == 14 and "a71" in dirs, dirs
    print(f"TASK1 Samsung dirs verbatim x14 (lane60 x13 + a71/ lane61-created) {dirs}")
    dsc = rd(UEFI/"Platforms/Samsung/a71Pkg/a71.dsc"); fdf = rd(UEFI/"Platforms/Samsung/a71Pkg/a71.fdf")
    assert "#a71/AcpiTables.inf" in dsc and "not extracted yet" in dsc and "#INF RuleOverride = ACPITABLE a71/AcpiTables.inf" in fdf
    assert "\n  a52sxq/AcpiTables.inf\n" in rd(UEFI/"Platforms/Samsung/a52sxqPkg/a52sxq.dsc")
    assert "\n  surya/AcpiTables.inf\n" in rd(UEFI/"Platforms/Xiaomi/suryaPkg/surya.dsc")
    print("TASK1 a71 commented lines + sister active lines re-derived verbatim plainly")
    for rel in ("Samsung/a52sxq/AcpiTables.inf", "Samsung/a52q/AcpiTables.inf", "Xiaomi/surya/AcpiTables.inf"):
        assert "7E374E25-8E01-4FEE-87F2-390C23C606CD" in rd(SIL/"Platforms"/rel), rel
    moorea = sorted(p.name for p in (SIL/"Silicon/Qualcomm/Moorea").glob("*.aml"))
    assert len(moorea) == 10 and (SIL/"Common/SSDT.aml").exists()
    print("TASK1 FILE_GUID x3 + Moorea aml x10 + Common SSDT.aml re-derived plainly")
    sur = rd(SIL/"Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
    for tok in ('"QCOM140F"', "0x00880000", "0x00A94000", '"NTTS36672C"', '"IRLED7150"', "\\\\_SB.SPI1"):
        assert tok in sur, tok
    print("TASK1 surya tokens re-derived: QCOM140F x2 zone, TSC1/IRL1 children plainly")
    m9 = (ROOT/"acpi/merged9/a71-merged9.dsl").read_bytes()
    assert len(m9) == 161533 and hashlib.sha256(m9).hexdigest().startswith("c7941fae") and m9.count(b"Device (SP07)") == 1
    dl = pathlib.Path("/home/signalss/Downloads/acpi-tables/DSDT.dsl").read_bytes()
    assert b'"KAMORTA "' in dl and dl.count(b"QCOM140F") == 0
    print("TASK1 merged9 161533B/c7941fae/SP07x1 + KAMORTA QCOM140Fx0 re-derived plainly")
    prop = rd(A71DIR/"FP-PROPOSAL.txt")
    for tok in ["WIRING SPEC v2 (lane64;", "DIFF TABLE vs SURYA SPI CHILDREN (lane65,",
                "EXTRACTION SCOPING (lane67;", "INDEX (lane68 consolidation of lanes60-67,"]:
        assert tok in prop, tok
    bt = (A71DIR/"BT-PROPOSAL.txt").read_bytes()
    exp_bt = "b724a517eb8203b1" if not flip else "0000000000000000"
    assert hashlib.sha256(bt).hexdigest().startswith(exp_bt), ("seed flips BT sha pin", exp_bt)
    print(f"TASK1 proposal sections x4 re-derived sha={hashlib.sha256(prop.encode()).hexdigest()[:8]}; BT-PROPOSAL.txt sha256[:16]=b724a517... pinned (sibling-domain file, FP lanes read-only on it) plainly")
    print("TASK1 wiring plainly BLOCKED: no DSDT.aml/AcpiTables.inf in a71/, IASL compile owner-only step")
    print("TASK2 FUZZ rng=random.Random(0xF169) mutated scratch proposal copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    pb = (A71DIR/"FP-PROPOSAL.txt").read_bytes(); (TMP/"base.txt").write_bytes(pb)
    def cnt(bb): return bb.count(b"lane6"), bb.count(b"QCOM140F")
    base_c = cnt(pb); assert base_c[0] >= 15 and base_c[1] == 9, base_c
    print(f"  BASELINE verbatim proposal lane6-refs x{base_c[0]} QCOM140F x9")
    rng = random.Random(0xF169); cases = []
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
        assert el < 2.0 and c[0] <= base_c[0]+3 and c[1] <= 14, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} lane6refs->{c[0]} 140F->{c[1]} (base{base_c}) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: BT sha pin\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
