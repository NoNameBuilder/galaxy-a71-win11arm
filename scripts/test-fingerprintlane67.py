#!/usr/bin/env python3
"""FINGERPRINTLANE67 harness: stock-DSDT extraction scoping vs live candidates.
Pins verbatim: Downloads/acpi-tables KAMORTA/SM6115 dump (sizes, QCOM140F x0,
MD5SUMS self-match) REJECTED; merged9 161533B sha c7941fae 3676L SP07@L703
RECOMMENDED; AP-source negative plainly; proposal EXTRACTION SCOPING asserted.
Fuzz Random(0xF167) mutated scratch merged9-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips merged9 size expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane67/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane67"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
PROP = UEFI/"Silicium-ACPI/Platforms/Samsung/a71/FP-PROPOSAL.txt"
DL = pathlib.Path("/home/signalss/Downloads/acpi-tables")
VERDICT = "FINGERPRINTLANE67-DSDT-SCOPE-KAMORTA-REJECT-MERGED9-SRC"

def check_live(flip=False):
    dsl = (DL/"DSDT.dsl").read_bytes(); aml = (DL/"DSDT.aml").read_bytes()
    assert len(aml) == 23233 and len(dsl) == 114011 and len(aml) < 1048576 and len(dsl) < 1048576
    assert b'"KAMORTA "' in dsl and b'"SM6115' in dsl
    assert dsl.count(b"QCOM140F") == 0 and dsl.count(b"SP07") == 0 and dsl.count(b"00A80000") == 0
    md5s = (DL/"MD5SUMS").read_text()
    assert hashlib.md5(aml).hexdigest() == "dc00cdc80899c15e4fc2c177372ca1e3" and "dc00cdc80899c15e4fc2c177372ca1e3  DSDT.aml" in md5s
    print("TASK1 Downloads dump verbatim REJECT: KAMORTA SM6115, DSDT.aml23233B DSDT.dsl114011B, QCOM140F/SP07/A80000 x0, MD5SUMS self-match dc00cdc8 plainly (wrong SoC)")
    m9p = ROOT/"acpi/merged9/a71-merged9.dsl"; m9 = m9p.read_bytes()
    exp_sz = 161534 if flip else 161533
    assert len(m9) == exp_sz and hashlib.sha256(m9).hexdigest().startswith("c7941fae") and m9.count(b"\n") == 3676, (len(m9), "seed flips merged9 size to 161534")
    lines = m9.decode(errors="ignore").splitlines()
    assert "Device (SP07)" in lines[702]
    print("TASK1 merged9 source verbatim: 161533B (<1MB text), sha256 c7941fae..., 3676 lines, SP07 at L703 plainly")
    prop = PROP.read_text()
    for tok in ["EXTRACTION SCOPING (lane67; sources evaluated, extract <=1MB rule)",
                "REJECT. DefinitionBlock OEM \"KAMORTA \", SIDS \"SM6115\"",
                "MD5SUMS self-consistent (DSDT.aml md5 dc00cdc8...)",
                "galaxy-a71-win11arm acpi/merged9/a71-merged9.dsl: RECOMMENDED",
                "161533B (<1MB, text), sha256 c7941fae..., 3676 lines, SP07",
                "aligns touchspecs/mu-a71-dsdt-scope.txt decision"]:
        assert tok in prop, tok
    assert not (UEFI/"Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml").exists()
    print(f"TASK1 proposal scoping verbatim present sha={hashlib.sha256(PROP.read_bytes()).hexdigest()[:8]}; a71/DSDT.aml still absent, IASL compile BLOCKED plainly")
    print("TASK2 FUZZ rng=random.Random(0xF167) mutated scratch merged9-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb): return bb.count(b"SP07"), bb.count(b"QCOM140F")
    assert cnt(m9) == (1, 2), cnt(m9)
    print("  BASELINE verbatim merged9 SP07 x1 QCOM140F x2")
    rng = random.Random(0xF167); cases = []
    for i in range(6): cases.append((f"trunc{i}", m9[:rng.randrange(8192, len(m9))]))
    for i in range(6):
        mm = bytearray(m9)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.dsl"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 4 and c[1] <= 6, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} sp07->{c[0]} 140F->{c[1]} (base(1,2)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: merged9 size expectation 161533->161534\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
