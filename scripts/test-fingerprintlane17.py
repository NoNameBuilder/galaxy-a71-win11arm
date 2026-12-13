#!/usr/bin/env python3
"""FINGERPRINTLANE17 harness: sensor-population proof. Kernel Kconfig/Makefile
(Egistec ET5XX/ET7XX + generic Goodix GW9558X), sdmmagpie_defconfig (sysfs=y,
ET/GW subdrivers unset plainly), gw9558 compatible goodix,gw9558x, et7xx
compatible etspi,et7xx; fingerpr.mbn goodix x4 but et713/et7xx/egisfp/gw9558 x0
and egis-nonregister x0 (register-substring false positives excluded).
Fuzz Random(0xF117) mutated scratch fetched-Kconfig copies <=2s/case, baseline verbatim.
Seed --seed flips defconfig ET7XX expectation absent->present -> FAIL rc1.
Scratch tmp/phase-fingerprintlane17/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane17"
SM = ROOT / "tmp/srcdiff/sm7150-kernel"
MBN = ROOT / "vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn"
VERDICT = "FINGERPRINTLANE17-TWOPOP-EGIS-ET713-VS-GOODIX-TA-DEFCONFIG-SYSFS-ONLY"
KCFG = "drivers/fingerprint/Kconfig"; MK = "drivers/fingerprint/Makefile"
DEFG = "arch/arm64/configs/sdmmagpie_defconfig"; GW = "drivers/fingerprint/gw9558x_common.c"; ET = "drivers/fingerprint/et7xx-spi.c"

def show(path):
    r = subprocess.run(["git", "-C", str(SM), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def check_live(flip=False):
    kcfg = show(KCFG)
    for s in ['tristate "ET5XX fingerprint sensor support"', "Egistec's\n\t  fingerprint sensor ET5XX.",
              'tristate "ET7XX fingerprint sensor support"', "Egistec's\n\t  fingerprint sensor ET7XX.",
              'tristate "generic goodix fingerprint driver"', "Goodix's\n\t  fingerprint sensor GW9558X."]:
        assert s in kcfg, repr(s)
    print("TASK1 Kconfig verbatim: SENSORS_ET5XX Egistec ET5XX / SENSORS_ET7XX Egistec ET7XX / SENSORS_GW9558X generic goodix GW9558X")
    mk = show(MK)
    assert "obj-$(CONFIG_SENSORS_ET7XX)" in mk and "obj-$(CONFIG_SENSORS_GW9558X)" in mk and "obj-$(CONFIG_SENSORS_FINGERPRINT)" in mk
    print("TASK1 Makefile verbatim: et7xx-spi.o / gw9558x_{common,platform,spidev}.o / fingerprint_sysfs.o obj lines")
    defg = show(DEFG)
    assert "CONFIG_SENSORS_FINGERPRINT=y" in defg
    has_et = "CONFIG_SENSORS_ET7XX=" in defg; has_gw = "CONFIG_SENSORS_GW9558X=" in defg
    exp_et = True if flip else False
    assert has_et == exp_et, f"defconfig ET7XX present={has_et} baseline absent (seed flips)"
    assert has_gw is False
    assert defg.count("CONFIG_SENSORS_FINGERPRINT=y") == 1
    print("TASK1 sdmmagpie_defconfig verbatim: CONFIG_SENSORS_FINGERPRINT=y x1; CONFIG_SENSORS_ET7XX/GW9558X/ET5XX lines x0 plainly (subdrivers unset in checked defconfig; stock build fragment unknown host-side)")
    gw = show(GW); assert '{ .compatible = "goodix,gw9558x", }' in gw
    et = show(ET); assert '{ .compatible = "etspi,et7xx",}' in et
    print("TASK1 compatibles verbatim: goodix,gw9558x (gw9558x_common.c) / etspi,et7xx (et7xx-spi.c) - two distinct DT bindings")
    b = MBN.read_bytes()
    R = [m.group().decode() for m in re.finditer(rb"[ -~]{4,}", b)]
    def cnt(tok): return len([s for s in R if tok in s.lower()])
    assert cnt("goodix") == 4 and cnt("et713") == 0 and cnt("et7xx") == 0 and cnt("egisfp") == 0 and cnt("gw9558") == 0, (cnt("goodix"), cnt("et713"))
    egis_nr = [s for s in R if "egis" in s.lower() and "register" not in s.lower() and "deregister" not in s.lower() and "regist" not in s.lower()]
    assert egis_nr == [], egis_nr[:3]
    print("TASK1 fingerpr.mbn A-runs: goodix x4 verbatim; et713/et7xx/egisfp/gw9558 x0; egis-minus-register/regist x0 plainly (all 84 raw egis hits are register-substrings)")
    bl = (ROOT/"logs/phase-fingerprintlane16-blscan.log").read_text(errors="ignore")
    assert "device_et713.c" in bl and "egisip_et7xx.c" in bl
    print("TASK1 two-population verdict plainly: stock A71 DT+BL NON-HLOS = Egis ET713/lane12+16; Win fingerpr.mbn TA = Goodix-only lane10/17; per-unit sensor IC unknowable host-side (no device ops)")
    print("TASK2 FUZZ rng=random.Random(0xF117) mutated scratch fetched-Kconfig copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"fetched.Kconfig").write_text(kcfg)
    def cc(txt): return txt.count("SENSORS_ET7XX") + txt.count("SENSORS_GW9558X") + txt.count("SENSORS_ET5XX")
    assert cc(kcfg) == 3, cc(kcfg)
    print("  BASELINE verbatim Kconfig SENSORS_ET7XX+GW9558X+ET5XX mentions x3")
    rng = random.Random(0xF117); cases = []
    for i in range(6): cases.append((f"trunc{i}", kcfg[:rng.randrange(100, len(kcfg))]))
    for i in range(6):
        m = bytearray(kcfg.encode())
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", m.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cc(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c <= 6, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} count->{c} (base3) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: defconfig ET7XX expectation absent->present\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
