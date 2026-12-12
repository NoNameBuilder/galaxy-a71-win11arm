#!/usr/bin/env python3
"""Proof harness for patches/uke-ufs-sm7150-port2.patch (stacked on port1).

Stdlib only. Method (stated): fresh shallow clone of
MuxYang/uke-woa-repository @7051f4a into tmp/phase-uke2/harness-clone
(removed after run unless --keep-tmp), `git apply` port1 then port2
(both must rc=0), then assert on the patched tree:
  * every CA-audit FOUND constant (acpi/UKE-TODO-AUDIT.md) present at its
    expected file/function: W7 CFG1 bit1 / PHY tables (36+3+16+8) /
    serdes-start 0x3C00 / PCS-ready 0x3D60 / 1000-1100us / poll
    10us+1000000us / lanes=1 HS-G3 / vregs 62900+18300 / 8 clocks incl
    ICE 75+300MHz / GCC BCR 0x77000 + GDSC 0x77004 (TODO-register);
    W8 TLMM119 + pulse 10/15us + suspend 10000/11000us + stub hook;
    W10 ICE v3 VERSION@0x8 FUSE@0x10 BIST@0x70 mask ADV@0x1000
    |=0x7000 then |=0xd807100, CCAP@0x100 gate, allocator excluded;
  * W7 PHY value sequence re-parsed LIVE from mainline
    phy-qcom-qmp-ufs.c when present (else FIXTURE embedded spots, WARN);
  * port1 items still present (no regression: CFG split, HW_VERSION,
    lanes=1 force, RO fail-safe, CORECLKCTRL/SYS1CLK/9007 gates, W9/W11);
  * INF cosmetic section separated in the patch (after the W14 marker,
    functional INF values unchanged, SM7150 strings present);
  * brace balance per port2-changed C file.
--seed flips ICE ADV optimization 0xd807100 -> 0xd807101 in the tmp
clone copy -> W10 define check MUST FAIL (RESULT FAIL, exit 1).
Fallback: if the clone fails (offline), constants are asserted against
the patch text instead (FIXTURE-FALLBACK, stated in output).
NO Windows driver compile attempted/claimed (no MSVC/WDK on host).
Exit 0 PASS / 1 FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATCH1 = ROOT / "patches" / "uke-ufs-sm7150-port.patch"
PATCH2 = ROOT / "patches" / "uke-ufs-sm7150-port2.patch"
SCRATCH = ROOT / "tmp" / "phase-uke2"
CLONE = SCRATCH / "harness-clone"
UKE_URL = "https://github.com/MuxYang/uke-woa-repository"
UKE_COMMIT = "7051f4a6b0376fd01fc9b2f9d90ec65c7d826060"
ML_PHY = Path("/home/signalss/a71-mainline/linux-mainline/drivers/phy/qualcomm/phy-qcom-qmp-ufs.c")

# Fixture spots (embedded fallback when mainline tree absent; also
# asserted live-mode): (file-offset, value) table entries.
SPOT_ENTRIES = [(0x303C, 0x02), (0x3080, 0xD5), (0x30F0, 0x04),
                (0x3444, 0x04), (0x3708, 0x24), (0x3634, 0x5B),
                (0x3D40, 0x6F), (0x3D38, 0xFF), (0x3DC4, 0x02)]

counts = {"PASS": 0, "FAIL": 0, "WARN": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def c_define(text, name):
    m = re.search(rf"#define\s+{re.escape(name)}\s+(0[xX][0-9a-fA-F]+|\d+)u?\b", text)
    return int(m.group(1), 0) if m else None


def brace_balance(text):
    text = re.sub(r"//[^\n]*", "", text)
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r'"(?:\\.|[^"\\])*"', '""', text)
    text = re.sub(r"'(?:\\.|[^'\\])'", "''", text)
    return text.count("{") - text.count("}")


def slice_between(text, start_pat, end_pat):
    m = re.search(start_pat, text)
    if not m:
        return ""
    e = re.search(end_pat, text[m.end():])
    return text[m.start(): m.end() + e.start()] if e else text[m.start():]


def ml_table_values(phy_text, name):
    m = re.search(rf"{name}\[\] = \{{(.*?)\}};", phy_text, re.S)
    if not m:
        return []
    return [int(v, 16) for _, v in
            re.findall(r"QMP_PHY_INIT_CFG\((\w+),\s*(0x[0-9a-fA-F]+)\)", m.group(1))]


def check_constants(hw, hwinit, inf, patch2_text, mode):
    """Shared checks over (hw.h, hwinit.c, inf) texts. Returns fail count delta."""
    before = counts["FAIL"]

    # --- W7 defines (uke_ufs_hw.h) ---
    w7 = [("UFS_QCOM_CFG1_PHY_SOFT_RESET", 0x2),
          ("UFS_SM7150_PHY_MMIO_OFF", 0x3000),
          ("UFS_SM7150_PHY_END_OFF", 0x3DDC),
          ("UFS_SM7150_PHY_SERDES_START_OFF", 0x3C00),
          ("UFS_SM7150_PHY_PCS_READY_OFF", 0x3D60),
          ("UFS_SM7150_PHY_SERDES_START_MASK", 0x1),
          ("UFS_SM7150_PHY_PCS_READY_MASK", 0x1),
          ("UFS_SM7150_PHY_POLL_STEP_US", 10),
          ("UFS_SM7150_PHY_POLL_TIMEOUT_US", 1000000),
          ("UFS_SM7150_PHY_RESET_MIN_US", 1000),
          ("UFS_SM7150_PHY_RESET_MAX_US", 1100),
          ("UFS_SM7150_LANES", 1),
          ("UFS_SM7150_MAX_GEAR_HS_G3", 3),
          ("UFS_SM7150_VDDA_PHY_UA", 62900),
          ("UFS_SM7150_VDDA_PLL_UA", 18300),
          ("UFS_SM7150_PHY_RATEB_VCO_TUNE_MAP_OFF", 0x30F0),
          ("UFS_SM7150_PHY_RATEB_VCO_TUNE_MAP_VAL", 0x44),
          ("UFS_SM7150_CORE_CLK_MIN_HZ", 50000000),
          ("UFS_SM7150_UNIPRO_CLK_MIN_HZ", 37500000),
          ("UFS_SM7150_ICE_CLK_MIN_HZ", 75000000),
          ("UFS_SM7150_ICE_CLK_MAX_HZ", 300000000),
          ("UFS_SM7150_GCC_UFS_PHY_BCR_OFF", 0x77000),
          ("UFS_SM7150_GCC_UFS_PHY_GDSC_OFF", 0x77004)]
    bad = [f"{n}={c_define(hw, n)}!={v:#x}" for n, v in w7 if c_define(hw, n) != v]
    emit("PASS" if not bad else "FAIL", "W7-defines",
         f"mode={mode} mismatches={bad}")
    clk_names = all(s in hw for s in
                    ["core_clk_ice", "tx_lane0_sync_clk", "rx_lane0_sync_clk",
                     "core_clk_unipro", "bus_aggr_clk", "iface_clk", "ref_clk"])
    emit("PASS" if clk_names else "FAIL", "W7-8clocks",
         "8 clock names (incl core_clk_ice) documented in hw.h")

    # --- W8 defines ---
    w8 = [("UFS_SM7150_DEVICE_RESET_TLMM_PIN", 119),
          ("UFS_SM7150_DEVICE_RESET_PULSE_MIN_US", 10),
          ("UFS_SM7150_DEVICE_RESET_PULSE_MAX_US", 15),
          ("UFS_SM7150_DEVICE_RESET_SUSPEND_MIN_US", 10000),
          ("UFS_SM7150_DEVICE_RESET_SUSPEND_MAX_US", 11000)]
    bad = [f"{n}={c_define(hw, n)}!={v}" for n, v in w8 if c_define(hw, n) != v]
    emit("PASS" if not bad else "FAIL", "W8-defines", f"mismatches={bad}")
    emit("PASS" if "ACTIVE_LOW" in hw else "FAIL", "W8-active-low",
         "TLMM119 ACTIVE_LOW polarity noted in hw.h")

    # --- W10 defines ---
    w10 = [("UFS_SM7150_ICE_MMIO_OFF", 0xC000),
           ("UFS_SM7150_ICE_END_OFF", 0xD004),
           ("UFS_REG_CCAP", 0x100),
           ("UFS_REG_CRYPTOCAP0", 0x104),
           ("UFS_CRYPTO_ALG_AES_XTS", 0x0),
           ("UFS_CRYPTO_KEY_SIZE_256", 0x3),
           ("UFS_QCOM_ICE_REG_VERSION", 0x8),
           ("UFS_QCOM_ICE_REG_FUSE_SETTING", 0x10),
           ("UFS_QCOM_ICE_REG_BIST_STATUS", 0x70),
           ("UFS_QCOM_ICE_REG_ADVANCED_CONTROL", 0x1000),
           ("UFS_QCOM_ICE_VERSION_MAJOR_MASK", 0xFF000000),
           ("UFS_QCOM_ICE_EXPECTED_MAJOR", 3),
           ("UFS_QCOM_ICE_FUSE_MASK", 0x7),
           ("UFS_QCOM_ICE_BIST_STATUS_MASK", 0xF0000000),
           ("UFS_QCOM_ICE_BIST_STEP_US", 50),
           ("UFS_QCOM_ICE_BIST_TIMEOUT_US", 5000),
           ("UFS_QCOM_ICE_ADV_LOW_POWER", 0x7000),
           ("UFS_QCOM_ICE_ADV_OPTIMIZATION", 0x0D807100),
           ("UFS_QCOM_ICE_ADV_DELAY_US", 5)]
    bad = [f"{n}={c_define(hw, n)}!={v:#x}" for n, v in w10 if c_define(hw, n) != v]
    emit("PASS" if not bad else "FAIL", "W10-defines",
         f"mismatches={bad} (seed target: UFS_QCOM_ICE_ADV_OPTIMIZATION)")
    alloc_bad = ("UFS_REG_ICE_CONFIG" in hw or "UFS_REG_ICE_NUM_CORE" in hw)
    emit("PASS" if not alloc_bad else "FAIL", "W10-allocator-excluded",
         "no ICE_CONFIG/NUM_CORE allocator defines in hw.h (hw>=5 excluded)")

    # --- W7 PHY tables in hwinit.c ---
    tbl = slice_between(hwinit, r"UkeUfsSm7150PhyCal\[\]", r"UkeUfsSm7150PhyPowerUp")
    entries = [(int(o, 16), int(v, 16)) for o, v in
               re.findall(r"\{(0x[0-9A-Fa-f]+)u,\s*(0x[0-9A-Fa-f]+)u\}", tbl)]
    emit("PASS" if len(entries) == 63 else "FAIL", "W7-tables-count",
         f"entries={len(entries)} (serdes36+tx3+rx16+pcs8=63)")
    missing = [f"{o:#x}/{v:#x}" for o, v in SPOT_ENTRIES if (o, v) not in entries]
    emit("PASS" if not missing else "FAIL", "W7-tables-spots",
         f"missing spots={missing}")
    vals = [v for _, v in entries]
    if ML_PHY.exists():
        phy = ML_PHY.read_text(errors="ignore")
        want = (ml_table_values(phy, "sdm845_ufsphy_serdes") +
                ml_table_values(phy, "sdm845_ufsphy_tx") +
                ml_table_values(phy, "sm7150_ufsphy_rx") +
                ml_table_values(phy, "sm7150_ufsphy_pcs"))
        emit("PASS" if vals == want else "FAIL", "W7-tables-live-ml",
             f"LIVE-ML sequence match len={len(vals)} vs {len(want)}")
    else:
        emit("WARN", "W7-tables-live-ml",
             "FIXTURE: mainline tree absent, embedded spots only")

    # --- W7 power-up function ---
    f = slice_between(hwinit, r"UkeUfsSm7150PhyPowerUp\(", r"UkeUfsSm7150IceEnable\(")
    need = ["UFS_QCOM_CFG1_PHY_SOFT_RESET", "& ~UFS_QCOM_CFG1_PHY_SOFT_RESET",
            "UFS_SM7150_PHY_RESET_MAX_US", "UkeUfsSm7150PhyCal",
            "UFS_SM7150_PHY_RATEB_VCO_TUNE_MAP_VAL", "HSSeries == 2u",
            "UFS_SM7150_PHY_SERDES_START_OFF", "UFS_SM7150_PHY_PCS_READY_OFF",
            "UFS_SM7150_PHY_POLL_STEP_US", "UFS_SM7150_PHY_POLL_TIMEOUT_US"]
    miss = [s for s in need if s not in f]
    emit("PASS" if not miss else "FAIL", "W7-powerup-fn",
         f"UkeUfsSm7150PhyPowerUp missing={miss}")
    emit("PASS" if "UFS_SM7150_LANES" in hw and "UFS_SM7150_MAX_GEAR_HS_G3" in hw
         else "FAIL", "W7-lanes-hsg3", "lanes=1 + HS-G3 defines present")

    # --- W8 stub + call ---
    stub = slice_between(hwinit, r"W8: device-reset pulse hook", r"BOOLEAN UkeUfsInitController")
    emit("PASS" if stub and "GpioIo" in stub and "return FALSE" in stub
         else "FAIL", "W8-stub",
         "reset-pulse stub documented (no GpioIo in UFS0 _CRS)")
    emit("PASS" if "(VOID)UkeUfsSm7150DeviceResetPulse(Ext)" in hwinit
         and "UkeUfsWaitNopAndDeviceInit" in hwinit else "FAIL", "W8-callsite",
         "stub called pre-DEVICE_INIT; QUERY path retained")

    # --- W10 ICE function ---
    f = slice_between(hwinit, r"W10: ICE v3 enable", r"UkeUfsSm7150DeviceResetPulse\(")
    need = ["UFS_REG_CCAP", "numCaps", "UFS_CRYPTO_ALG_AES_XTS",
            "UFS_CRYPTO_KEY_SIZE_256", "UFS_QCOM_ICE_REG_VERSION",
            "UFS_QCOM_ICE_EXPECTED_MAJOR", "UFS_QCOM_ICE_REG_FUSE_SETTING",
            "UFS_QCOM_ICE_FUSE_MASK", "UFS_QCOM_ICE_ADV_LOW_POWER",
            "UFS_QCOM_ICE_ADV_OPTIMIZATION", "UFS_QCOM_ICE_ADV_DELAY_US",
            "UFS_QCOM_ICE_REG_BIST_STATUS", "UFS_QCOM_ICE_BIST_STATUS_MASK",
            "UFS_QCOM_ICE_BIST_TIMEOUT_US", "0x260C", "hw>=5"]
    miss = [s for s in need if s not in f]
    emit("PASS" if not miss else "FAIL", "W10-ice-fn",
         f"UkeUfsSm7150IceEnable missing={miss} (0x260C/hw>=5 = allocator exclusion note)")

    # --- Call sites in InitController ---
    phy_call = slice_between(hwinit, r"W7-port2", r"W6/S4")
    ice_call = slice_between(hwinit, r"W10-port2", r"UkeUfsDisableAhit\(Ext\);")
    ok = ("UkeUfsSm7150PhyPowerUp(Ext)" in phy_call
          and "UFS_SM7150_PHY_END_OFF" in phy_call and "HwMajor < 4u" in phy_call)
    emit("PASS" if ok else "FAIL", "W7-callsite",
         "PHY power-up called pre-V4, MmioLength-guarded, before W6/HCE")
    ok = ("UkeUfsSm7150IceEnable(Ext)" in ice_call
          and "UFS_SM7150_ICE_END_OFF" in ice_call and "HwMajor < 4u" in ice_call)
    emit("PASS" if ok else "FAIL", "W10-callsite",
         "ICE enable called pre-V4, MmioLength-guarded, at HCE enable")

    # --- Port1 regression (no-regression spots) ---
    p1 = [("UFS_QCOM_REG_UFS_CFG1", 0xDC), ("UFS_QCOM_REG_UFS_CFG0", 0xD8),
          ("UFS_QCOM_REG_HW_VERSION", 0xE4),
          ("UFS_SM7150_CORE_CLK_MAX_MHZ", 200),
          ("UFS_SM7150_UNIPRO_CLK_MAX_MHZ", 150),
          ("UFS_PA_PWRMODEUSERDATA5_PREV4", 0x7FFF)]
    bad = [f"{n}={c_define(hw, n)}!={v:#x}" for n, v in p1 if c_define(hw, n) != v]
    emit("PASS" if not bad else "FAIL", "port1-defines", f"mismatches={bad}")
    p1txt = ["Ext->Config.NumLanes = 1u", "Ext->Config.ReadOnlyMode = 1u",
             "UFS_QCOM_CFG0_G4_SEL", "HwMajor >= 5u", "HwMajor >= 4u",
             "UFS_SM7675_SYS1CLK_1US_VAL", "UFS_PA_PWRMODEUSERDATA5_PREV4",
             "UFS_MIB_PA_TX_HSG1_SYNC_LENGTH"]
    miss = [s for s in p1txt if s not in hwinit and s not in hw]
    emit("PASS" if not miss else "FAIL", "port1-code", f"missing={miss}")

    # --- INF cosmetics + separation in patch text ---
    marker_at = patch2_text.find("W14 COSMETIC ONLY")
    inf_at = patch2_text.find("uke_ufs.inf", marker_at) if marker_at >= 0 else -1
    src_at = patch2_text.find("diff --git a/drivers/uke-ufs/src/")
    ok = marker_at > src_at >= 0 and inf_at > marker_at
    emit("PASS" if ok else "FAIL", "inf-section-separated",
         f"marker@{marker_at} after src-diff@{src_at}, INF diff@{inf_at}")
    ok = ('"UKE SM7150 UFS StorPort Miniport"' in inf
          and '"UKE SM7675 UFS StorPort Miniport"' not in inf
          and '"NumLanes",          0x00010001, 2' in inf
          and '"ReadOnlyMode",      0x00010001, 1' in inf
          and r"ACPI\QCOM24A5" in inf)
    emit("PASS" if ok else "FAIL", "inf-cosmetic-only",
         "SM7150 strings in, SM7675 strings out, functional values untouched")
    return counts["FAIL"] - before


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="flip ICE ADV 0xd807100->0xd807101 in tmp copy (must FAIL)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)
    print("INFO NO Windows driver compile attempted/claimed (no MSVC ARM64/WDK on this Linux host)")
    if not PATCH1.exists() or not PATCH2.exists():
        emit("FAIL", "input", f"patch missing: {PATCH1} / {PATCH2}")
        print("RESULT FAIL"); return 1
    patch2_text = PATCH2.read_text(errors="ignore")
    SCRATCH.mkdir(parents=True, exist_ok=True)
    if CLONE.exists():
        shutil.rmtree(CLONE)
    live = False
    try:
        r = run(["git", "clone", "--depth", "1", UKE_URL, str(CLONE)])
        if r.returncode == 0:
            # Depth-1 clone holds only the branch tip: checkout of the pinned
            # commit fails silently ("reference not found") until fetched.
            run(["git", "-C", str(CLONE), "fetch", "--depth", "1", "origin", UKE_COMMIT])
            run(["git", "-C", str(CLONE), "checkout", "-q", "FETCH_HEAD"])
            head = run(["git", "-C", str(CLONE), "rev-parse", "HEAD"]).stdout.strip()
            emit("PASS" if head == UKE_COMMIT else "FAIL", "clone-pin", f"HEAD={head}")
            r1 = run(["git", "-C", str(CLONE), "apply", "--check", str(PATCH1)])
            r2 = run(["git", "-C", str(CLONE), "apply", str(PATCH1)])
            emit("PASS" if r1.returncode == 0 and r2.returncode == 0 else "FAIL",
                 "apply-port1", f"check+apply rc={r1.returncode}/{r2.returncode} "
                 f"{(r2.stderr or '').strip()[-200:]}")
            r3 = run(["git", "-C", str(CLONE), "apply", "--check", str(PATCH2)])
            r4 = run(["git", "-C", str(CLONE), "apply", str(PATCH2)])
            emit("PASS" if r3.returncode == 0 and r4.returncode == 0 else "FAIL",
                 "apply-port2-stacked", f"check+apply rc={r3.returncode}/{r4.returncode} "
                 f"{(r4.stderr or '').strip()[-200:]}")
            live = counts["FAIL"] == 0
        else:
            emit("WARN", "clone", f"clone failed ({r.stderr.strip()[-200:]}); "
                 "FIXTURE-FALLBACK against patch text")
        if live:
            src = CLONE / "drivers" / "uke-ufs" / "src"
            hw_path = src / "uke_ufs_hw.h"
            hw = hw_path.read_text(errors="ignore")
            hwinit = (src / "uke_ufs_hwinit.c").read_text(errors="ignore")
            inf = (CLONE / "drivers" / "uke-ufs" / "uke_ufs.inf").read_text(errors="ignore")
            if args.seed:
                bad = hw.replace("0x0D807100u", "0x0D807101u")
                assert bad != hw, "seed target missing in hw.h"
                hw_path.write_text(bad)
                hw = bad
                print("INFO SEED: flipped UFS_QCOM_ICE_ADV_OPTIMIZATION "
                      "0x0D807100u -> 0x0D807101u in tmp clone hw.h; checks must FAIL")
            check_constants(hw, hwinit, inf, patch2_text, "LIVE-tree")
            for rel in ["drivers/uke-ufs/src/uke_ufs_hw.h",
                        "drivers/uke-ufs/src/uke_ufs_hwinit.c"]:
                bal = brace_balance((CLONE / rel).read_text(errors="ignore"))
                emit("PASS" if bal == 0 else "FAIL", "braces", f"{rel} balance={bal}")
        else:
            # FIXTURE-FALLBACK: added patch lines carry the new constants.
            added = "\n".join(l[1:] for l in patch2_text.splitlines()
                              if l.startswith("+") and not l.startswith("+++"))
            hw_f = added
            hwinit_f = added
            inf_f = added
            if args.seed:
                hw_f = hw_f.replace("0x0D807100u", "0x0D807101u")
                print("INFO SEED (fallback): flipped 0x0D807100u -> 0x0D807101u "
                      "in patch-text copy; checks must FAIL")
            emit("WARN", "fallback-mode",
                 "FIXTURE-FALLBACK sources: embedded constants vs port2 patch text")
            check_constants(hw_f, hwinit_f, inf_f, patch2_text, "FIXTURE-FALLBACK")
        total = sum(counts.values())
        print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
        if args.seed and counts["FAIL"] == 0:
            emit("FAIL", "seed-detect", "seeded tree unexpectedly PASSED")
        if args.seed and counts["FAIL"]:
            print("INFO SEED-DETECTED: seeded tree correctly FAILs (expected)")
        result = "FAIL" if counts["FAIL"] else "PASS"
        print(f"RESULT {result}")
        return 1 if counts["FAIL"] else 0
    finally:
        if args.keep_tmp:
            print(f"INFO kept tmp clone: {CLONE}")
        elif CLONE.exists():
            shutil.rmtree(CLONE, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
