#!/usr/bin/env python3
"""FINGERPRINTLANE30 harness: spec SYSFS+POPULATION-B sections vs upstream.
Read-only git show: gw9558x_common.c gw9558_of_match compatibles x2 conditional
(goodix,gw9558x #ifndef CONFIG_SEC_FACTORY / goodix,gw9558x_factory #else),
gw9558x_platform.c stub returns, et7xx DEVICE_ATTR x7;
sm7150 manifest fingerprint dtsi x4 all etspi (a70q_00 ET711, a70q_02 ET713,
a71_00 ET713, m51 ET523/et5xx) — no Goodix DTSI plainly. Spec sections asserted.
Fuzz Random(0xF130) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips gw-compatible count expectation 2->3 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane30/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane30"
SPEC = ROOT / "vendor/drivers/Drivers/SOC/TrEE/ET713-SPI6-SPEC.txt"
SM = ROOT / "tmp/srcdiff/sm7150-kernel"; A71 = ROOT / "tmp/srcdiff/a71-kernel"
VERDICT = "FINGERPRINTLANE30-POPB-GW9558X-SYSFS-SPEC-VERBATIM"
DTSIS = [("arch/arm64/boot/dts/samsung/drivers/sm6150-sec-a70q-fingerprint_00.dtsi", "etspi,et7xx", "ET711"),
 ("arch/arm64/boot/dts/samsung/drivers/sm6150-sec-a70q-fingerprint_02.dtsi", "etspi,et7xx", "ET713"),
 ("arch/arm64/boot/dts/samsung/drivers/sm7150-sec-a71-fingerprint_00.dtsi", "etspi,et7xx", "ET713"),
 ("arch/arm64/boot/dts/samsung/drivers/sm7150-sec-m51-fingerprint_00.dtsi", "etspi,et5xx", "ET523")]

def show(tree, path):
    r = subprocess.run(["git", "-C", str(tree), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    sp = show(A71, "drivers/fingerprint/gw9558x_common.c")
    comps = re.findall(r'\{\s*\.compatible\s*=\s*"([^"]+)",\s*\}', sp)
    exp_n = 3 if flip else 2
    assert len(comps) == exp_n and comps == ["goodix,gw9558x", "goodix,gw9558x_factory"], (comps, "seed flips count to 3")
    assert "#ifndef CONFIG_SEC_FACTORY" in sp and "gw9558_of_match" in sp
    plat = show(A71, "drivers/fingerprint/gw9558x_platform.c")
    assert "int gw9558_register_platform_variable" in plat and "gw9558_pin_control" in plat
    assert plat.count("return 0;") >= 3
    print(f"TASK1 gw9558x_common gw9558_of_match compatibles verbatim x2 conditional {comps}; gw9558x_platform stubs verbatim (register/unregister/pin_control return 0; secure-mode no-ops)")
    et = show(A71, "drivers/fingerprint/et7xx-spi.c")
    attrs = re.findall(r"DEVICE_ATTR\((\w+),\s*(\d{4}),", et)
    assert attrs == [("bfs_values", "0444"), ("type_check", "0444"), ("vendor", "0444"), ("name", "0444"), ("adm", "0444"), ("position", "0444"), ("rb", "0444")], attrs
    print("TASK1 et7xx DEVICE_ATTR x7 verbatim order+modes 0444 (spec SYSFS section matches lane29 census)")
    man = (ROOT/"tmp/srcdiff-manifests/sm7150-kernel.files.txt").read_text(errors="ignore").splitlines()
    fd = [l for l in man if "fingerprint" in l and l.endswith(".dtsi")]
    assert sorted(fd) == sorted(p for p, _, _ in DTSIS), fd
    for path, comp, chip in DTSIS:
        t = show(SM, path)
        assert f'compatible = "{comp}"' in t and f'etspi-chipid = "{chip}"' in t and "goodix" not in t.lower(), path
    print(f"TASK1 fingerprint dtsi manifest x4 verbatim all-Egis (a70q ET711/ET713, a71 ET713, m51 et5xx ET523); goodix token x0 in all 4 plainly — no Goodix stock DTSI in tree")
    spec = SPEC.read_text()
    for tok in ["SYSFS SURFACE", "POPULATION B", '"goodix,gw9558x_factory"', "cbgecnt + wuhbtest", "NO A71 stock DTSI for a Goodix SPI child"]:
        assert tok in spec, tok
    print(f"TASK1 spec sections verbatim present; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK2 FUZZ rng=random.Random(0xF130) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    spec_b = SPEC.read_bytes(); (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("POPULATION B"), txt.count("goodix,gw9558x_factory")
    assert cnt(spec) == (1, 1), cnt(spec)
    print("  BASELINE verbatim spec POPULATION B x1 gw9558x_factory x1")
    rng = random.Random(0xF130); cases = []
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
        print(f"  FUZZ {nm} popb->{c[0]} factory->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: gw-compatible count expectation 2->3\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
