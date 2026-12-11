#!/usr/bin/env python3
"""GCCBCR harness (stdlib only).

Live mode (clone present at tmp/phase-gccbcr/uke, port1+port2+gccbcr applied):
  asserts MMIO inventory counts, BCR/GDSC defines removed, verdict-B
  tokens, single mapped base, PhyPowerUp reachability, merged7 _CRS.
Static mode (clone deleted): asserts the same verdict tokens in
  patches/uke-gccbcr-fix.patch + acpi/GCCBCR-AUDIT.md (+ merged7 DSL).
--seed: reintroduces a flipped BCR offset define (0x77000u -> 0x77001u)
  in a tmp copy -> must FAIL (exit 1).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLONE = ROOT / "tmp/phase-gccbcr/uke"
SRC = CLONE / "drivers/uke-ufs/src"
PATCH = ROOT / "patches/uke-gccbcr-fix.patch"
AUDIT = ROOT / "acpi/GCCBCR-AUDIT.md"
DSL = ROOT / "acpi/merged7/a71-merged7.dsl"

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())


def code_text(text):
    """Drop whole-line comments so comment mentions don't count as calls."""
    return "\n".join(
        ln for ln in text.splitlines()
        if not ln.strip().startswith(("*", "/*"))
    )


def read(p):
    return p.read_text(errors="ignore") if p.exists() else ""


def gcc_defines(text):
    return re.findall(r"^#define\s+\w*(?:BCR|GDSC)\w*", text, re.M)


def live_checks(hw_h_override=None):
    hw_h = hw_h_override if hw_h_override is not None else read(SRC / "uke_ufs_hw.h")
    hwinit = read(SRC / "uke_ufs_hwinit.c")
    storport = read(SRC / "uke_ufs_storport.c")
    ufs_h = read(SRC / "uke_ufs.h")

    check("BCR/GDSC-defines-removed", gcc_defines(hw_h) == [],
          f"(found={gcc_defines(hw_h)})")
    check("verdict-B-token-hw.h", "GCCBCR verdict B" in hw_h)
    check("verdict-B-token-hwinit", "GCCBCR verdict B" in hwinit)
    all_code = "\n".join(code_text(read(f)) for f in SRC.glob("*") if f.is_file())
    check("no-RegWrite-0x77000-code",
          not re.search(r"UkeUfsRegWrite\s*\([^)]*0x77000", all_code))
    check("unchecked-MmioBase+Offset-wrap",
          "(PUCHAR)Ext->MmioBase + Offset" in ufs_h)
    check("StorPortGetDeviceBase-count==1",
          len(re.findall(r"StorPortGetDeviceBase\s*\(", code_text(storport))) == 1)
    check("MmMapIoSpace-count==0-in-uke-ufs",
          len(re.findall(r"MmMapIoSpace\w*\s*\(", all_code)) == 0)
    check("MmioBase-assignments==1",
          len(re.findall(r"Ext->MmioBase =", code_text(storport))) == 1)
    n_read = len(re.findall(r"UkeUfsRegRead\s*\(", all_code))
    n_write = len(re.findall(r"UkeUfsRegWrite\s*\(", all_code))
    check("RegRead-inventory==55", n_read == 55, f"(got {n_read})")
    check("RegWrite-inventory==55", n_write == 55, f"(got {n_write})")
    check("PhyPowerUp-def+call",
          len(re.findall(r"UkeUfsSm7150PhyPowerUp\s*\(", code_text(hwinit))) == 2)
    check("PhyCal-entries==63",
          len(re.findall(r"\{(0x[0-9A-Fa-f]+)u,\s*0x", hwinit)) == 63)
    check("vendor-clocks-via-UIC-DME",
          "UFS_MIB_QCOM_VS_CORECLKCTRL" in hwinit and "UkeUfsDmeSet" in hwinit)
    arb = read(CLONE / "drivers/common/include/uke/soc_arb_if.h")
    check("ADR-003-uke-ufs-never-soc-arb",
          "uke-ufs NEVER depends on or calls uke-soc-arb.sys (ADR-003)" in arb)
    dsl = read(DSL)
    seg = dsl[dsl.find("Device (UFS0)"):dsl.find("Device (UFS0)") + 1200]
    check("merged7-UFS0-CRS-quote",
          "Memory32Fixed (ReadWrite, 0x01D84000, 0x00014000)" in seg)
    check("merged7-UFS0-no-GCC-range",
          "0x177000" not in seg and "0x100000" not in seg
          and "0x00177000" not in seg)


def static_checks(patch_override=None):
    patch = patch_override if patch_override is not None else read(PATCH)
    audit = read(AUDIT)
    check("patch-removes-BCR-define",
          "-#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u" in patch)
    check("patch-removes-GDSC-define",
          "-#define UFS_SM7150_GCC_UFS_PHY_GDSC_OFF 0x77004u" in patch)
    check("patch-no-added-GCC-define",
          not re.search(r"^\+#define\s+\w*(?:BCR|GDSC)\w*", patch, re.M))
    check("patch-verdict-B-token", "GCCBCR verdict B" in patch)
    check("patch-firmware-owned-token", "firmware" in patch.lower())
    check("audit-verdict-B", "option b" in audit.lower() and "firmware-owned" in audit.lower())
    check("audit-GDSC-PA", "0x177004" in audit)
    check("audit-GCC-base", "0x100000" in audit)
    check("audit-CRS-quote", "0x01D84000" in audit and "0x00014000" in audit)
    check("audit-options-A-B-C",
          all(t in audit for t in ("Option A", "Option B", "Option C")))
    dsl = read(DSL)
    check("merged7-UFS0-CRS-quote-static",
          "Memory32Fixed (ReadWrite, 0x01D84000, 0x00014000)" in dsl)


def report(mode):
    passed = sum(1 for _, ok in results if ok)
    print(f"MODE {mode}: PASS {passed}/{len(results)}"
          if passed == len(results) else
          f"MODE {mode}: FAIL {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


def main():
    seed = "--seed" in sys.argv
    live = SRC.exists()
    if seed:
        if live:
            text = read(SRC / "uke_ufs_hw.h")
            flipped = text + "\n#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77001u /* SEED flipped 0x77000 */\n"
            seed_copy = ROOT / "tmp/phase-gccbcr/seed-hw.h"
            seed_copy.parent.mkdir(parents=True, exist_ok=True)
            seed_copy.write_text(flipped)
            print("SEED: flipped BCR define 0x77000u->0x77001u reintroduced in", seed_copy)
            live_checks(hw_h_override=flipped)
            return report("seed-live")
        patch = read(PATCH)
        flipped_patch = patch + "\n+#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77001u /* SEED */\n"
        print("SEED: flipped BCR define appended to patch copy")
        static_checks(patch_override=flipped_patch)
        return report("seed-static")
    if live:
        live_checks()
        return report("live")
    static_checks()
    return report("static (clone absent; patch/audit/DSL tokens)")


if __name__ == "__main__":
    sys.exit(main())
