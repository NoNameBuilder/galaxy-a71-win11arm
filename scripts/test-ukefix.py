#!/usr/bin/env python3
"""UKEFIX harness (stdlib only).

Modes:
  live   : tmp/phase-ukefix/uke present (port1+port2+wiring applied) ->
           assert INF/BCR-GDSC/TLMM tokens + call chains in PATCHED sources.
  static : clone absent (post-cleanup) -> assert tokens in patch text
           (patches/uke-wiring-fix.patch added/context lines). Mode printed.
  --seed : copy wiring patch into tmp/phase-ukefix/, mutate the added INF
           token SUBSYS_SEC07150 -> SUBSYS_SEC07151 in the copy, re-run the
           static checks against it -> INF-SUBSYS check must FAIL (exit 1).
           Also reverts-hunk equivalent: seed deletes the +SUBSYS line.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches" / "uke-wiring-fix.patch"
CLONE = ROOT / "tmp" / "phase-ukefix" / "uke"
UFS = CLONE / "drivers" / "uke-ufs"
SEED = ROOT / "tmp" / "phase-ukefix" / "seed-wiring.patch"
DSL = ROOT / "acpi" / "merged7" / "a71-merged7.dsl"
results = []

def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())

def added(text):
    return "\n".join(l[1:] for l in text.splitlines()
                     if l.startswith("+") and not l.startswith("+++"))

def read(p):
    return p.read_text(errors="ignore") if p.is_file() else ""

def run(patch_text, live, label):
    a = added(patch_text)
    check("patch-exists", PATCH.is_file(), f"({label})")
    # INF (POSITIVE): added model lines, exact sister-Moorea VEN_QCOM&DEV form.
    check("INF-added-SUBSYS_SEC07150",
          r"ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150" in a)
    check("INF-added-REV_0001",
          r"ACPI\VEN_QCOM&DEV_24A5&REV_0001" in a)
    check("INF-plain-QCOM24A5-retained", r"ACPI\QCOM24A5" in patch_text)
    check("INF-UKE0001-retained", r"ACPI\UKE0001" in patch_text)
    # BCR/GDSC (NEGATIVE): defines stay in tree, no fake MMIO poke added.
    check("BCR-GDSC-defines-present",
          "UFS_SM7150_GCC_UFS_PHY_BCR_OFF" in patch_text
          and "0x77000u" in patch_text
          and "UFS_SM7150_GCC_UFS_PHY_GDSC_OFF" in patch_text
          and "0x77004u" in patch_text)
    check("BCR-GDSC-NEGATIVE-comment", "UKEFIX NEGATIVE" in a
          and "MmioBase+0x77000" in a)
    check("no-GCC-RegWrite-added",
          "UkeUfsRegWrite(Ext, UFS_SM7150_GCC" not in a)
    # TLMM119 (NEGATIVE): stub + callsite stay, no KMDF GPIO send added.
    check("TLMM-NEGATIVE-comment", "UKEFIX NEGATIVE" in a
          and "GpioIo{119}" in a)
    check("TLMM-stub-return-FALSE-context", "return FALSE" in patch_text
          and "UkeUfsSm7150DeviceResetPulse" in patch_text)
    check("TLMM-callsite-context",
          "(VOID)UkeUfsSm7150DeviceResetPulse(Ext);" in patch_text)
    check("no-GPIO-send-added",
          "WdfIoTargetSendIoctlSynchronously" not in a
          and "IOCTL_GPIO_WRITE_PINS," not in a.replace(" ", ""))
    check("delay-primitive-named", "StorPortStallExecution" in a
          or "StorPortStallExecution" in patch_text)
    if not live:
        return
    hw_h = read(UFS / "src" / "uke_ufs_hw.h")
    hwinit = read(UFS / "src" / "uke_ufs_hwinit.c")
    storport = read(UFS / "src" / "uke_ufs_storport.c")
    ufs_h = read(UFS / "src" / "uke_ufs.h")
    inf = read(UFS / "uke_ufs.inf")
    build_py = read(UFS / "build.py")
    kbd = read(CLONE / "drivers" / "uke-kbd" / "src" / "uke_kbd.c")
    check("live-INF-4-model-lines",
          all(t in inf for t in [r"ACPI\UKE0001", r"ACPI\QCOM24A5",
              r"ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150",
              r"ACPI\VEN_QCOM&DEV_24A5&REV_0001"])
          and inf.index(r"&SUBSYS_SEC07150") > inf.index(r"ACPI\QCOM24A5"))
    check("live-hw.h-BCR/GDSC/TLMM-defines",
          "0x77000u" in hw_h and "0x77004u" in hw_h
          and "DEVICE_RESET_TLMM_PIN 119u" in hw_h)
    check("live-callchain-InitController-from-storport",
          len(re.findall(r"UkeUfsInitController\(e?xt, (?:FALSE|TRUE)\)", storport)) >= 2
          and "BOOLEAN UkeUfsInitController" in hwinit)
    check("live-callchain-PhyPowerUp-in-InitController",
          "if (!UkeUfsSm7150PhyPowerUp(Ext))" in hwinit
          and "static BOOLEAN UkeUfsSm7150PhyPowerUp" in hwinit
          and "UFS_QCOM_CFG1_PHY_SOFT_RESET" in hwinit)
    check("live-callchain-DeviceResetPulse-in-InitController",
          "(VOID)UkeUfsSm7150DeviceResetPulse(Ext);" in hwinit)
    m = re.search(r"UkeUfsSm7150DeviceResetPulse.*?\{.*?\}", hwinit, re.S)
    check("live-stub-body-return-FALSE-no-toggle",
          m is not None and "return FALSE" in m.group(0)
          and "IOCTL_GPIO" not in m.group(0))
    check("live-no-GCC-poke-in-hwinit",
          "UkeUfsRegWrite(Ext, UFS_SM7150_GCC" not in hwinit)
    check("live-RegWrite-unchecked-offset",
          "(PUCHAR)Ext->MmioBase + Offset" in ufs_h)
    check("live-StorPortInitialize-only-framework",
          "StorPortInitialize(DriverObject" in storport
          and "WdfIoTargetCreate" not in storport)
    check("live-build-imports-storport-only",
          "== ['storport.sys']" in build_py)
    check("live-KMDF-GPIO-precedent-elsewhere",
          "IOCTL_GPIO_WRITE_PINS" in kbd and "WdfIoTarget" in kbd)
    check("live-delay-StorPortStallExecution",
          hwinit.count("StorPortStallExecution(") >= 5)
    dsl = read(DSL)
    blk = ""
    m2 = re.search(r"Device \(UFS0\)(.*?)\n        Device \(", dsl, re.S)
    if m2:
        blk = m2.group(1)
    check("live-DSL-UFS0-SUB-GpioIo119-noHRV",
          "Alias (\\_SB.PSUB, _SUB)" in blk and "{ 119 }" in blk
          and "_HRV" not in blk and 'Name (PSUB, "SEC07150")' in dsl)

def finish():
    passed = sum(1 for _, ok in results if ok)
    print(f"RESULT {'PASS' if passed == len(results) else 'FAIL'} {passed}/{len(results)}")
    return 0 if passed == len(results) else 1

def main():
    patch_text = read(PATCH)
    if "--seed" in sys.argv:
        SEED.parent.mkdir(parents=True, exist_ok=True)
        # revert-one-hunk equivalent: drop the added SUBSYS INF line
        lines = [l for l in patch_text.splitlines()
                 if r"&SUBSYS_SEC07150" not in l or not l.startswith("+")]
        SEED.write_text("\n".join(lines) + "\n")
        print("SEED dropped added +SUBSYS_SEC07150 INF line in tmp copy", SEED)
        run(SEED.read_text(errors="ignore"), False, "seed-static")
        SEED.unlink(missing_ok=True)
        return finish()
    if UFS.is_dir():
        print("MODE live (patched clone present: tmp/phase-ukefix/uke)")
        run(patch_text, True, "live")
    else:
        print("MODE static (clone absent, patch-text tokens; stated post-cleanup mode)")
        run(patch_text, False, "static")
    return finish()

if __name__ == "__main__":
    sys.exit(main())
