#!/usr/bin/env bash
# Windows-variant FD build v11: FD10 stack + DWC3 host patch (FD11PREP):
#   windows-acpi -> mu-sister-sync -> fv-trim-fix -> moorea-fixed-acpi ->
#   memmap-msa -> memmap-fwregions -> memmap-reserved ->
#   memmap-reserved2 -> gic-timer-fix -> memmap-modem (non-fatal attempt)
#   -> memmap-heap-fix -> memmap-heap2-fix (heap2-gate, see below)
#   -> xhci-input (UiApp only) -> dwc3-host (LAST Mu patch).
# FD11 delta vs FD10: (a) dwc3-host after xhci-input (acpi/DWC3-AUDIT.md,
# acpi/MUPERFECT2-AUDIT.md §3 rc0 dry-run, position after xhci-input);
# (b) heap2-fix slot after memmap-heap-fix (GCD lane, see gate below);
# (c) DSDT accepts MERGED8_DSDT, else MERGED7_DSDT, else MERGED6_DSDT,
# else default merged8 path; (d) output windows11.fd.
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
# DSDT source: MERGED8_DSDT env if set, else MERGED7_DSDT if set, else
# MERGED6_DSDT if set, else default $ROOT/acpi/merged8/a71-merged8.dsl
# (FD11 default; set MERGED7_DSDT/MERGED6_DSDT to force an older DSDT.
# If the default file is absent the script fails listing that path.)
# heap2-gate: patches/memmap-heap2-fix.patch has landed (comment-only,
# HEAP2INT stacking rc0), so the gate passes without any override.
# The gate still fails BEFORE any copy/build if the patch file is
# absent at runtime, unless FD11_ALLOW_NO_HEAP2=1. That override is
# retained for dry testing / backward compat only (never set it for a
# real build). When present, the patch is applied fatal right after
# memmap-heap-fix.
# DWC3 vendoring (acpi/DWC3-AUDIT.md, acpi/DWC3VENDOR-AUDIT.md): the 5
# vendor files are staged from $FD11_VENDOR_DWC3 (default
# $ROOT/vendor/dwc3-host/Binaries; see FD11_VENDOR_DWC3 below): fail-clean
# checked in staging before any copy, then cp -a into $UEFI/Binaries/
# after extract-stock-drivers and re-checked under $UEFI before the
# build. Sources: edk2-sm7150 Rennell SM7125 .efi pair + Mu-Aloha Kona
# .inf/.depex templates. GUIDs:
# XhciPciEmulationDxe BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1,
# XhciDxe B7F50E91-A759-412C-ADE4-DCD03E7F7C28 (both DXE_DRIVER).
# mu-sister-sync right after windows-acpi: disjoint a71.dsc hunks (windows is
# base); PCD asserts run immediately. fv-trim-fix next: files disjoint from mu
# (Include/*.inc vs a71.dsc). xhci-input: fv-trim-fix -> xhci order holds,
# anchors disjoint (DisplayDxe block vs BdsDxe block + SiliciumPkg.dsc.inc);
# dwc3-host after xhci-input: anchors disjoint (after UsbfnDwc3Dxe).
# Note: gic-timer-fix anchors on the PcdImageLargeAddressLoad|FALSE line
# mu-sister-sync removes; after mu-sync it applies rc0 with fuzz 1
# (verified in scripts/test-fd10-stack.py mirror dry-run).
# Everything else (moorea-fixed tables, BootShim/DXE/EDK2 build steps) is
# identical to scripts/fd-build-windows10.sh (itself = windows9 + FD10 delta).
# Fresh copy in tmp/phase-fd11/ every run.
# Output: out/SILICIUM_UEFI-windows11.fd. Sources config/a71.env if present
# (already-exported vars win). Fails cleanly naming the missing input.
# FD14/15/16 deltas (fd14-stack, el3-cnt-enable, merged9 default) live in
# scripts/build-fd14.sh / tmp-copies, NOT here; this script is the FD11/FD12 base.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
# FDSCRIPT1 DEFECT-1 disk gate (mirror build-fd14.sh FUZZFIX6 idiom): fail
# closed before any copy/build/destructive step (only dirname/cd above).
DISK_MIN=7441920000
disk_avail() { df -B1 "$ROOT" 2>/dev/null | awk 'NR==2 {print $4}'; }
is_uint() { [[ "$1" =~ ^[0-9]+$ ]]; }
_avail="$(disk_avail || true)"
is_uint "$_avail" || { echo "DISK-GATE-STOP: avail not numeric: '$_avail' (gate_B=$DISK_MIN)" >&2; exit 3; }
[ "$_avail" -ge "$DISK_MIN" ] || { echo "DISK-GATE-STOP: avail_B=$_avail < gate_B=$DISK_MIN" >&2; exit 3; }
echo "DISK-GATE-PASS avail_B=$_avail gate_B=$DISK_MIN"
unset _avail
SCRATCH="${FD11_SCRATCH:-$ROOT/tmp/phase-fd11}"
UEFI="$SCRATCH/uefi"
WORK="$SCRATCH/work"
PATCH="$ROOT/patches/a71pkg-windows-acpi.patch"
PATCH_MU="$ROOT/patches/a71pkg-mu-sister-sync.patch"
PATCH_FVTRIMFIX="$ROOT/patches/a71pkg-fv-trim-fix.patch"
PATCH_XHCI="$ROOT/patches/a71pkg-xhci-input.patch"
PATCH_DWC3="$ROOT/patches/a71pkg-dwc3-host.patch"
PATCH_HEAP2="$ROOT/patches/memmap-heap2-fix.patch"
PATCH2="$ROOT/patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA="$ROOT/patches/a71pkg-memmap-msa.patch"
PATCH_FW="$ROOT/patches/a71pkg-memmap-fwregions.patch"
PATCH_RES="$ROOT/patches/a71pkg-memmap-reserved.patch"
PATCH_RES2="$ROOT/patches/a71pkg-memmap-reserved2.patch"
PATCH_MODEM="$ROOT/patches/a71pkg-memmap-modem.patch"
PATCH_GIC="$ROOT/patches/a71pkg-gic-timer-fix.patch"
PATCH_HEAP="$ROOT/patches/memmap-heap-fix.patch"
MEMMAP_C_REL="Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
# MERGED6_DSL resolved after config/a71.env sourcing below (exported
# MERGED8_DSDT / MERGED7_DSDT / MERGED6_DSDT win over config, same
# convention as other vars; variable name kept from v10 for minimal diff).
MOOREA_FIXED="$ROOT/acpi/moorea-fixed"

if [ -f config/a71.env ]; then
  while IFS='=' read -r k v; do
    case "$k" in ''|'#'*) continue;; esac
    [ -n "${!k:-}" ] && continue
    export "$k=$v"
  done < config/a71.env
fi

# FD11 DSDT source: MERGED8_DSDT env if set, else MERGED7_DSDT env if
# set, else MERGED6_DSDT env if set, else default merged8 under acpi/
# (if that default file is absent, the existence check below fails
# listing the expected path).
MERGED6_DSL="${MERGED8_DSDT:-${MERGED7_DSDT:-${MERGED6_DSDT:-$ROOT/acpi/merged8/a71-merged8.dsl}}}"
# FD11 DWC3 vendor staging dir: FD11_VENDOR_DWC3 env if set, else the
# in-repo vendor tree (staging -> $UEFI mapping: acpi/DWC3VENDOR-AUDIT.md).
FD11_VENDOR_DWC3="${FD11_VENDOR_DWC3:-$ROOT/vendor/dwc3-host/Binaries}"

fail() { echo "BLOCKED: $*"; exit 1; }
# heap2-gate: patches/memmap-heap2-fix.patch has landed (comment-only),
# so this gate passes without FD11_ALLOW_NO_HEAP2. It still fails
# BEFORE any copy/build if the file is absent at runtime;
# FD11_ALLOW_NO_HEAP2=1 overrides for dry testing / backward compat ONLY.
if [ ! -f "$PATCH_HEAP2" ] && [ "${FD11_ALLOW_NO_HEAP2:-}" != "1" ]; then
  fail "heap2-gate: patches/memmap-heap2-fix.patch absent at runtime (build BLOCKED: heap2 patch landed comment-only, restore it or set FD11_ALLOW_NO_HEAP2=1 for dry testing only, never a real build)"
fi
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
command -v patch >/dev/null || fail "patch(1) not found"
[ -f "$MERGED6_DSL" ] || fail "MERGED8_DSDT/MERGED7_DSDT/MERGED6_DSDT missing: $MERGED6_DSL (FD11 DSDT source not delivered yet: set MERGED8_DSDT (or MERGED7_DSDT/MERGED6_DSDT) to the merged8/merged7/merged6 DSL path, default acpi/merged8/a71-merged8.dsl (set MERGED6_DSDT=$ROOT/acpi/merged6/a71-merged6.dsl to force merged6); to rebuild FD10 unchanged use scripts/fd-build-windows10.sh)"
[ -d "$MOOREA_FIXED" ] || fail "moorea-fixed dir missing: $MOOREA_FIXED"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  [ -f "$MOOREA_FIXED/$t.aml" ] || fail "moorea-fixed AML missing: $MOOREA_FIXED/$t.aml"
done
command -v iasl >/dev/null || fail "iasl not found (needed to compile $MERGED6_DSL)"
[ -n "${A71_STOCK_XBL:-}" ] || fail "A71_STOCK_XBL unset: set to stock A71 xbl.img/xbl.elf path (DXE volume, UFSDxe GUID 0D35CD8E-97EA-4F9A-96AF-0F0D89F76567)"
[ -f "$A71_STOCK_XBL" ] || fail "A71_STOCK_XBL not found: $A71_STOCK_XBL"
[ -n "${MU_EDK2_DIR:-}" ] || fail "MU_EDK2_DIR unset (Mu_Basecore feed with BaseTools/Source/C/bin/GenFw)"
[ -f "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw missing under $MU_EDK2_DIR (build BaseTools first)"
[ -x "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw not executable under $MU_EDK2_DIR (build BaseTools first)"
if [ "${FD11_ALLOW_ANY_MU_EDK2_DIR:-}" != "1" ]; then
  _mu_name="${MU_EDK2_DIR%/}"
  [ "${_mu_name##*/}" = "mu_basecore-8f10084c" ] || fail "MU_EDK2_DIR basename mismatch: ${_mu_name##*/} != mu_basecore-8f10084c (expected-name feed; set FD11_ALLOW_ANY_MU_EDK2_DIR=1 to bypass; name != commit provenance)"
fi
[ -n "${A71_CLANG_BIN:-}" ] || fail "A71_CLANG_BIN unset (clang/lld-link dir)"
[ -x "$A71_CLANG_BIN/clang" ] || fail "clang missing under $A71_CLANG_BIN"
SRC="${MU_SILICIUM_SRC:-$ROOT/tmp/reference/mu-silicium}"
[ -f "$SRC/Platforms/Samsung/a71Pkg/a71.dsc" ] || fail "a71Pkg absent: set MU_SILICIUM_SRC (searched $SRC)"
# DWC3 vendor staging fail-clean (BEFORE any copy/build; heap2-gate above
# keeps priority). Dir + all 5 expected files must exist in staging.
DWC3_VENDOR_REFILL="refill from edk2-porting/edk2-sm7150@b8c0f5665c678ca695ccc11f53c4891d585d8e1c Rennell Dxe/all .efi pair (XhciDxe.efi, XhciPciEmulation.efi->XhciPciEmulationDxe.efi) + Project-Aloha/mu_aloha_platforms@14ef986c8dd29dd82ef3067a1ebaa9cdd02450c1 Kona qcom-mtp8250 .inf/.depex (see acpi/DWC3VENDOR-AUDIT.md)"
[ -d "$FD11_VENDOR_DWC3" ] || fail "dwc3-host vendor dir missing: $FD11_VENDOR_DWC3 ($DWC3_VENDOR_REFILL; or set FD11_VENDOR_DWC3)"
for v in \
  "a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf" \
  "a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi" \
  "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf" \
  "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi" \
  "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex"; do
  [ -f "$FD11_VENDOR_DWC3/$v" ] || fail "dwc3-host vendor file missing in staging: $FD11_VENDOR_DWC3/$v ($DWC3_VENDOR_REFILL)"
done

# FDSCRIPT1 DEFECT-4: --check static validation only (after all preflight
# above incl. disk gate; before SCRATCH guard/rm/copy/build).
case "${1:-}" in
  --check)
    echo "CHECK PASS: disk gate + patches + inputs + DWC3 staging preflight ok"
    echo "CHECK planned stack: windows-acpi -> mu-sister-sync -> fv-trim-fix -> moorea-fixed-acpi -> memmap-msa -> memmap-fwregions -> memmap-reserved -> memmap-reserved2 -> gic-timer-fix -> memmap-modem(nonfatal) -> memmap-heap-fix -> memmap-heap2-fix -> xhci-input -> dwc3-host -> BootShim make -> EDK2 build -n ${FD_JOBS:-2} -> out/SILICIUM_UEFI-windows11.fd (atomic tmp+mv)"
    echo "CHECK ONLY: no rm/cp/build performed"
    exit 0;;
esac

# Fresh copy (scratch only; guard the rm -rf target before deleting).
case "$SCRATCH" in "$ROOT"/tmp/phase-fd11|"$ROOT"/tmp/phase-fd11/*|"$ROOT"/tmp/phase-fd11prep|"$ROOT"/tmp/phase-fd11prep/*) ;; *) fail "unsafe SCRATCH path: $SCRATCH";; esac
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
# 9c. heap2-gate: memmap-heap2-fix (landed, comment-only) applied fatal
# right after memmap-heap-fix when the patch file exists at runtime.
# Absence was already failed BEFORE copy/build above; the override
# path (FD11_ALLOW_NO_HEAP2=1, dry testing / backward compat only)
# falls through here with a loud warning.
if [ -f "$PATCH_HEAP2" ]; then
  apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal
else
  echo "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, never a real build)"
fi
# 10. XHCI-input lane (UiApp only; positive-present at script-write
# snapshot): after fv-trim-fix (CX stackfix order). No longer last Mu
# patch in FD11: dwc3-host follows it (step 11).
apply_patch xhci-input "$PATCH_XHCI" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal
grep -q "UiApp/UiApp.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "xhci-input: UiApp.inf missing in DXE.inc"
# 11. DWC3 host (acpi/DWC3-AUDIT.md): LAST Mu patch, after xhci-input.
# Text patch only here (INF lines in DXE.inc/APRIORI.inc, greps below).
# The 5 vendor binaries are staged into $UEFI/Binaries/ after
# extract-stock-drivers (below) and re-checked under $UEFI there,
# before the build; staging was fail-clean checked pre-copy above.
apply_patch dwc3-host "$PATCH_DWC3" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal
grep -q "XhciPciEmulationDxe/XhciPciEmulationDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "dwc3-host: XhciPciEmulationDxe INF missing in DXE.inc"
grep -q "XhciDxe/XhciDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "dwc3-host: XhciDxe INF missing in DXE.inc"
grep -q "XhciPciEmulationDxe/XhciPciEmulationDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/APRIORI.inc" || fail "dwc3-host: XhciPciEmulationDxe INF missing in APRIORI.inc"
grep -q "XhciDxe/XhciDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/APRIORI.inc" || fail "dwc3-host: XhciDxe INF missing in APRIORI.inc"

# Moorea common tables: moorea-fixed AMLs replace pristine at the path the
# v1 AcpiTables.inf resolves (Silicium-ACPI/Silicon/Qualcomm/Moorea/).
# CSRT/MCFG are dropped: INF lines removed by $PATCH2, files deleted here.
MOOREA_DIR="$UEFI/Silicium-ACPI/Silicon/Qualcomm/Moorea"
[ -d "$MOOREA_DIR" ] || fail "Moorea dir missing in copied tree: $MOOREA_DIR"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  cp "$MOOREA_FIXED/$t.aml" "$MOOREA_DIR/$t.aml"
done
rm -f "$MOOREA_DIR/CSRT.aml" "$MOOREA_DIR/MCFG.aml"

# Merged8/7/6 (MERGED8_DSDT > MERGED7_DSDT > MERGED6_DSDT > default
# merged8) DSDT candidate replaces the old acpi/DSDT.aml at the v1 path.
# -vw 6035: narrow suppression of Error 6035 (_HID suffix must be all hex
# digits) from merged8 TAS256X HID (non-hex suffix X, MERGE8-REPORT.md).
iasl -vw 6035 -p "$SCRATCH/DSDT" "$MERGED6_DSL" || fail "iasl failed on MERGED8_DSDT/MERGED7_DSDT/MERGED6_DSDT=$MERGED6_DSL"
[ -f "$SCRATCH/DSDT.aml" ] || fail "merged6 DSDT.aml not produced at $SCRATCH/DSDT.aml"
mkdir -p "$UEFI/Silicium-ACPI/Platforms/Samsung/a71"
cp "$SCRATCH/DSDT.aml" "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml"

# Remaining steps replicate scripts/fd-build.sh (v1) on the phase-fd11 copy.
mkdir -p "$WORK/edk2-conf"
CONF="$WORK/edk2-conf"
for n in target tools_def build_rule; do
  [ -f "$CONF/$n.txt" ] || cp "$MU_EDK2_DIR/BaseTools/Conf/$n.template" "$CONF/$n.txt"
done

python3 scripts/extract-stock-drivers.py "$A71_STOCK_XBL" "$UEFI/Binaries/a71/QcomPkg/Drivers"

# DWC3 vendor staging -> $UEFI (acpi/DWC3VENDOR-AUDIT.md, mapping 1:1):
# after extract-stock-drivers (it writes no Xhci* files; cp -a overwrite
# idempotent), before BootShim/build. Post-copy re-check all 5 files
# under $UEFI (loop moved here from step 11, where cp-after-extract
# would be unreachable); covers XhciDxe.efi explicitly.
cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"
for v in \
  "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf" \
  "Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi" \
  "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf" \
  "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi" \
  "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex"; do
  [ -f "$UEFI/$v" ] || fail "dwc3-host vendor file missing under \$UEFI post-copy: $UEFI/$v (staging $FD11_VENDOR_DWC3; $DWC3_VENDOR_REFILL)"
done

rm -f "$UEFI/BootShim/BootShim.elf" "$UEFI/BootShim/BootShim.bin"
make -C "$UEFI/BootShim" REQUIRES_KERNEL_HEADER=1 FD_BASE=0x9FC00000 FD_SIZE=0x300000

export WORKSPACE="$UEFI"
export EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"
export CONF_PATH="$CONF"
export PACKAGES_PATH="$UEFI:$UEFI/Platforms/Samsung:$UEFI/Common/Mu:$UEFI/Common/Mu_OEM_Sample:$MU_EDK2_DIR:$UEFI/Silicon/Qualcomm:$UEFI/Silicon/Silicium:$UEFI/Silicium-ACPI:$UEFI/Silicium-ACPI/Platforms/Samsung:$UEFI/Silicium-ACPI/Silicon/Qualcomm${UNIXNU_PACKAGES:+:$UNIXNU_PACKAGES}"
export PYTHON_COMMAND=python3
export PATH="$MU_EDK2_DIR/BaseTools/BinWrappers/PosixLike:$MU_EDK2_DIR/BaseTools/Source/C/bin:$PATH"
export CLANG_BIN="${A71_CLANG_BIN%/}/"
export SOURCE_DATE_EPOCH=$(git -C "$UEFI" log -1 --format=%ct 2>/dev/null || echo 0)
cd "$UEFI"
build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b "${FD_BUILD_TYPE:-DEBUG}" -t CLANGPDB -n "${FD_JOBS:-2}" \
  -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 \
  -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0 || fail "EDK2 build failed (see log above)"

FD="$UEFI/Build/a71Pkg/${FD_BUILD_TYPE:-DEBUG}_CLANGPDB/FV/SILICIUM_UEFI.fd"
[ -f "$FD" ] || fail "FD not produced at $FD"
mkdir -p "$ROOT/out"
cp "$FD" "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$"
mv "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$" "$ROOT/out/SILICIUM_UEFI-windows11.fd"
sha256sum "$ROOT/out/SILICIUM_UEFI-windows11.fd"
stat -c 'size %s' "$ROOT/out/SILICIUM_UEFI-windows11.fd"
echo "Windows FD v11: out/SILICIUM_UEFI-windows11.fd"
