#!/usr/bin/env python3
"""FINGERPRINTLANE65 harness: SP07 vs surya SPI-children diff table vs live DSLs.
Pins verbatim: surya SPI1/SP12 controller rows + TSC1/IRL1 children (HID,
parent, freq, pin9); merged9 SP07 row; proposal DIFF TABLE tokens.
Fuzz Random(0xF165) mutated scratch proposal copies <=2s/case, baseline verbatim.
Seed --seed flips TSC1 parent expectation SPI1->SP12 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane65/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane65"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
PROP = UEFI/"Silicium-ACPI/Platforms/Samsung/a71/FP-PROPOSAL.txt"
VERDICT = "FINGERPRINTLANE65-SP07-VS-SURYA-SPI-DIFFTABLE"

def blk(t, name, k=1500):
    i = t.find(f"Device ({name})"); assert i >= 0, name
    return t[i:i+k]

def check_live(flip=False):
    sur = (UEFI/"Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="ignore")
    b1 = blk(sur, "SPI1"); assert "_UID, One" in b1 and "0x00880000" in b1 and "0x00000279" in b1
    b12 = blk(sur, "SP12"); assert "_UID, 0x0C" in b12 and "0x00A94000" in b12 and "0x00000186" in b12
    print("TASK1 surya controllers verbatim: SPI1 UID1 @0x880000 IRQ0x279; SP12 UID0x0C @0xA94000 IRQ0x186")
    exp_par = r"\\_SB.SP12" if flip else r"\\_SB.SPI1"
    bt = blk(sur, "TSC1", 1600)
    assert '"NTTS36672C"' in bt and exp_par in bt and "0x007A1200" in bt and "0x0009" in bt, ("seed flips TSC1 parent to SP12", exp_par)
    bi = blk(sur, "IRL1", 1200)
    assert '"IRLED7150"' in bi and r"\\_SB.SP12" in bi and "0x000F4240" in bi
    print("TASK1 surya children verbatim: TSC1 NTTS36672C on SPI1 8MHz pin9; IRL1 IRLED7150 on SP12 1MHz plainly")
    m9 = (ROOT/"acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    bs = blk(m9, "SP07", 700)
    assert '"QCOM140F"' in bs and "_UID, 0x07" in bs and "0x00A80000" in bs and "{ 385 }" in bs
    assert "SpiSerialBus" not in bs
    print("TASK1 a71 SP07 verbatim: QCOM140F UID7 @0xA80000 IRQ385, SpiSerialBus child x0 in block plainly")
    prop = PROP.read_text()
    for tok in ["DIFF TABLE vs SURYA SPI CHILDREN (lane65, live DSL parse)",
                "surya SPI1: QCOM140F UID1     @0x00880000/0x4000 IRQ0x279(633) _STA0x0F",
                "surya SP12: QCOM140F UID0x0C  @0x00A94000/0x4000 IRQ0x186(390) _STA0 (off)",
                "a71   SP07: QCOM140F UID0x07  @0x00A80000/0x4000 IRQ385(0x181) _STA0x0F",
                'TSC1 "NTTS36672C" on \\\\_SB.SPI1 CS0 8000000Hz + GpioInt pin9 (touch)',
                "a71 children: NONE under SP07",
                "child rows do not; FP stays QSEECOM/TZ (fingerpr.mbn), not ACPI SPI."]:
        assert tok in prop, tok
    print(f"TASK1 proposal diff table verbatim present sha={hashlib.sha256(PROP.read_bytes()).hexdigest()[:8]}; controller transfers, children do not plainly")
    print("TASK2 FUZZ rng=random.Random(0xF165) mutated scratch proposal copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    pb = PROP.read_bytes(); (TMP/"base.txt").write_bytes(pb)
    def cnt(bb): return bb.count(b"QCOM140F"), bb.count(b"SP07")
    assert cnt(pb) == (7, 8), cnt(pb)
    print("  BASELINE verbatim proposal QCOM140F x7 SP07 x8")
    rng = random.Random(0xF165); cases = []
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
        assert el < 2.0 and c[0] <= 12 and c[1] <= 14, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} 140F->{c[0]} SP07->{c[1]} (base(7,8)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: TSC1 parent expectation SPI1->SP12\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
