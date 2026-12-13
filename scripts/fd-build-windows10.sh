#!/usr/bin/env bash
# Windows-variant FD build v10: FD9 stack adjudicated (FD10-PLAN.md):
#   windows-acpi -> mu-sister-sync -> fv-trim-fix -> moorea-fixed-acpi ->
#   memmap-msa -> memmap-fwregions -> memmap-reserved ->
#   memmap-reserved2 -> gic-timer-fix -> memmap-modem (non-fatal attempt)
#   -> memmap-heap-fix -> xhci-input -> dwc3-host (LAST Mu patch).
# dwc3-host ACCEPTED with vendoring (supersedes 2026-12-13 REJECT: stock
# XBL has no XHCI host driver): 5 files staged from $FD10_VENDOR_DWC3
# (default $ROOT/vendor/dwc3-host/Binaries; edk2-sm7150 Rennell SM7125
# .efi pair + Mu-Aloha Kona .inf/.depex; GUIDs XhciPciEmulationDxe
# BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1, XhciDxe
# B7F50E91-A759-412C-ADE4-DCD03E7F7C28). Staging fail-clean pre-copy;
# cp -a after extract-stock-drivers, rechecked under $UEFI pre-build.
# MODE_DG=dg-inert-drop-fvtrim-fix MODE_DE=de-negative-excluded
# Canonical Mu patch: patches/a71pkg-mu-sister-sync.patch ONLY.
# patches/a71pkg-perfect-mu.patch EXCLUDED: same single a71.dsc hunk, same
# removed lines (PcdPlatformBootTimeOut|0 + PcdImageLargeAddressLoad|FALSE
# and their comments); added text differs only in comment prose, no extra
# PCD/function -> NOT strictly superset. Rule: non-superset overlap keeps the
# FD9-proven patch (mu-sister-sync rc0 in FD9 build); never stack both.
# DG (acpi/DISPDXE-AUDIT.md INERT-BLOAT): DisplayReEnabler hunk from
# a71pkg-fv-trim.patch EXCLUDED (that patch file is NOT applied here);
# patches/a71pkg-fv-trim-fix.patch applied instead (comment-only documented
# omission, zero INF lines) -> DisplayReEnablerDxe absent from FV.
# DE (patches/a71pkg-fv-reclaim.patch header, acpi/FVSIZE-AUDIT.md): verdict
# NEGATIVE, patch file is a zero-hunk placeholder (do not apply); FD9 did NOT
# overflow (FVMAIN 64 B free decompressed, auto-sized; FVMAIN_COMPACT
# 1533952 B free, FD9-REPORT.md) -> no reclaim patch in this stack.
# DSDT source: MERGED6_DSDT env (default $ROOT/acpi/merged6/a71-merged6.dsl);
# MERGED7_DSDT, when set, overrides MERGED6_DSDT (merged7 absent at
# script-write, present at harness time; honored if set for the real build).
# mu-sister-sync right after windows-acpi: disjoint a71.dsc hunks (windows is
# base); PCD asserts run immediately. fv-trim-fix next: files disjoint from mu
# (Include/*.inc vs a71.dsc). xhci-input last: fv-trim-fix -> xhci order holds,
# anchors disjoint (DisplayDxe block vs BdsDxe block + SiliciumPkg.dsc.inc).
# Note: gic-timer-fix anchors on the PcdImageLargeAddressLoad|FALSE line
# mu-sister-sync removes; after mu-sync it applies rc0 with fuzz 1
# (verified in scripts/test-fd10-stack.py mirror dry-run).
# Everything else (moorea-fixed tables, BootShim/DXE/EDK2 build steps) is
# identical to scripts/fd-build-windows9.sh.
# Fresh copy in tmp/phase-fd10/ every run.
# Output: out/SILICIUM_UEFI-windows10.fd. Sources config/a71.env if present
# (already-exported vars win). Fails cleanly naming the missing input.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
SCRATCH="${FD10_SCRATCH:-$ROOT/tmp/phase-fd10}"
UEFI="$SCRATCH/uefi"
WORK="$SCRATCH/work"
PATCH="$ROOT/patches/a71pkg-windows-acpi.patch"
PATCH_MU="$ROOT/patches/a71pkg-mu-sister-sync.patch"
PATCH_FVTRIMFIX="$ROOT/patches/a71pkg-fv-trim-fix.patch"
PATCH_XHCI="$ROOT/patches/a71pkg-xhci-input.patch"
PATCH_DWC3="$ROOT/patches/a71pkg-dwc3-host.patch"
PATCH2="$ROOT/patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA="$ROOT/patches/a71pkg-memmap-msa.patch"
PATCH_FW="$ROOT/patches/a71pkg-memmap-fwregions.patch"
PATCH_RES="$ROOT/patches/a71pkg-memmap-reserved.patch"
PATCH_RES2="$ROOT/patches/a71pkg-memmap-reserved2.patch"
PATCH_MODEM="$ROOT/patches/a71pkg-memmap-modem.patch"
PATCH_GIC="$ROOT/patches/a71pkg-gic-timer-fix.patch"
PATCH_HEAP="$ROOT/patches/memmap-heap-fix.patch"
PATCH_MEMINIT="$ROOT/patches/siliciumpkg-memoryinitpei-conv.patch"
PATCH_UNDER4GB="$ROOT/patches/a71pkg-memmap-under4gb.patch"
PATCH_ALLOCCAP="$ROOT/patches/mde-dxe-alloccap.patch"
MEMMAP_C_REL="Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
# MERGED6_DSL resolved after config/a71.env sourcing below (exported
# MERGED7_DSDT / MERGED6_DSDT win over config, same convention as other vars).
MOOREA_FIXED="$ROOT/acpi/moorea-fixed"

if [ -f config/a71.env ]; then
  while IFS='=' read -r k v; do
    case "$k" in ''|'#'*) continue;; esac
    [ -n "${!k:-}" ] && continue
    export "$k=$v"
  done < config/a71.env
fi

# FD10 DSDT source: MERGED7_DSDT env if set, else MERGED6_DSDT env
# (default merged6 under acpi/).
MERGED6_DSL="${MERGED7_DSDT:-${MERGED6_DSDT:-$ROOT/acpi/merged6/a71-merged6.dsl}}"
FD10_VENDOR_DWC3="${FD10_VENDOR_DWC3:-$ROOT/vendor/dwc3-host/Binaries}"

fail() { echo "BLOCKED: $*"; exit 1; }
[ -f "$PATCH" ] || fail "patch missing: $PATCH"
[ -f "$PATCH_MU" ] || fail "patch missing: $PATCH_MU"
[ -f "$PATCH_FVTRIMFIX" ] || fail "patch missing: $PATCH_FVTRIMFIX"
[ -f "$PATCH_XHCI" ] || fail "patch missing: $PATCH_XHCI"
[ -f "$PATCH_DWC3" ] || fail "patch missing: $PATCH_DWC3"
[ -f "$PATCH2" ] || fail "patch missing: $PATCH2"
[ -f "$PATCH_MSA" ] || fail "patch missing: $PATCH_MSA"
[ -f "$PATCH_FW" ] || fail "patch missing: $PATCH_FW"
[ -f "$PATCH_RES" ] || fail "patch missing: $PATCH_RES"
[ -f "$PATCH_RES2" ] || fail "patch missing: $PATCH_RES2"
[ -f "$PATCH_MODEM" ] || fail "patch missing: $PATCH_MODEM"
[ -f "$PATCH_GIC" ] || fail "patch missing: $PATCH_GIC"
[ -f "$PATCH_HEAP" ] || fail "patch missing: $PATCH_HEAP"
[ -f "$PATCH_UNDER4GB" ] || fail "patch missing: $PATCH_UNDER4GB"
[ -f "$PATCH_ALLOCCAP" ] || fail "patch missing: $PATCH_ALLOCCAP"
command -v patch >/dev/null || fail "patch(1) not found"
[ -f "$MERGED6_DSL" ] || fail "MERGED6_DSDT missing: $MERGED6_DSL (FD10 DSDT source not delivered yet: wait for merge6 lane to land acpi/merged6/a71-merged6.dsl, or set MERGED6_DSDT (or MERGED7_DSDT) to the merged6/merged7 DSL path; to rebuild FD9 unchanged use scripts/fd-build-windows9.sh)"
[ -d "$MOOREA_FIXED" ] || fail "moorea-fixed dir missing: $MOOREA_FIXED"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  [ -f "$MOOREA_FIXED/$t.aml" ] || fail "moorea-fixed AML missing: $MOOREA_FIXED/$t.aml"
done
command -v iasl >/dev/null || fail "iasl not found (needed to compile $MERGED6_DSL)"
# Mu-tree ONLY: no feed packages/tools, no stock-XBL extraction (Mu
# Binaries/a71 already carries the identical stock drivers, verified
# byte-identical 42/42). BaseTools/tools resolve from $SRC/Mu_Basecore.
[ -n "${A71_CLANG_BIN:-}" ] || fail "A71_CLANG_BIN unset (clang/lld-link dir)"
[ -x "$A71_CLANG_BIN/clang" ] || fail "clang missing under $A71_CLANG_BIN"
SRC="${MU_SILICIUM_SRC:-$ROOT/tmp/reference/mu-silicium}"
[ -f "$SRC/Platforms/Samsung/a71Pkg/a71.dsc" ] || fail "a71Pkg absent: set MU_SILICIUM_SRC (searched $SRC)"
[ -f "$SRC/Mu_Basecore/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw missing under $SRC/Mu_Basecore (Mu BaseTools incomplete)"
MU_EDK2_DIR="$SRC/Mu_Basecore"
for sub in MdeModulePkg/Library/BrotliCustomDecompressLib/brotli MdePkg/Library/BaseFdtLib/libfdt SecurityPkg/DeviceSecurity/SpdmLib/libspdm BaseTools/Source/C/BrotliCompress/brotli; do
  [ -d "$SRC/Mu_Basecore/$sub" ] && [ -n "$(ls -A "$SRC/Mu_Basecore/$sub")" ] || fail "Mu submodule empty: $sub (run: git -C $SRC/Mu_Basecore submodule update --init $sub)"
done
[ -f "$SRC/Binaries/a71/QcomPkg/Drivers/UFSDxe/UFSDxe.efi" ] || fail "Mu Binaries UFSDxe missing: $SRC/Binaries/a71/QcomPkg/Drivers/UFSDxe/UFSDxe.efi"
DWC3_VENDOR_REFILL="refill from edk2-porting/edk2-sm7150@b8c0f566... Rennell Dxe/all .efi pair (XhciDxe.efi, XhciPciEmulation.efi->XhciPciEmulationDxe.efi) + Project-Aloha/mu_aloha_platforms@14ef986c... Kona qcom-mtp8250 .inf/.depex (see acpi/DWC3VENDOR-AUDIT.md)"
if [ "${FD10_DWC3:-1}" = "1" ]; then
[ -d "$FD10_VENDOR_DWC3" ] || fail "dwc3-host vendor dir missing: $FD10_VENDOR_DWC3 ($DWC3_VENDOR_REFILL; or set FD10_VENDOR_DWC3)"
for v in "a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf" "a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi" "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf" "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi" "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex"; do
  [ -f "$FD10_VENDOR_DWC3/$v" ] || fail "dwc3-host vendor file missing in staging: $FD10_VENDOR_DWC3/$v ($DWC3_VENDOR_REFILL)"
done
fi
# NOTE: a71 AcpiTables.inf is intentionally absent in SRC. The windows-acpi
# patch creates it (hunk @@ -0,0 +1,19 @@); a pre-existing copy makes that
# patch prepend a second [Defines] block. Post-step assert below catches it.

# Fresh copy (scratch only; guard the rm -rf target before deleting).
case "$SCRATCH" in "$ROOT"/tmp/phase-fd10|"$ROOT"/tmp/phase-fd10prep|"$ROOT"/tmp/phase-fd10prep/*) ;; *) fail "unsafe SCRATCH path: $SCRATCH";; esac
case "$UEFI" in "$SCRATCH"/uefi) ;; *) fail "unsafe UEFI path: $UEFI";; esac
case "$WORK" in "$SCRATCH"/work) ;; *) fail "unsafe WORK path: $WORK";; esac
rm -rf "$UEFI" "$WORK"
mkdir -p "$SCRATCH"
rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"

# Stack order (each step: assert target exists pre-patch, log applied/FAILED).
apply_patch() {
  local label="$1" pf="$2" target_rel="$3" fatal="$4"
  [ -f "$UEFI/$target_rel" ] || fail "pre-patch target missing for $label: $UEFI/$target_rel"
  echo "PATCH $label: applying $(basename "$pf") to $target_rel"
  if patch --batch -p1 -d "$UEFI" -i "$pf"; then
    echo "PATCH $label applied"
  else
    echo "PATCH $label FAILED: $pf"
    if [ "$fatal" = "fatal" ]; then
      fail "cannot apply $pf ($label) to $UEFI"
    fi
    echo "PATCH $label non-fatal: continuing without it (comment-only modem patch)"
    find "$UEFI/Platforms/Samsung/a71Pkg/Library/MemoryMapLib" \( -name '*.rej' -o -name '*.orig' \) -delete 2>/dev/null || true
  fi
}

# 1. FD2 stack base: windows ACPI.
apply_patch windows-acpi "$PATCH" "Platforms/Samsung/a71Pkg/a71.dsc" fatal
[ -f "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf" ] || fail "windows-acpi: AcpiTables.inf not created in copied tree"
[ "$(grep -c 'BASE_NAME' "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf" || true)" = "1" ] || fail "windows-acpi: AcpiTables.inf BASE_NAME count != 1 (pre-existing SRC copy duplicated by creation hunk?)"
# 2. Mu sister sync (a71.dsc PCD overrides -> sister inherited defaults):
# right after windows-acpi (disjoint hunks; windows is the base patch).
# Post-mu-sync the overrides are gone, so effective values are the sister
# defaults: PcdPlatformBootTimeOut=3 (SiliciumPkg.dsc.inc) and
# PcdImageLargeAddressLoad=TRUE (MdeModulePkg.dec). The a71.dsc comment
# block cites both tokens; assert tokens + no active bad overrides +
# inherited defaults in the copied tree, all fail-clean.
apply_patch mu-sister-sync "$PATCH_MU" "Platforms/Samsung/a71Pkg/a71.dsc" fatal
grep -q "PcdPlatformBootTimeOut|3" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "mu-sister-sync: PcdPlatformBootTimeOut|3 missing in a71.dsc (effective BootTimeOut must be 3)"
grep -q "PcdImageLargeAddressLoad|TRUE" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "mu-sister-sync: PcdImageLargeAddressLoad|TRUE missing in a71.dsc (effective ImageLargeAddressLoad must be TRUE)"
if grep -q "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc"; then fail "mu-sister-sync: active PcdPlatformBootTimeOut|0 override still in a71.dsc"; fi
if grep -q "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc"; then fail "mu-sister-sync: active PcdImageLargeAddressLoad|FALSE override still in a71.dsc"; fi
grep -q "PcdPlatformBootTimeOut|3" "$UEFI/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc" || fail "mu-sister-sync: inherited PcdPlatformBootTimeOut|3 missing in SiliciumPkg.dsc.inc"
grep -q "PcdImageLargeAddressLoad|TRUE" "$UEFI/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec" || fail "mu-sister-sync: inherited PcdImageLargeAddressLoad|TRUE missing in MdeModulePkg.dec"
# 3. FV trim fix (DG INERT-BLOAT): comment-only documented omission of
# DisplayReEnablerDxe in DXE.inc/APRIORI.inc; files disjoint from mu-sync.
# The original fv-trim DisplayReEnabler INF hunk is EXCLUDED in FD10.
apply_patch fv-trim-fix "$PATCH_FVTRIMFIX" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal
grep -q "DisplayReEnablerDxe intentionally not packaged" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "fv-trim-fix: omission comment missing in DXE.inc"
grep -q "DisplayReEnablerDxe intentionally not packaged" "$UEFI/Platforms/Samsung/a71Pkg/Include/APRIORI.inc" || fail "fv-trim-fix: omission comment missing in APRIORI.inc"
if grep -q "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc"; then fail "fv-trim-fix: DisplayReEnablerDxe INF present in DXE.inc (DG drop violated)"; fi
if grep -q "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/APRIORI.inc"; then fail "fv-trim-fix: DisplayReEnablerDxe INF present in APRIORI.inc (DG drop violated)"; fi
# 4. Moorea-fixed ACPI (stacked on 1).
apply_patch moorea-fixed-acpi "$PATCH2" "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf" fatal
# 5-8. Memmap splits on MemoryMapLib.c (disjoint from 1-4 files):
# msa -> fwregions (FD4, 75 descriptors) -> reserved (78) -> reserved2 (89).
apply_patch memmap-msa "$PATCH_MSA" "$MEMMAP_C_REL" fatal
apply_patch memmap-fwregions "$PATCH_FW" "$MEMMAP_C_REL" fatal
apply_patch memmap-reserved "$PATCH_RES" "$MEMMAP_C_REL" fatal
apply_patch memmap-reserved2 "$PATCH_RES2" "$MEMMAP_C_REL" fatal
# 8b. GIC arch-timer PPIs (acpi/GIC-AUDIT.md items 14-15): Virt 27->19,
# Hyp 26->16 in a71.dsc.
apply_patch gic-timer-fix "$PATCH_GIC" "Platforms/Samsung/a71Pkg/a71.dsc" fatal
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum|19" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerVirtIntrNum|19 missing in a71.dsc"
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerHypIntrNum|16" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerHypIntrNum|16 missing in a71.dsc"
# 9. Modem negative patch (comment-only, neutral anywhere in stack):
# apply if clean, else skip + note.
apply_patch memmap-modem "$PATCH_MODEM" "$MEMMAP_C_REL" nonfatal
# 9b. Heap-name fix (acpi/HANG-AUDIT.md): fwregions renamed the only Conv
# heap segment "DXE Heap Upper"; SEC locates heap by exact name "DXE Heap"
# and hung on device. Restore exact name on the 0x9A917000 Conv segment.
apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal
grep -q '{"DXE Heap", 0x9A917000' "$UEFI/$MEMMAP_C_REL" || fail "memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c"
# 9c. MemoryInitPei Conv allocation-HOB fix: stock AddHob marks every
# SYS_MEM region fully allocated (incl. Conv DRAM), so DxeCore GCD sees
# zero free bytes in all regions and asserts Length >=
# MinimalMemorySizeNeeded on device. Exempt EfiConventionalMemory.
apply_patch memoryinitpei-conv "$PATCH_MEMINIT" "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c" fatal
grep -q "MemoryType != EfiConventionalMemory" "$UEFI/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c" || fail "memoryinitpei-conv: Conv exemption missing in MemoryInitPei.c"
# 9d. Under-4GB cap: DRAM Above Payload tail (>4GB) Conv->Reserv (still
# mapped). Windows adaptation only: stock ABL allocates from DXE Heap
# (<4GB) only; grow-down from 0x1FCB00000 faulted on device, Reserv tail
# proven to reach UFSDxe installs. See patches/a71pkg-memmap-under4gb.patch.
if [ "${FD10_UNDER4GB:-1}" = "1" ]; then
apply_patch memmap-under4gb "$PATCH_UNDER4GB" "$MEMMAP_C_REL" fatal
grep -q '{"DRAM Above Payload", 0x105900000, 0xF7200000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN}' "$UEFI/$MEMMAP_C_REL" || fail "memmap-under4gb: Reserv tail missing"
fi
# 9d2. DxeCore allocation cap (FD10_ALLOCCAP=1): clamp FindFreePages to
# <4GB (allocations only; memmap/OS RAM unchanged). Alternative to 9d.
if [ "${FD10_ALLOCCAP:-0}" = "1" ]; then
apply_patch dxe-alloccap "$PATCH_ALLOCCAP" "Mu_Basecore/MdeModulePkg/Core/Dxe/Mem/Page.c" fatal
grep -q "DXE_ALLOC_MAX_ADDRESS" "$UEFI/Mu_Basecore/MdeModulePkg/Core/Dxe/Mem/Page.c" || fail "dxe-alloccap: clamp missing"
fi
# 9e. Optional test-only extra patch (FD10_EXTRA_PATCH env, unset = stack
# unchanged). Used for isolation builds; not a stack landing by itself.
if [ -n "${FD10_EXTRA_PATCH:-}" ]; then
  apply_patch extra-test "$FD10_EXTRA_PATCH" "$MEMMAP_C_REL" fatal
fi
# 10. XHCI-input lane (UiApp only; positive-present at script-write
# snapshot): last among Mu patches, after fv-trim-fix (CX stackfix order).
apply_patch xhci-input "$PATCH_XHCI" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal
grep -q "UiApp/UiApp.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "xhci-input: UiApp.inf missing in DXE.inc"
# 11. DWC3 host (acpi/DWC3-AUDIT.md): LAST Mu patch, after xhci-input.
# Text patch only here; 5 vendor binaries staged into $UEFI/Binaries/
# after extract-stock-drivers (below), rechecked there.
if [ "${FD10_DWC3:-1}" = "1" ]; then
apply_patch dwc3-host "$PATCH_DWC3" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal
grep -q "XhciPciEmulationDxe/XhciPciEmulationDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "dwc3-host: XhciPciEmulationDxe INF missing in DXE.inc"
grep -q "XhciDxe/XhciDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "dwc3-host: XhciDxe INF missing in DXE.inc"
grep -q "XhciPciEmulationDxe/XhciPciEmulationDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/APRIORI.inc" || fail "dwc3-host: XhciPciEmulationDxe INF missing in APRIORI.inc"
grep -q "XhciDxe/XhciDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/APRIORI.inc" || fail "dwc3-host: XhciDxe INF missing in APRIORI.inc"
fi

# Moorea common tables: moorea-fixed AMLs replace pristine at the path the
# v1 AcpiTables.inf resolves (Silicium-ACPI/Silicon/Qualcomm/Moorea/).
# CSRT/MCFG are dropped: INF lines removed by $PATCH2, files deleted here.
MOOREA_DIR="$UEFI/Silicium-ACPI/Silicon/Qualcomm/Moorea"
[ -d "$MOOREA_DIR" ] || fail "Moorea dir missing in copied tree: $MOOREA_DIR"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  cp "$MOOREA_FIXED/$t.aml" "$MOOREA_DIR/$t.aml"
done
rm -f "$MOOREA_DIR/CSRT.aml" "$MOOREA_DIR/MCFG.aml"

# Merged6 (or MERGED7_DSDT override) DSDT candidate replaces the old
# acpi/DSDT.aml at the v1 path.
# -vw 6035: waive TAS256X _HID error (stock surya form; INF binds ACPI\TAS256X).
iasl -vw 6035 -p "$SCRATCH/DSDT" "$MERGED6_DSL" || fail "iasl failed on MERGED6_DSDT/MERGED7_DSDT=$MERGED6_DSL"
[ -f "$SCRATCH/DSDT.aml" ] || fail "merged6 DSDT.aml not produced at $SCRATCH/DSDT.aml"
mkdir -p "$UEFI/Silicium-ACPI/Platforms/Samsung/a71"
cp "$SCRATCH/DSDT.aml" "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml"

# Remaining steps replicate scripts/fd-build.sh (v1) on the phase-fd10 copy.
mkdir -p "$WORK/edk2-conf"
CONF="$WORK/edk2-conf"
for n in target tools_def build_rule; do
  [ -f "$CONF/$n.txt" ] || cp "$UEFI/Mu_Basecore/BaseTools/Conf/$n.template" "$CONF/$n.txt"
done

# Mu Binaries used as-is (stock-identical, verified); no XBL extraction.
if [ "${FD10_DWC3:-1}" = "1" ]; then
cp -a "$FD10_VENDOR_DWC3"/. "$UEFI/Binaries/"
for v in "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf" "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi" "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf" "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi" "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex"; do
  [ -f "$UEFI/$v" ] || fail "dwc3-host vendor file missing under \$UEFI post-copy: $UEFI/$v (staging $FD10_VENDOR_DWC3; $DWC3_VENDOR_REFILL)"
done
fi

rm -f "$UEFI/BootShim/BootShim.elf" "$UEFI/BootShim/BootShim.bin"
make -C "$UEFI/BootShim" REQUIRES_KERNEL_HEADER=1 FD_BASE=0x9FC00000 FD_SIZE=0x300000

# Mu-tree Mu_Basecore submodules must be initialized in SRC (asserted
# preflight); rsync from SRC is a belt-and-braces no-op when populated.
for sub in MdeModulePkg/Library/BrotliCustomDecompressLib/brotli MdePkg/Library/BaseFdtLib/libfdt SecurityPkg/DeviceSecurity/SpdmLib/libspdm BaseTools/Source/C/BrotliCompress/brotli; do
  if [ -d "$UEFI/Mu_Basecore/$sub" ] && [ -z "$(ls -A "$UEFI/Mu_Basecore/$sub")" ]; then
    rsync -a "$MU_EDK2_DIR/$sub/" "$UEFI/Mu_Basecore/$sub/"
  fi
done

# Mu BaseTools C binaries are not all shipped; build missing ones in the
# scratch copy (host tools only, target code unaffected).
if [ ! -x "$UEFI/Mu_Basecore/BaseTools/Source/C/bin/BrotliCompress" ]; then
  make -C "$UEFI/Mu_Basecore/BaseTools/Source/C" -j4 || fail "Mu BaseTools C build failed"
fi

export WORKSPACE="$UEFI"
export EDK_TOOLS_PATH="$UEFI/Mu_Basecore/BaseTools"
export CONF_PATH="$CONF"
export PACKAGES_PATH="$UEFI:$UEFI/Platforms/Samsung:$UEFI/Common/Mu:$UEFI/Common/Mu_OEM_Sample:$UEFI/Mu_Basecore:$UEFI/Silicon/Qualcomm:$UEFI/Silicon/Silicium:$UEFI/Silicium-ACPI:$UEFI/Silicium-ACPI/Platforms/Samsung:$UEFI/Silicium-ACPI/Silicon/Qualcomm${UNIXNU_PACKAGES:+:$UNIXNU_PACKAGES}"
export PYTHON_COMMAND=python3
export PATH="$UEFI/Mu_Basecore/BaseTools/BinWrappers/PosixLike:$UEFI/Mu_Basecore/BaseTools/Source/C/bin:$PATH"
export CLANG_BIN="${A71_CLANG_BIN%/}/"
export SOURCE_DATE_EPOCH=$(git -C "$UEFI" log -1 --format=%ct 2>/dev/null || echo 0)
cd "$UEFI"
build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b "${FD_BUILD_TYPE:-DEBUG}" -t CLANGPDB -n 4 \
  -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 \
  -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0 || fail "EDK2 build failed (see log above)"

FD="$UEFI/Build/a71Pkg/${FD_BUILD_TYPE:-DEBUG}_CLANGPDB/FV/SILICIUM_UEFI.fd"
[ -f "$FD" ] || fail "FD not produced at $FD"
mkdir -p "$ROOT/out"
cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows10.fd"
sha256sum "$ROOT/out/SILICIUM_UEFI-windows10.fd"
stat -c 'size %s' "$ROOT/out/SILICIUM_UEFI-windows10.fd"
echo "Windows FD v10: out/SILICIUM_UEFI-windows10.fd"
