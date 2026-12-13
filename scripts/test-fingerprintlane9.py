#!/usr/bin/env python3
"""FINGERPRINTLANE9 harness: stock GENI-SPI controller census (Mu surya SPI1/SP12
controller-only, no nested fingerprint children; a52sxq A80000=I2C9; a52q QCOM140F x0
in its decompile style unknown) + project merged9 SP07 mapping + vendor WinBio
absence (filenames x0, INF contents x0, QcTrEE INF Class=SYSTEM not Biometric).
Fuzz Random(0xF109) mutated scratch surya-DSL excerpts <=2s/case, baseline verbatim.
Seed --seed flips surya SPI1 _HID line expectation 27265->27266 -> FAIL rc1.
Scratch tmp/phase-fingerprint9/ only, removed all modes. Mu/vendor read-only."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint9"
MU = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
SURYA = MU / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
A52SXQ = MU / "Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl"
A52Q = MU / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
INF = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf"
VERDICT = "FINGERPRINTLANE9-STOCK-SPI-CONTROLLERONLY-WINBIO-ABSENT-FUZZ12"

def lines(p): return p.read_text(errors="ignore").splitlines()
def hid_lines(ls, tgt):
    return [i+1 for i, l in enumerate(ls) if ("_HID" in l and f'"{tgt}"' in l and not l.strip().startswith("//"))]

def check_live(flip=False):
    sur = lines(SURYA)
    exp = 27266 if flip else 27265
    got = hid_lines(sur, "QCOM140F")
    assert len(got) == 2 and got[0] == exp, f"surya QCOM140F {got} baseline[27265,27299] (seed flips first)"
    assert got[1] == 27299
    assert sur[27262].strip() == "Device (SPI1)" and sur[27296].strip() == "Device (SP12)"
    assert "_UID, One" in sur[27266] and "_UID, 0x0C" in sur[27300]
    assert any("0x00880000" in l for l in sur[27262:27296]) and any("0x00000279" in l for l in sur[27262:27296])
    assert any("0x00A94000" in l for l in sur[27296:27335]) and any("0x00000186" in l for l in sur[27296:27335])
    # controller-only: no Device( between SPI1 head and its closing before SP12; SP12 block ends before Scope PEP0
    spi_block = sur[27262:27296]
    assert not any("Device (" in l for l in spi_block[1:]), "no nested device in SPI1"
    sp12_block = sur[27296:27335]
    assert not any("Device (" in l for l in sp12_block[1:]), "no nested device in SP12"
    assert any("Scope (\\_SB.PEP0)" in l for l in sur[27328:27336])
    print(f"TASK1 surya GENI-SPI QCOM140F x2 @[{got[0]},27299]: SPI1 _UID One base0x00880000 IRQ0x279; SP12 _UID0x0C base0x00A94000 IRQ0x186 _STA0; nested child Devices x0 both (stock controller-only plainly, matches project SP07 comment)")
    sx = lines(A52SXQ)
    assert sx[12830].strip() == "Device (I2C9)" or any("Device (I2C9)" == l.strip() for l in sx[12828:12834]), "a52sxq I2C9"
    i2 = [i+1 for i, l in enumerate(sx) if l.strip() == "Device (I2C9)"][0]
    seg = sx[i2-1:i2+22]
    assert any("0x00A80000" in l for l in seg) and any('"QCOM0A10"' in l for l in seg) and any("0x00000181" in l for l in seg)
    print(f"TASK1 a52sxq Device(I2C9) @{i2} QCOM0A10 base0x00A80000 IRQ0x181: same A80000/IRQ385 as project SP07 but I2C function on a52sxq mapping plainly (SoC SE assignment differs, not SPI evidence)")
    a52q = lines(A52Q)
    assert hid_lines(a52q, "QCOM140F") == [], "a52q QCOM140F x0"
    print(f"TASK1 a52q DSDT({len(a52q)} lines) QCOM140F x0 plainly: its decompile uses no QCOM14xx HID style (unknown mapping, not absence evidence)")
    m9 = lines(M9)
    assert m9[701].lstrip().startswith("// GENI SPI on SE6") and m9[707].strip().startswith("Name (_DEP")
    assert "0x00A80000" in m9[713] and "{ 385 }" in m9[715]
    print(f"TASK1 project merged9 SP07 lines703-715 verbatim head: QCOM140F _UID7 base0x00A80000 IRQ385 _DEP PEP0/MMU0 (lane4); vs surya SPI1/SP12 bases differ - project mapping is A71-specific synthesis plainly")
    infs = sorted(set(list((ROOT/"vendor").rglob("*.inf")) + list((ROOT/"vendor").rglob("*.INF"))))
    assert len(infs) == 112, len(infs)
    wb = sum(p.read_bytes().lower().count(b"winbio") + p.read_bytes().lower().count("winbio".encode("utf-16le")) for p in infs)
    fn = [str(p) for p in (ROOT/"vendor").rglob("*") if p.is_file() and any(k in p.name.lower() for k in ("winbio", "wbio", "biometric"))]
    assert wb == 0 and fn == [], (wb, fn)
    itxt = INF.read_bytes().decode("utf-16", errors="ignore").splitlines()
    assert itxt[17].strip() == "Class       = SYSTEM" and itxt[18].strip() == "ClassGuid   = {4d36e97d-e325-11ce-bfc1-08002be10318}"
    print(f"TASK2 vendor INFs x112 winbio A+U x0; filenames winbio/wbio/biometric x0 plainly (no WinBio plugin/dll in vendor tree); QcTrEE7150.inf Class=SYSTEM ClassGuid={{4d36e97d...}} (System class, not Biometric class)")
    print("TASK2 implication plainly: enrollment path would need WinBio framework component not present in vendor drivers - TrEE service is SYSTEM-class secure-app loader only")
    print("TASK3 FUZZ rng=random.Random(0xF109) mutated scratch surya excerpt copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    excerpt = "\n".join(sur[27200:27400])
    assert len(hid_lines(excerpt.splitlines(), "QCOM140F")) == 2
    print("  BASELINE verbatim excerpt lines27201-27400 QCOM140F x2 (27265,27299 rel)")
    rng = random.Random(0xF109); cases = []
    els = excerpt.splitlines()
    for i in range(6): cases.append((f"trunc{i}", "\n".join(els[:rng.randrange(20, len(els))])))
    for i in range(6):
        m = bytearray(excerpt.encode())
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", m.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.dsl"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = len(hid_lines(cp.read_text(errors="ignore").splitlines(), "QCOM140F")); el = time.monotonic() - ts
        assert el < 2.0 and c <= 4, f"fuzz {nm} bounded c={c}"
        print(f"  FUZZ {nm} QCOM140F->{c} (base2) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: surya SPI1 line expectation 27265->27266\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
