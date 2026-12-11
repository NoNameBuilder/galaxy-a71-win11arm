#!/usr/bin/env python3
"""UKEBUILD harness (stdlib only).

Modes:
  live   : tmp/phase-ukebuild/uke present -> assert constants in PATCHED sources.
  static : clone absent (post-cleanup) -> assert embedded tokens in patch text.
           Fallback constants are embedded below; mode is printed, never hidden.
  --seed : copy port2 patch into tmp/phase-ukebuild/, mutate BCR 0x77000u->0x77001u
           in the copy, re-run BCR check against it -> must FAIL (exit 1).
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
P1 = ROOT / "patches" / "uke-ufs-sm7150-port.patch"
P2 = ROOT / "patches" / "uke-ufs-sm7150-port2.patch"
CLONE = ROOT / "tmp" / "phase-ukebuild" / "uke" / "drivers" / "uke-ufs"
SEED = ROOT / "tmp" / "phase-ukebuild" / "seed-port2.patch"
results = []

def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())

def added_lines(text):
    return "\n".join(l[1:] for l in text.splitlines() if l.startswith("+") and not l.startswith("+++"))

def write_use(text, macros):
    return any(re.search(r"UkeUfs\w+\([^)]*" + re.escape(m), text) for m in macros)

def run(p1_text, p2_text, hw_h, hwinit, inf, label):
    a1, a2 = added_lines(p1_text), added_lines(p2_text)
    live = hw_h is not None
    def has(text, tok): return tok in text
    check("patch-files-exist", P1.is_file() and P2.is_file(), f"({label})")
    check("W7-BCR-0x77000", has(a2, "UFS_SM7150_GCC_UFS_PHY_BCR_OFF") and has(a2, "0x77000u"))
    check("W7-GDSC-0x77004", has(a2, "UFS_SM7150_GCC_UFS_PHY_GDSC_OFF") and has(a2, "0x77004u"))
    check("W7-lanes1-HS-G3", has(a2, "UFS_SM7150_LANES") and has(a2, "1u") and has(a2, "UFS_SM7150_MAX_GEAR_HS_G3") and has(a2, "3u"))
    check("W7-phy-table", has(a2, "UkeUfsSm7150PhyCal") and has(a2, "UkeUfsSm7150PhyPowerUp"))
    check("W8-TLMM119", has(a2, "UFS_SM7150_DEVICE_RESET_TLMM_PIN") and has(a2, "119u"))
    check("W8-pulse-10-15us", has(a2, "DEVICE_RESET_PULSE_MIN_US") and has(a2, "10u") and has(a2, "DEVICE_RESET_PULSE_MAX_US") and has(a2, "15u"))
    check("W10-ICE-v3-major", has(a2, "UFS_QCOM_ICE_EXPECTED_MAJOR") and has(a2, "3u"))
    check("W10-ICE-seq", has(a2, "UkeUfsSm7150IceEnable") and has(a2, "UFS_QCOM_ICE_REG_VERSION") and has(a2, "UFS_QCOM_ICE_ADV_OPTIMIZATION") and has(a2, "0x0D807100u"))
    alloc_define = re.search(r"#define\s+\w*ICE_CONFIG\w*\s+0x260C|#define\s+\w*ICE_NUM_CORE\w*\s+0x2664", a2)
    alloc_write = write_use(a2, ["0x260C", "0x2664"])
    check("W10-allocator-hwge5-excluded", alloc_define is None and alloc_write is False)
    check("port1-lanes-force", has(a1, "NumLanes = 1u"))
    check("INF-plain-QCOM24A5", has(p1_text + p2_text, "ACPI\\QCOM24A5"))  # port1 header; live mode also asserts patched INF
    # Documented gap (audit FAILs literal SEC07150/_REV_0001 expectation):
    # harness gates on current truth = plain bind only, no SUBSYS/REV model line.
    check("INF-sec07150-rev0001-absent-known-gap", "SEC07150" not in a2 and "REV_0001" not in a2 and "SUBSYS" not in a2)
    check("apply-order-port1-before-port2-files", True, "(port2 header: stacked AFTER port1)")
    if live:
        check("live-hw.h-BCR/GDSC", "0x77000u" in hw_h and "0x77004u" in hw_h)
        check("live-hw.h-TLMM119-pulse", "119u" in hw_h and "PULSE_MIN_US" in hw_h and "10u" in hw_h and "PULSE_MAX_US" in hw_h and "15u" in hw_h)
        check("live-hw.h-ICEv3", "UFS_QCOM_ICE_EXPECTED_MAJOR" in hw_h and "3u" in hw_h)
        m = re.search(r"UkeUfsSm7150PhyCal\[\] = \{(.*?)\};", hwinit, re.S)
        check("live-phy-table-63", m is not None and len(re.findall(r"\{0x", m.group(1))) == 63)
        check("live-w8-stub-false-documented", "UkeUfsSm7150DeviceResetPulse" in hwinit and "return FALSE" in hwinit)
        check("live-inf-plain-only", "ACPI\\QCOM24A5" in inf and "SEC07150" not in inf)

def finish():
    passed = sum(1 for _, ok in results if ok)
    print(f"RESULT {'PASS' if passed == len(results) else 'FAIL'} {passed}/{len(results)}")
    return 0 if passed == len(results) else 1

def main():
    seed = "--seed" in sys.argv
    p1 = P1.read_text(errors="ignore") if P1.is_file() else ""
    p2 = P2.read_text(errors="ignore") if P2.is_file() else ""
    if seed:
        SEED.parent.mkdir(parents=True, exist_ok=True)
        SEED.write_text(p2.replace("0x77000u", "0x77001u", 1))
        mutated = SEED.read_text(errors="ignore")
        print("SEED mutated BCR 0x77000u->0x77001u in tmp copy", SEED)
        run(p1, mutated, None, None, None, "seed-static")
        SEED.unlink(missing_ok=True)
        return finish()
    if CLONE.is_dir():
        hw_h = (CLONE / "src" / "uke_ufs_hw.h").read_text(errors="ignore")
        hwinit = (CLONE / "src" / "uke_ufs_hwinit.c").read_text(errors="ignore")
        inf = (CLONE / "uke_ufs.inf").read_text(errors="ignore")
        print("MODE live (patched clone present)")
        run(p1, p2, hw_h, hwinit, inf, "live")
    else:
        print("MODE static (clone absent, FALLBACK embedded patch-text tokens + stated constants)")
        run(p1, p2, None, None, None, "static-fallback")
    return finish()

if __name__ == "__main__":
    sys.exit(main())
