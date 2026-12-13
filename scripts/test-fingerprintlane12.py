#!/usr/bin/env python3
"""FINGERPRINTLANE12 harness: stock A71 fingerprint DTSI (sm7150-kernel HEAD via
read-only `git show`, single-file fetch per standing order) vs project merged9 SP07.
Pins: etspi@0 compatible etspi,et7xx chipid ET713 modelinfo A715 gpio58 rst,
pm6150l_l7 3.3V, spi@0xa80000; board r00 includes fingerprint_00; sdmmagpie-qupv3
SE6 node base/len/IRQ353; et7xx-spi of_match etspi,et7xx. DISCREPANCY PROVEN:
merged9 SP07 IRQ385 != stock GIC_SPI353 (base/len match).
Fuzz Random(0xF112) mutated scratch fetched-dtsi copies <=2s/case, baseline verbatim.
Seed --seed flips stock-IRQ expectation 353->354 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane12/ only, removed all modes. No audit doc."""
import pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane12"
SM = ROOT / "tmp/srcdiff/sm7150-kernel"
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
VERDICT = "FINGERPRINTLANE12-ET713-SE6-A80000-IRQ353-VS-MERGED9-SP07-385-MISMATCH"
DTSI = "arch/arm64/boot/dts/samsung/drivers/sm7150-sec-a71-fingerprint_00.dtsi"
BOARD = "arch/arm64/boot/dts/samsung/a71/sm7150-sec-a71-eur-r00.dtsi"
QUPV3 = "arch/arm64/boot/dts/qcom/sdmmagpie-qupv3.dtsi"
ET7XX = "drivers/fingerprint/et7xx-spi.c"

def show(tree, path):
    r = subprocess.run(["git", "-C", str(tree), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    dtsi = show(SM, DTSI)
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "fetched.dtsi").write_text(dtsi)
    for s in ['qupv3_se6_spi: spi@0xa80000', 'status = "okay";', 'etspi-spi@0 {',
              'compatible = "etspi,et7xx";', 'reg = <0>;', 'spi-max-frequency = <50000000>;',
              'etspi-chipid = "ET713";', 'etspi-modelinfo = "A715";',
              'etspi-sleepPin = <&tlmm 58 0>;', 'etspi-regulator = "pm6150l_l7";',
              'pins = "gpio58";', 'bias-pull-down;', 'regulator-max-microvolt = <3300000>;',
              'etspi-position = "14.42,0.00,9.10,9.10,14.80,14.80,12.00,12.00,5.00";']:
        assert s in dtsi, f"dtsi missing {s!r}"
    print(f"TASK1 sm7150 fingerprint_00.dtsi ({len(dtsi)}B) verbatim facts: etspi,et7xx ET713/A715 gpio58rst+sleep pm6150l_l7-3.3V spi@0xa80000 50MHz position-string")
    board = show(SM, BOARD)
    assert '#include "../drivers/sm7150-sec-a71-fingerprint_00.dtsi"' in board
    print("TASK1 board sm7150-sec-a71-eur-r00.dtsi includes fingerprint_00.dtsi verbatim (stock A71 uses this node)")
    qup = show(SM, QUPV3)
    m = re.search(r"qupv3_se6_spi: spi@0xa80000 \{(.*?)\n\t\};", qup, re.S)
    assert m, "SE6 node not found"
    seg = m.group(1)
    assert 'compatible = "qcom,spi-geni";' in seg and "reg = <0xa80000 0x4000>;" in seg and "GCC_QUPV3_WRAP1_S0_CLK" in seg
    im = re.search(r"interrupts = <GIC_SPI (\d+) 0>;", seg); assert im, seg
    stock_irq = int(im.group(1))
    exp_irq = 354 if flip else 353
    assert stock_irq == exp_irq, f"stock SE6 IRQ {stock_irq} baseline353 (seed flips to 354)"
    assert "spi-max-frequency = <50000000>;" in seg and 'status = "disabled";' in seg
    print(f"TASK1 sdmmagpie-qupv3 SE6 node verbatim: qcom,spi-geni reg<0xa80000 0x4000> WRAP1_S0 interrupts<GIC_SPI {stock_irq} 0> 50MHz status disabled(stock, fingerprint dtsi sets okay)")
    et = show(SM, ET7XX)
    assert '{ .compatible = "etspi,et7xx",}' in et
    for prop in ["etspi-chipid", "etspi-modelinfo", "etspi-position", "etspi-rb", "etspi-regulator", "etspi-sleepPin"]:
        assert f'"{prop}"' in et, prop
    print("TASK1 et7xx-spi.c of_match { .compatible = \"etspi,et7xx\" } + DT property reads chipid/modelinfo/position/rb/regulator/sleepPin verbatim (driver binds dtsi node)")
    m9 = M9.read_text(errors="ignore").splitlines()
    blk = "\n".join(m9[701:723])
    assert 'Device (SP07)' in blk and 'Name (_HID, "QCOM140F")' in blk and "0x00A80000, 0x00004000" in blk and "{ 385 }" in blk
    print("TASK1 DISCREPANCY PROVEN plainly: merged9 SP07 base0xA80000/len0x4000 MATCH stock SE6, IRQ385 != stock GIC_SPI353 (diff +32); SP07 _UID7 vs stock WRAP1_S0 naming; on-device GENI-SPI driver IRQ routing unknown host-side")
    print("TASK2 FUZZ rng=random.Random(0xF112) mutated scratch fetched-dtsi copies x12 (6 trunc+6 flip), <=2s/case:")
    def cnt(txt): return txt.count("etspi,et7xx"), len(re.findall(r"spi@0xa80000", txt))
    assert cnt(dtsi) == (1, 1)
    print("  BASELINE verbatim fetched dtsi etspi,et7xx x1 spi@0xa80000 x1")
    rng = random.Random(0xF112); cases = []
    for i in range(6): cases.append((f"trunc{i}", dtsi[:rng.randrange(200, len(dtsi))]))
    for i in range(6):
        mm = bytearray(dtsi.encode())
        for _ in range(rng.randrange(1, 5)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", mm.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.dtsi"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} et7xx->{c[0]} se6->{c[1]} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: stock SE6 IRQ expectation 353->354\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
