#!/usr/bin/env python3
"""Proof harness for patches/uke-ufs-sm7150-port.patch (UKE UFS SM7150 port). Stdlib only.

Method (stated): fresh shallow clone of MuxYang/uke-woa-repository @7051f4a
into tmp/phase-ukeport/harness-clone (removed after run unless --keep-tmp),
`git apply` the port patch (must rc=0), then assert on the patched tree:
  * INF still binds plain ACPI\\QCOM24A5 (and uke_ufs.inf is NOT in the diff);
  * SM7675-specific constants from acpi/UKE-UFS-AUDIT.md are removed or gated
    behind HwMajor>=4 / >=5 branches (CFG1=0xD8 gone, CFG1=0xDC, unconditional
    SYS1CLK=403 / 9007=0x10 / combined-CFG writes gone, BAR_MIN renamed);
  * every new SM7150 constant traced: DT (sm7150.dtsi reg/lanes/freq-table)
    and mainline (ufs-qcom.h/.c, unipro.h) are parsed live from
    /home/signalss/a71-mainline when present and compared to the C defines;
    embedded recorded values are the fallback (WARN) when those trees absent;
  * no SM7675-target strings in the pre-V4 (SM7150-era) branches;
  * brace balance per changed C file (simple counter, comments/strings stripped).
--seed reverts drivers/uke-ufs/src/uke_ufs_hwinit.c to upstream in the tmp
clone (one hunk reverted) and re-runs: checks MUST FAIL (RESULT FAIL, exit 1).
NO Windows driver compile is attempted or claimed: MSVC ARM64/WDK absent here.
Exit 0 PASS / 1 FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches" / "uke-ufs-sm7150-port.patch"
SCRATCH = ROOT / "tmp" / "phase-ukeport"
CLONE = SCRATCH / "harness-clone"
UKE_URL = "https://github.com/MuxYang/uke-woa-repository"
UKE_COMMIT = "7051f4a6b0376fd01fc9b2f9d90ec65c7d826060"
DT = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
QCOM_H = Path("/home/signalss/a71-mainline/linux-mainline/drivers/ufs/host/ufs-qcom.h")
QCOM_C = Path("/home/signalss/a71-mainline/linux-mainline/drivers/ufs/host/ufs-qcom.c")
UNIPRO_H = Path("/home/signalss/a71-mainline/linux-mainline/include/ufs/unipro.h")

# Recorded traced values (DT/mainline @ audit time); fallback when trees absent.
REC = {"lanes": 1, "bar": 0x3000, "core_mhz": 200, "unipro_mhz": 150,
       "cfg0": 0xD8, "cfg1": 0xDC, "hwver": 0xE4, "sync_len_mib": 0x1552,
       "sync_len_val": 0x4A, "equalizer_mib": 0x37, "cyc40_150": 6,
       "userdata5": 32767}

# SM7675-target strings that must not appear in pre-V4 branches (audit S1-S7).
FORBIDDEN_IN_PREV4 = ["UFS_SM7675_SYS1CLK_1US_VAL", "32455424", "61949946",
                      "UFS_QCOM_CFG1_G4_SEL", "0x0FFF0000u) | (UFS_SM7675"]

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


def check_tree(work, seed):
    src = work / "drivers" / "uke-ufs" / "src"
    inf = (work / "drivers" / "uke-ufs" / "uke_ufs.inf").read_text(errors="ignore")
    hw = (src / "uke_ufs_hw.h").read_text(errors="ignore")
    hwinit = (src / "uke_ufs_hwinit.c").read_text(errors="ignore")
    stor = (src / "uke_ufs_storport.c").read_text(errors="ignore")

    # INF: plain QCOM24A5 bind, unchanged by patch.
    qlines = [l.strip() for l in inf.splitlines() if "QCOM24A5" in l and "UkeUfs_Inst" in l]
    ok = (len(qlines) == 1 and qlines[0].endswith(r"ACPI\QCOM24A5")
          and "QCOM24A5&" not in inf and r"ACPI\UKE0001" in inf)
    emit("PASS" if ok else "FAIL", "inf-bind", f"QCOM24A5 lines={qlines} (plain, UKE0001 kept)")
    d = run(["git", "-C", str(work), "diff", "--name-only"])
    changed = d.stdout.split()
    emit("PASS" if "drivers/uke-ufs/uke_ufs.inf" not in changed else "FAIL",
         "inf-unchanged", f"changed files={changed} (INF must be absent)")

    # Traced values: parse DT + mainline live, else recorded fallback.
    traced, live_dt, live_ml = dict(REC), False, False
    if DT.exists():
        live_dt = True
        dt = DT.read_text(errors="ignore")
        m = re.search(r"lanes-per-direction\s*=\s*<(\d+)>", dt)
        if m:
            traced["lanes"] = int(m.group(1))
        m = re.search(r"reg\s*=\s*<0\s+0x01d84000\s+0\s+(0x[0-9a-f]+)>", dt)
        if m:
            traced["bar"] = int(m.group(1), 16)
        m = re.search(r"freq-table-hz\s*=\s*<50000000\s+(\d+)>.*?<37500000\s+(\d+)>", dt, re.S)
        if m:
            traced["core_mhz"], traced["unipro_mhz"] = int(m.group(1)) // 10**6, int(m.group(2)) // 10**6
    if QCOM_H.exists() and QCOM_C.exists() and UNIPRO_H.exists():
        live_ml = True
        qh, qc = QCOM_H.read_text(errors="ignore"), QCOM_C.read_text(errors="ignore")
        uh = UNIPRO_H.read_text(errors="ignore")

        def hval(pat, txt):
            mm = re.search(pat, txt)
            return int(mm.group(1), 0) if mm else None

        for key, pat in [("cfg0", r"REG_UFS_CFG0\s*=\s*(0x[0-9a-fA-F]+)"),
                         ("cfg1", r"REG_UFS_CFG1\s*=\s*(0x[0-9a-fA-F]+)"),
                         ("hwver", r"REG_UFS_HW_VERSION\s*=\s*(0x[0-9a-fA-F]+)"),
                         ("sync_len_mib", r"PA_TX_HSG1_SYNC_LENGTH\s+(0x[0-9a-fA-F]+)"),
                         ("sync_len_val", r"PA_TX_HSG1_SYNC_LENGTH_VAL\s+(0x[0-9a-fA-F]+)"),
                         ("equalizer_mib", r"TX_HS_EQUALIZER\s+(0x[0-9a-fA-F]+)"),
                         ("userdata5", r"DL_AFC1ReqTimeOutVal_Default\s+(\d+)")]:
            v = hval(pat, qh if key != "userdata5" else uh)
            if v is not None:
                traced[key] = v
        m = re.search(r"case UNIPRO_CORE_CLK_FREQ_150_MHZ:\s*\n\s*cycles_in_40ns\s*=\s*(\d+)", qc)
        if m:
            traced["cyc40_150"] = int(m.group(1))
    mode = "LIVE-DT+mainline" if (live_dt and live_ml) else "RECORDED-FALLBACK"
    if not (live_dt and live_ml):
        emit("WARN", "traced-source", f"mode={mode}; DT/mainline tree(s) absent, embedded table used")
    pairs = [("UFS_SM7150_CORE_CLK_MAX_MHZ", traced["core_mhz"]),
             ("UFS_SM7150_UNIPRO_CLK_MAX_MHZ", traced["unipro_mhz"]),
             ("UFS_SM7150_SYS1CLK_1US_VAL", traced["core_mhz"]),
             ("UFS_QCOM_REG_UFS_CFG0", traced["cfg0"]),
             ("UFS_QCOM_REG_UFS_CFG1", traced["cfg1"]),
             ("UFS_QCOM_REG_HW_VERSION", traced["hwver"]),
             ("UFS_QCOM_BAR_MIN_LEN", traced["bar"]),
             ("UFS_MIB_PA_TX_HSG1_SYNC_LENGTH", traced["sync_len_mib"]),
             ("UFS_PA_TX_HSG1_SYNC_LENGTH_VAL", traced["sync_len_val"]),
             ("UFS_MIB_TX_HS_EQUALIZER", traced["equalizer_mib"]),
             ("UFS_QCOM_40NS_CYCLES_150MHZ", traced["cyc40_150"]),
             ("UFS_PA_PWRMODEUSERDATA5_PREV4", traced["userdata5"])]
    bad = [f"{n}={c_define(hw, n)}!={v}" for n, v in pairs if c_define(hw, n) != v]
    emit("PASS" if not bad else "FAIL", "traced-constants",
         f"mode={mode} traced={traced}; mismatches-C={bad}")
    lane_ok = traced["lanes"] == 1 and "Ext->Config.NumLanes = 1u" in hwinit
    emit("PASS" if lane_ok else "FAIL", "traced-lanes",
         f"DT lanes={traced['lanes']} + runtime NumLanes=1 in hwinit: {lane_ok}")

    # SM7675 constants removed-or-gated (audit S1-S7 NONE-list).
    checks = [
        ("cfg1-not-d8", c_define(hw, "UFS_QCOM_REG_UFS_CFG1") != 0xD8
         and "UFS_QCOM_REG_UFS_CFG1      0x00D8" not in hw),
        ("cfg1-g4-old-gone", "UFS_QCOM_CFG1_G4_SEL" not in hw and "UFS_QCOM_CFG1_G4_SEL" not in hwinit),
        ("bar-renamed", "UFS_SM7675_BAR_MIN_LEN" not in hw + stor and "UFS_QCOM_BAR_MIN_LEN" in stor),
        ("sys1clk-gated", "if (Ext->HwMajor >= 4u)" in hwinit
         and slice_between(hwinit, r"W3/S1", r"Telemetry\.Sys1ClkAfter").find("UFS_SM7675_SYS1CLK_1US_VAL")
         > slice_between(hwinit, r"W3/S1", r"Telemetry\.Sys1ClkAfter").find("HwMajor >= 4u") >= 0),
        ("cfg0-g4-gated5", slice_between(hwinit, r"W6/S4", r"Telemetry\.Cfg1After").find("HwMajor >= 5u")
         < slice_between(hwinit, r"W6/S4", r"Telemetry\.Cfg1After").find("UFS_QCOM_CFG0"),),
        ("9007-gated", slice_between(hwinit, r"W5: 9007", r"PA_LOCAL_TX_LCC_ENABLE").find("UFS_MIB_QCOM_VS_CLKDIV_9007")
         > slice_between(hwinit, r"W5: 9007", r"PA_LOCAL_TX_LCC_ENABLE").find("HwMajor >= 4u") >= 0),
        ("coreclk-prev4", "UFS_QCOM_CORECLKCTRL_MASK_PREV4" in hwinit
         and "UFS_QCOM_CORECLKCTRL_DIV_EN" in hwinit and "UFS_SM7150_UNIPRO_CLK_MAX_MHZ" in hwinit),
        ("hwver-read", "UFS_QCOM_REG_HW_VERSION" in hwinit and "Ext->HwMajor" in hwinit
         and "Ext->Telemetry.HwVersion" in hwinit),
        ("prev4-failsafe", "Ext->Config.ReadOnlyMode = 1u" in slice_between(hwinit, r"W13: read HW_VERSION", r"Telemetry\.ConfigFlags")
         and "TODO-NO-SOURCE" in hwinit),
    ]
    for name, ok_ in checks:
        emit("PASS" if ok_ else "FAIL", name, f"{name}={'ok' if ok_ else 'VIOLATED'}")

    # No SM7675-target strings in pre-V4 branches.
    prev4 = slice_between(hwinit, r"W13: read HW_VERSION", r"Telemetry\.ConfigFlags")
    vclk = slice_between(hwinit, r"W4: CORECLKCTRL", r"PA_LOCAL_TX_LCC_ENABLE")
    else_slice = vclk[vclk.find("} else {"):] if "} else {" in vclk else vclk
    hits = [s for s in FORBIDDEN_IN_PREV4 if s in prev4 or s in else_slice]
    emit("PASS" if not hits else "FAIL", "prev4-no-sm7675",
         f"SM7675-target strings in pre-V4 branches: {hits} (asserted list {FORBIDDEN_IN_PREV4})")

    # Brace balance per changed C file.
    for rel in changed:
        if rel.endswith((".c", ".h")):
            bal = brace_balance((work / rel).read_text(errors="ignore"))
            emit("PASS" if bal == 0 else "FAIL", "braces", f"{rel} balance={bal}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true", help="revert hwinit.c hunk in tmp clone (must FAIL)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)
    print("INFO NO Windows driver compile attempted/claimed (no MSVC ARM64/WDK on this Linux host)")
    if not PATCH.exists():
        emit("FAIL", "input", f"patch not found: {PATCH}")
        print("RESULT FAIL"); return 1
    SCRATCH.mkdir(parents=True, exist_ok=True)
    if CLONE.exists():
        shutil.rmtree(CLONE)
    try:
        r = run(["git", "clone", "--depth", "1", UKE_URL, str(CLONE)])
        if r.returncode != 0:
            emit("FAIL", "clone", r.stderr.strip()[-300:]); print("RESULT FAIL"); return 1
        run(["git", "-C", str(CLONE), "checkout", "-q", UKE_COMMIT])
        head = run(["git", "-C", str(CLONE), "rev-parse", "HEAD"]).stdout.strip()
        emit("PASS" if head == UKE_COMMIT else "FAIL", "clone-pin", f"HEAD={head}")
        r = run(["git", "-C", str(CLONE), "apply", "--check", str(PATCH)])
        emit("PASS" if r.returncode == 0 else "FAIL", "apply-check", (r.stderr or "rc=0").strip()[-200:])
        r = run(["git", "-C", str(CLONE), "apply", str(PATCH)])
        emit("PASS" if r.returncode == 0 else "FAIL", "apply", (r.stderr or "rc=0").strip()[-200:])
        if counts["FAIL"]:
            print("RESULT FAIL"); return 1
        if args.seed:
            run(["git", "-C", str(CLONE), "checkout", "--", "drivers/uke-ufs/src/uke_ufs_hwinit.c"])
            print("INFO SEED: reverted hwinit.c hunk to upstream in tmp clone; checks must FAIL")
        check_tree(CLONE, args.seed)
        total = sum(counts.values())
        print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
        if args.seed and counts["FAIL"] == 0:
            emit("FAIL", "seed-detect", "seeded tree unexpectedly PASSED")
        result = "FAIL" if counts["FAIL"] else "PASS"
        if args.seed and counts["FAIL"]:
            print("INFO SEED-DETECTED: seeded tree correctly FAILs (expected)")
        print(f"RESULT {result}")
        return 1 if counts["FAIL"] else 0
    finally:
        if args.keep_tmp:
            print(f"INFO kept tmp clone: {CLONE}")
        elif CLONE.exists():
            shutil.rmtree(CLONE, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
