#!/usr/bin/env python3
"""FINGERPRINTLANE26 harness: Goodix TA SPI mechanism appended to ET713 spec.
Pins fingerpr.mbn live census: gf_spi/qsee_spi runs x20; symbols counter
qsee_spi_write3/full_duplex3/open1-x2/close1-x2/open1/close1 + gf_spi_write2/
read2/init1; GF_ERROR_SPI distinct x9 (+milan_bus report runs x2); spidev/
devcfg//dev/gpio ASCII runs x0. BL devcfg key tokens from lane16 log.
Spec section asserted verbatim tokens; spec sha pinned. No INF/ACPI edit.
Fuzz Random(0xF126) mutated scratch mbn-prefix copies <=2s/case, baseline verbatim.
Seed --seed flips gf_spi-run expectation 20->21 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane26/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, re, shutil, sys, time, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane26"
MBN = ROOT / "vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn"
SPEC = ROOT / "vendor/drivers/Drivers/SOC/TrEE/ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE26-TA-QSEE-SPI-GFSPI20-SPEC-APPENDED"
SYMS = {"qsee_spi_write": 3, "qsee_spi_full_duplex": 3, "qsee_spi_open1": 2, "qsee_spi_close1": 2,
        "gf_spi_write": 2, "gf_spi_read": 2, "qsee_spi_open": 1, "qsee_spi_close": 1, "gf_spi_init": 1}
ERRS9 = ["GF_ERROR_SPI_TRANSFER_ERROR", "GF_ERROR_SPI_GENERAL_ERROR", "GF_ERROR_SPI_IRQ_HANDLE",
 "GF_ERROR_SPI_RAW_DATA_CRC_FAILED", "GF_ERROR_SPI_RAW_DATA_BUF_BUSY", "GF_ERROR_SPI_FW_CFG_DATA_ERROR",
 "GF_ERROR_SPI_FW_DOWNLOAD_FAILED", "GF_ERROR_SPI_CFG_DOWNLOAD_FAILED", "GF_ERROR_SPI_COMMUNICATION"]

def check_live(flip=False):
    b = MBN.read_bytes()
    R = [(m.start(), m.group().decode()) for m in re.finditer(rb"[ -~]{4,}", b)]
    gfs = [(o, s) for o, s in R if "gf_spi" in s.lower() or "qsee_spi" in s.lower()]
    exp_n = 21 if flip else 20
    assert len(gfs) == exp_n, f"gf_spi/qsee_spi runs {len(gfs)} baseline20 (seed flips)"
    syms = collections.Counter()
    for _, s in gfs:
        for sym in re.findall(r"qsee_spi_\w+|gf_spi_\w+", s): syms[sym] += 1
    assert dict(syms) == SYMS, dict(syms)
    errs = sorted({s for _, s in R if re.fullmatch(r"GF_ERROR_SPI_\w+", s)})
    assert errs == sorted(ERRS9), errs
    milan = [s for _, s in R if "milan_bus" in s and "GF_ERROR_SPI" in s]
    assert len(milan) == 2, milan
    for kw in ("spidev", "devcfg", "/dev/", "gpio"):
        assert not [s for _, s in R if kw in s.lower()], kw
    print(f"TASK1 fingerpr.mbn census verbatim: gf_spi/qsee_spi runs x20 symbols {SYMS}; GF_ERROR_SPI distinct x9 {sorted(ERRS9)} + milan_bus report x2; spidev/devcfg//dev/gpio runs x0")
    bl = (ROOT/"logs/phase-fingerprintlane16-blscan.log").read_text(errors="ignore")
    for tok in ("fingerprint_qsee_spidev_id", "fingerprint_qsee_spidev_speed", "fingerprint_oem_config_enable", "fingerprint_oem_str"):
        assert tok in bl, tok
    spec = SPEC.read_text()
    for tok in ["qsee_spi_open1", "qsee_spi_full_duplex", "gf_spi_init", "GF_ERROR_SPI_RAW_DATA_CRC_FAILED",
                "fingerprint_qsee_spidev_id", "milan_bus", "lane26"]:
        assert tok in spec, tok
    print(f"TASK1 spec TA section verbatim tokens present; devcfg key tokens in lane16 BL log x4; spec sha={hashlib.sha256(SPEC.read_bytes()).hexdigest()[:8]}")
    print("TASK1 mechanism plainly: Goodix TA reaches SPI via TZ qsee_spi_* service (gf_spi wrapper); bus id/speed selection TZ-platform/devcfg-side, numeric values unknown host-side; ET713 etspi-* params must not be reused for Goodix units (spec states this)")
    print("TASK2 FUZZ rng=random.Random(0xF126) mutated scratch fingerpr.mbn-prefix copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    def cnt(bb):
        rr = [m.group().decode() for m in re.finditer(rb"[ -~]{4,}", bb)]
        return len([s for s in rr if "gf_spi" in s.lower() or "qsee_spi" in s.lower()])
    assert cnt(b) == 20
    print("  BASELINE verbatim fingerpr.mbn gf/qsee_spi runs x20")
    rng = random.Random(0xF126); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(64*1024, len(b))]))
    for i in range(6):
        mm = bytearray(b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c <= 25, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} gfruns->{c} (base20) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: gf_spi-run expectation 20->21\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
