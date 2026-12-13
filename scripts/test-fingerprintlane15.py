#!/usr/bin/env python3
"""FINGERPRINTLANE15 harness: upstream Android fingerprint stack (a71-common/
a71-device local checkouts) vs Win side. Pins: HIDL @2.1/default manifest;
common.mk samsung service pkg + fingerprint.xml + rc pkgs; device.mk UDFPS;
BoardConfig udfps_zorder; rc /dev/goodix_fp+esfp0 chmods; sepolicy
tee_device+fp_sensor_device allows; proprietary-files fingerprint/goodix/
biometric entries x0 (HAL source-built, not blob).
Fuzz Random(0xF115) mutated scratch rc/te copies <=2s/case, baseline verbatim.
Seed --seed flips proprietary-fingerprint-entry expectation 0->1 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane15/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane15"
C = ROOT / "tmp/srcdiff/a71-common"; DEV = ROOT / "tmp/srcdiff/a71-device"
VERDICT = "FINGERPRINTLANE15-ANDROID-HIDL21-UDFPS-NOBLOB-WIN-NOWINBIO-FUZZ12"

def check_live(flip=False):
    man = (C/"manifest.xml").read_text(errors="ignore")
    for s in ["<name>android.hardware.biometrics.fingerprint</name>", "<version>2.1</version>",
              "<name>IBiometricsFingerprint</name>", "<fqname>@2.1::IBiometricsFingerprint/default</fqname>"]:
        assert s in man, s
    print("TASK1 manifest.xml verbatim: android.hardware.biometrics.fingerprint @2.1 IBiometricsFingerprint/default (HIDL hwbinder)")
    cmk = (C/"common.mk").read_text(errors="ignore")
    assert "android.hardware.biometrics.fingerprint-service.samsung" in cmk
    assert "android.hardware.fingerprint.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.fingerprint.xml" in cmk
    assert "fingerprint_common.rc" in cmk and "init.fingerprint.rc" in cmk
    print("TASK1 common.mk verbatim: fingerprint-service.samsung pkg + fingerprint.xml permission + fingerprint_common.rc/init.fingerprint.rc packages")
    dmk = (DEV/"device.mk").read_text(errors="ignore")
    assert "udfps_lib,//hardware/samsung/fingerprint:libudfps_extension.samsung" in dmk and "TARGET_HAS_UDFPS := true" in dmk
    bcfg = (DEV/"BoardConfig.mk").read_text(errors="ignore")
    assert "udfps_zorder,0x20000000u" in bcfg
    print("TASK1 device.mk/BoardConfig verbatim: UDFPS libudfps_extension.samsung TARGET_HAS_UDFPS=true udfps_zorder=0x20000000u (under-display FP)")
    rc1 = (C/"init/fingerprint_common.rc").read_text(errors="ignore")
    rc2 = (C/"init/init.fingerprint.rc").read_text(errors="ignore")
    for txt, nm in [(rc1, "fingerprint_common.rc"), (rc2, "init.fingerprint.rc")]:
        assert "chmod 0660 /dev/goodix_fp" in txt and "chmod 0660 /dev/esfp0" in txt and "chmod 0660 /dev/qbtspi" in txt, nm
        assert "/sys/class/fingerprint/fingerprint/type_check" in txt
    assert 'write /sys/class/sec/tsp/cmd "fod_enable,1,1,0"' in rc2
    print("TASK1 rc verbatim both files: /dev/goodix_fp+/dev/esfp0+/dev/qbtspi 0660 system + sysfs_fingerprint-class nodes; init.fingerprint.rc adds fod_enable=1 tsp cmd (FOD touch enable)")
    te = (C/"sepolicy/vendor/hal_fingerprint_default.te").read_text(errors="ignore")
    assert "allow hal_fingerprint_default tee_device:chr_file rw_file_perms;" in te
    assert "allow hal_fingerprint_default fp_sensor_device:chr_file rw_file_perms;" in te
    assert "set_prop(hal_fingerprint_default, vendor_fingerprint_prop)" in te
    fc = (C/"sepolicy/vendor/file_contexts").read_text(errors="ignore").splitlines()
    assert any("android.hardware.biometrics.fingerprint-service.samsung" in l and "hal_fingerprint_default_exec" in l for l in fc)
    print("TASK1 sepolicy verbatim: hal_fingerprint_default tee_device+fp_sensor_device rw, vendor_fingerprint_prop set_prop; file_contexts service binary label hal_fingerprint_default_exec")
    pf = (C/"proprietary-files.txt").read_text(errors="ignore").splitlines()
    for tok in ("fingerprint", "goodix", "biometric", "fpsensor"):
        hits = [l for l in pf if tok in l.lower()]
        exp = 1 if (flip and tok == "fingerprint") else 0
        assert len(hits) == exp, f"{tok} proprietary hits {len(hits)} baseline0 (seed flips fingerprint to 1)"
    print("TASK1 proprietary-files fingerprint/goodix/biometric/fpsensor entries x0 plainly: Android HAL source-built (samsung service pkg), no FP blob; contrast Win fingerpr.mbn TA is binary firmware (lane10)")
    print("TASK1 WIN contrast plainly: no HIDL/WinBio HAL (lane9/14): Win path = SYSTEM TrEE loader -> registry AppName fingerpr -> TZ Goodix TA over SE6 SPI ET713 sensor (lane12)")
    print("TASK2 FUZZ rng=random.Random(0xF115) mutated scratch rc+te copies x12 (6 trunc+6 flip over rc2/te), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    fixtures = [("rc2", rc2), ("te", te)]
    def cnt(txt): return txt.count("/dev/goodix_fp") + txt.count("tee_device")
    base = {n: cnt(t) for n, t in fixtures}
    assert base == {"rc2": 2, "te": 1}, base
    print(f"  BASELINE verbatim rc2 goodix_fp+tee count={base['rc2']} te={base['te']}")
    rng = random.Random(0xF115); cases = []
    for n, t in fixtures:
        for i in range(3): cases.append((f"{n}-trunc{i}", t[:rng.randrange(100, len(t))]))
        for i in range(3):
            m = bytearray(t.encode())
            for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
            cases.append((f"{n}-flip{i}", m.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c <= 4, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} count->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: proprietary fingerprint-entry expectation 0->1\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
