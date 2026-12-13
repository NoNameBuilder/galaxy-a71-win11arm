#!/usr/bin/env python3
"""FINGERPRINTLANE60 harness: Mu-Silicium FP inventory a71 vs sisters (read-only).
Pins verbatim: Silicium Samsung dirs x13 no a71/; a71.dsc/fdf AcpiTables lines
commented ("not extracted yet"); a52sxq/surya sister lines active; sister FP hw:
a52sxq @A80000=I2C9 QCOM0A10 UID9 IRQ0x181 (no SPI-FP), surya QCOM140F x2 +
SpiSerialBusV2 children TSC1/IRL1 only (no FP child); a71 target merged9 SP07.
Fuzz Random(0xF160) mutated scratch dsc copies <=2s/case, baseline verbatim.
Seed --seed flips a71-dir-absent expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane60/ only, removed all modes. No compiling."""
import pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane60"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SIL_SAM = UEFI/"Silicium-ACPI/Platforms/Samsung"
VERDICT = "FINGERPRINTLANE60-MU-A71-NO-ACPI-TABLES-NO-SILICIUM-A71"

def read(p): return p.read_text(errors="ignore")

def check_live(flip=False):
    dirs = sorted(d.name for d in SIL_SAM.iterdir() if d.is_dir())
    assert dirs == ["a10", "a52q", "a52sxq", "b4q", "b5q", "gta3xllte", "gtaxllte", "gts8p", "q2q", "r0q", "r9qb2", "starlte", "x1s"], dirs
    a71_absent = "a71" not in dirs if not flip else "a71" in dirs
    assert a71_absent, "seed flips a71-absent expectation"
    print(f"TASK1 Silicium Samsung dirs verbatim x13 {dirs}; a71/ absent plainly")
    dsc = read(UEFI/"Platforms/Samsung/a71Pkg/a71.dsc"); fdf = read(UEFI/"Platforms/Samsung/a71Pkg/a71.fdf")
    assert "# a71 ACPI tables are not extracted yet." in dsc and "#a71/AcpiTables.inf" in dsc
    assert "#INF RuleOverride = ACPITABLE a71/AcpiTables.inf" in fdf
    assert "\n  a71/AcpiTables.inf" not in dsc
    print("TASK1 a71Pkg verbatim: dsc '#a71/AcpiTables.inf' commented + fdf RuleOverride commented; no live AcpiTables component")
    for pkg, name in ((UEFI/"Platforms/Samsung/a52sxqPkg/a52sxq.dsc", "a52sxq/AcpiTables.inf"),
                      (UEFI/"Platforms/Xiaomi/suryaPkg/surya.dsc", "surya/AcpiTables.inf")):
        assert f"\n  {name}\n" in read(pkg), name
    print("TASK1 sisters verbatim active: a52sxq.dsc + surya.dsc AcpiTables.inf components uncommented")
    a52 = read(SIL_SAM/"a52sxq/Decompiled/DSDT.dsl")
    i = a52.find("0x00A80000")
    seg = a52[max(0, i-1200):i+400]
    assert 'Device (I2C9)' in seg and '"QCOM0A10"' in seg and "0x00000181" in seg
    assert a52.count("QCOM140F") == 0 and a52.count("SpiSerialBus") == 0
    print("TASK1 a52sxq FP-hw verbatim plainly: @0xA80000 = I2C9 QCOM0A10 (SE1 I2C), QCOM140F x0, SpiSerialBus x0 — no SPI FP child (sm7325 remap, optical in-display FP)")
    sur = read(UEFI/"Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
    assert sur.count("QCOM140F") == 2 and sur.count("SpiSerialBusV2") == 2
    assert '"NTTS36672C"' in sur and '"IRLED7150"' in sur
    assert "etspi" not in sur.lower() and "goodix" not in sur.lower() and "fingerprint" not in sur.lower()
    print("TASK1 surya FP-hw verbatim plainly: QCOM140F controllers SPI1/SP12 only; SPI children TSC1 touch + IRL1 IRLED; fingerprint token x0 (side-button FP, no SPI child)")
    m9 = read(ROOT/"acpi/merged9/a71-merged9.dsl")
    j = m9.find("Device (SP07)")
    blk = m9[j:j+700]
    assert '"QCOM140F"' in blk and "0x00A80000" in blk and "{ 385 }" in blk and "_UID, 0x07" in blk
    print("TASK1 a71 target verbatim (merged9 SP07): QCOM140F UID0x07 @0x00A80000/0x4000 IRQ{385} controller-only; 385 == 0x181 INTID coincidentally equals a52sxq I2C9 IRQ plainly")
    print("TASK1 discrepancy proven plainly: a71 has NO Silicium-ACPI dir + NO live AcpiTables (sisters have both); SP07 FP-bus node cannot ship via Mu until a71/ tables extracted/wired. Fix needs .aml (compiling forbidden here) -> proposal text lane61, binary wiring proposal-only")
    print("TASK2 FUZZ rng=random.Random(0xF160) mutated scratch a71.dsc copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    db = (UEFI/"Platforms/Samsung/a71Pkg/a71.dsc").read_bytes(); (TMP/"base.dsc").write_bytes(db)
    def cnt(bb): return bb.count(b"#a71/AcpiTables.inf"), bb.count(b"not extracted yet")
    assert cnt(db) == (1, 1), cnt(db)
    print("  BASELINE verbatim a71.dsc commented-AcpiTables x1 not-extracted x1")
    rng = random.Random(0xF160); cases = []
    for i in range(6): cases.append((f"trunc{i}", db[:rng.randrange(200, len(db))]))
    for i in range(6):
        mm = bytearray(db)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.dsc"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} commented->{c[0]} notextracted->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: a71-absent expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
