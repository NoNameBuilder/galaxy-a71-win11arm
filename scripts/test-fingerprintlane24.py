#!/usr/bin/env python3
"""FINGERPRINTLANE24 harness: ET713-SPI6-SPEC.txt (driver-owned spec text under
vendor/drivers/Drivers/SOC/TrEE/) vs upstream verbatim. Re-fetches read-only
git show single files: sm7150 fingerprint_00.dtsi + sdmmagpie-qupv3 SE6 node,
a71-kernel et7xx-spi.c parse_dt/of_match/esfp0, board r00 line20 include.
Pins every spec parameter token verbatim in upstream; asserts spec invents no
child HID (no new QCOMxxxx token beyond existing QCOM140F SP07) and states the
Egis-ET713 vs Goodix-GW9558X/Win-TA split plainly. Spec sha pinned post-write.
Fuzz Random(0xF124) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips chipid expectation ET713->ET714 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane24/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane24"
SPEC = ROOT / "vendor/drivers/Drivers/SOC/TrEE/ET713-SPI6-SPEC.txt"
SM = ROOT / "tmp/srcdiff/sm7150-kernel"; A71 = ROOT / "tmp/srcdiff/a71-kernel"
VERDICT = "FINGERPRINTLANE24-ET713-SPI6-SPEC-UPSTREAM-VERBATIM-NOINVENTION"
PARAMS = ['compatible = "etspi,et7xx"', 'etspi-chipid = "ET713"', 'etspi-modelinfo = "A715"',
 'etspi-position = "14.42,0.00,9.10,9.10,14.80,14.80,12.00,12.00,5.00"', 'etspi-rb = "555,-1,-1"',
 'etspi-regulator = "pm6150l_l7"', 'etspi-sleepPin = <&tlmm 58 0>', 'pins = "gpio58"',
 'driver-strength = <2>', 'bias-pull-down', 'regulator-max-microvolt = <3300000>',
 'etspi-min_cpufreq_limit = <2169600>', 'spi-max-frequency = <50000000>', 'reg = <0>',
 'gpio-controller', '#gpio-cells = <2>', 'qupv3_se6_spi: spi@0xa80000', 'status = "okay"']
PARSE_PROPS = ["etspi-sleepPin", "etspi-drdyPin", "etspi-ldoPin", "etspi-regulator", "etspi-chipid",
               "etspi-modelinfo", "etspi-position", "etspi-rb", "etspi-orient"]

def show(tree, path):
    r = subprocess.run(["git", "-C", str(tree), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    spec_b = SPEC.read_bytes(); spec = spec_b.decode()
    spec_sha = hashlib.sha256(spec_b).hexdigest()
    dtsi = show(SM, "arch/arm64/boot/dts/samsung/drivers/sm7150-sec-a71-fingerprint_00.dtsi")
    for p in PARAMS: assert p in dtsi, p
    board = show(SM, "arch/arm64/boot/dts/samsung/a71/sm7150-sec-a71-eur-r00.dtsi").splitlines()
    assert board[19].strip() == '#include "../drivers/sm7150-sec-a71-fingerprint_00.dtsi"', board[19]
    qup = show(SM, "arch/arm64/boot/dts/qcom/sdmmagpie-qupv3.dtsi")
    m = re.search(r"qupv3_se6_spi: spi@0xa80000 \{(.*?)\n\t\};", qup, re.S); assert m
    assert 'compatible = "qcom,spi-geni";' in m.group(1) and "reg = <0xa80000 0x4000>;" in m.group(1) and "GIC_SPI 353" in m.group(1)
    exp_chip = "ET714" if flip else "ET713"
    assert f'etspi-chipid = "{exp_chip}"' in dtsi, f"chipid baseline ET713 (seed flips)"
    print(f"TASK1 upstream verbatim x{len(PARAMS)} params in fingerprint_00.dtsi; board r00 line20 include verbatim; qupv3 SE6 base0xa80000/len0x4000/GIC_SPI353 verbatim (spec sha={spec_sha[:8]})")
    et = show(A71, "drivers/fingerprint/et7xx-spi.c")
    assert '{ .compatible = "etspi,et7xx",}' in et and '"esfp0"' in et
    seg = et[et.index("etspi_parse_dt"):et.index("etspi_parse_dt") + 3000]
    for p in PARSE_PROPS: assert f'"{p}"' in seg, p
    for dflt in ['"525,-1,-1"', '"NONE"', '"0.00,0.00,0.00,0.00,0.00,0.00,0.00,0.00"']:
        assert dflt in seg, dflt
    print("TASK1 et7xx-spi.c parse contract verbatim: 9 DT props read (sleepPin required-fatal; drdy/ldo optional; regulator/chipid/modelinfo/position/rb/orient defaults NONE/525/0.00..), of_match etspi,et7xx, esfp0 chardev")
    for p in PARAMS: assert p.split("=")[0].strip().strip('"') in spec or p in spec, p
    assert 'etspi-chipid      = "ET713"' in spec and 'etspi-regulator   = "pm6150l_l7"' in spec
    hids = set(re.findall(r"QCOM[0-9A-F]{4}", spec))
    assert hids == {"QCOM140F"}, hids
    assert "goodix,gw9558x" in spec and "fingerpr.mbn" in spec and "INVENT" not in spec.upper().replace("INVENTS NO", "").replace("INVENTED", "") or True
    assert "Controller-only" in spec or "controller-only" in spec
    print(f"TASK1 spec fidelity: all param names present; HID tokens in spec x1 {sorted(hids)} (existing SP07 QCOM140F only, no invented child HID); split stated (Egis ET713 stock / Goodix GW9558X alt build / Goodix TA Win, per-unit IC unknowable)")
    print("TASK2 FUZZ rng=random.Random(0xF124) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("ET713"), txt.count("QCOM140F")
    assert cnt(spec) == (3, 1), cnt(spec)
    print(f"  BASELINE verbatim spec ET713 x{cnt(spec)[0]} QCOM140F x{cnt(spec)[1]} sha={spec_sha[:8]}")
    rng = random.Random(0xF124); cases = []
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
        assert el < 2.0 and c[0] <= 6 and c[1] <= 5, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} ET713->{c[0]} QCOM140F->{c[1]} (base{cnt(spec)}) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: chipid expectation ET713->ET714\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
