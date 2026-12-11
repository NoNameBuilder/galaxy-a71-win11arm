#!/usr/bin/env bash
# Windows-variant FD build v9: FD8 stack +
# patches/a71pkg-mu-sister-sync.patch (Darwin PCD overrides removed in
# a71.dsc: PcdPlatformBootTimeOut|0 and PcdImageLargeAddressLoad|FALSE;
# sisters inherit 3 / TRUE, see acpi/MU-SISTER-AUDIT.md) +
# patches/a71pkg-fv-trim.patch (DisplayReEnablerDxe INF in DXE.inc +
# APRIORI.inc, see acpi/FVINV-AUDIT.md) +
# patches/a71pkg-xhci-input.patch (UiApp INF/DSC, see patch header:
# UiApp POSITIVE, XhciDxe NEGATIVE — no DWC3 host DXE in tree).
# Stack order (each fatal unless noted):
#   windows-acpi -> mu-sister-sync -> fv-trim -> moorea-fixed-acpi ->
#   memmap-msa -> memmap-fwregions -> memmap-reserved ->
#   memmap-reserved2 -> gic-timer-fix -> memmap-modem (non-fatal attempt)
#   -> xhci-input (last Mu patch).
# mu-sister-sync sits right after windows-acpi: both touch a71.dsc but
# windows-acpi is the v8/FD2 base (disjoint hunks, lines 127+ vs 43-66),
# so mu extends the base first and the PCD asserts run immediately.
# fv-trim right after mu-sister-sync: both stack after windows-acpi
# (fv-trim stacked rc0 proof in FVINV lane); files are disjoint
# (mu = a71.dsc, fv-trim = Include/*.inc), so mu -> fv-trim order is
# fixed only for determinism. xhci-input last among Mu patches:
# fv-trim -> xhci order per CX spec still holds (fv-trim applied early),
# anchors disjoint (DisplayDxe block vs BdsDxe block + SiliciumPkg.dsc.inc).
# Note: gic-timer-fix anchors on the PcdImageLargeAddressLoad|FALSE line
# mu-sister-sync removes; after mu-sync it applies rc0 with fuzz 1
# (verified in scripts/test-fd9-stack.py mirror dry-run).
# DSDT source: MERGED5_DSDT (default $ROOT/acpi/merged5/a71-merged5.dsl).
# Snapshot rule at script-write time: acpi/merged6/ was absent, so no
# MERGED6_DSDT env is introduced here; a future merged6 DSL can be used
# unchanged via MERGED5_DSDT=<merged6 path>, or a v10 script can add it.
# Everything else (moorea-fixed tables, BootShim/DXE/EDK2 build steps) is
# identical to scripts/fd-build-windows8.sh.
# Fresh copy in tmp/phase-fd9/ every run.
# Output: out/SILICIUM_UEFI-windows9.fd. Sources config/a71.env if present
# (already-exported vars win). Fails cleanly naming the missing input.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
SCRATCH="${FD9_SCRATCH:-$ROOT/tmp/phase-fd9}"
UEFI="$SCRATCH/uefi"
WORK="$SCRATCH/work"
PATCH="$ROOT/patches/a71pkg-windows-acpi.patch"
PATCH_MU="$ROOT/patches/a71pkg-mu-sister-sync.patch"
PATCH_FVTRIM="$ROOT/patches/a71pkg-fv-trim.patch"
PATCH_XHCI="$ROOT/patches/a71pkg-xhci-input.patch"
PATCH2="$ROOT/patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_MSA="$ROOT/patches/a71pkg-memmap-msa.patch"
PATCH_FW="$ROOT/patches/a71pkg-memmap-fwregions.patch"
PATCH_RES="$ROOT/patches/a71pkg-memmap-reserved.patch"
PATCH_RES2="$ROOT/patches/a71pkg-memmap-reserved2.patch"
PATCH_MODEM="$ROOT/patches/a71pkg-memmap-modem.patch"
PATCH_GIC="$ROOT/patches/a71pkg-gic-timer-fix.patch"
MEMMAP_C_REL="Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
# MERGED5_DSL resolved after config/a71.env sourcing below (exported
# MERGED5_DSDT wins over config, same convention as other vars).
MOOREA_FIXED="$ROOT/acpi/moorea-fixed"

if [ -f config/a71.env ]; then
  while IFS='=' read -r k v; do
    case "$k" in ''|'#'*) continue;; esac
    [ -n "${!k:-}" ] && continue
    export "$k=$v"
  done < config/a71.env
fi

# FD9 DSDT source: MERGED5_DSDT env (default merged5 under acpi/).
MERGED5_DSL="${MERGED5_DSDT:-$ROOT/acpi/merged5/a71-merged5.dsl}"

fail() { echo "BLOCKED: $*"; exit 1; }
[ -f "$PATCH" ] || fail "patch missing: $PATCH"
[ -f "$PATCH_MU" ] || fail "patch missing: $PATCH_MU"
[ -f "$PATCH_FVTRIM" ] || fail "patch missing: $PATCH_FVTRIM"
[ -f "$PATCH_XHCI" ] || fail "patch missing: $PATCH_XHCI"
[ -f "$PATCH2" ] || fail "patch missing: $PATCH2"
[ -f "$PATCH_MSA" ] || fail "patch missing: $PATCH_MSA"
[ -f "$PATCH_FW" ] || fail "patch missing: $PATCH_FW"
[ -f "$PATCH_RES" ] || fail "patch missing: $PATCH_RES"
[ -f "$PATCH_RES2" ] || fail "patch missing: $PATCH_RES2"
[ -f "$PATCH_MODEM" ] || fail "patch missing: $PATCH_MODEM"
[ -f "$PATCH_GIC" ] || fail "patch missing: $PATCH_GIC"
command -v patch >/dev/null || fail "patch(1) not found"
[ -f "$MERGED5_DSL" ] || fail "MERGED5_DSDT missing: $MERGED5_DSL (FD9 DSDT source not delivered yet: wait for merge5 lane to land acpi/merged5/a71-merged5.dsl, or set MERGED5_DSDT to the merged5 DSL path; to rebuild FD8 unchanged use scripts/fd-build-windows8.sh)"
[ -d "$MOOREA_FIXED" ] || fail "moorea-fixed dir missing: $MOOREA_FIXED"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  [ -f "$MOOREA_FIXED/$t.aml" ] || fail "moorea-fixed AML missing: $MOOREA_FIXED/$t.aml"
done
command -v iasl >/dev/null || fail "iasl not found (needed to compile $MERGED5_DSL)"
[ -n "${A71_STOCK_XBL:-}" ] || fail "A71_STOCK_XBL unset: set to stock A71 xbl.img/xbl.elf path (DXE volume, UFSDxe GUID 0D35CD8E-97EA-4F9A-96AF-0F0D89F76567)"
[ -f "$A71_STOCK_XBL" ] || fail "A71_STOCK_XBL not found: $A71_STOCK_XBL"
[ -n "${MU_EDK2_DIR:-}" ] || fail "MU_EDK2_DIR unset (Mu_Basecore feed with BaseTools/Source/C/bin/GenFw)"
[ -f "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw missing under $MU_EDK2_DIR (build BaseTools first)"
[ -n "${A71_CLANG_BIN:-}" ] || fail "A71_CLANG_BIN unset (clang/lld-link dir)"
[ -x "$A71_CLANG_BIN/clang" ] || fail "clang missing under $A71_CLANG_BIN"
SRC="${MU_SILICIUM_SRC:-$ROOT/tmp/reference/mu-silicium}"
[ -f "$SRC/Platforms/Samsung/a71Pkg/a71.dsc" ] || fail "a71Pkg absent: set MU_SILICIUM_SRC (searched $SRC)"

# Fresh copy (scratch only; guard the rm -rf target before deleting).
case "$SCRATCH" in "$ROOT"/tmp/phase-fd9|"$ROOT"/tmp/phase-fd9prep|"$ROOT"/tmp/phase-fd9prep/*) ;; *) fail "unsafe SCRATCH path: $SCRATCH";; esac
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
# 3. FV trim: DisplayReEnablerDxe FDF packaging (DXE.inc/APRIORI.inc).
# After windows-acpi per FVINV stacked proof; files disjoint from mu-sync.
apply_patch fv-trim "$PATCH_FVTRIM" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal
grep -q "DisplayReEnablerDxe/DisplayReEnablerDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "fv-trim: DisplayReEnablerDxe.inf missing in DXE.inc"
grep -q "DisplayReEnablerDxe/DisplayReEnablerDxe.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/APRIORI.inc" || fail "fv-trim: DisplayReEnablerDxe.inf missing in APRIORI.inc"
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
# 10. XHCI-input lane (UiApp only; positive-present at script-write
# snapshot): last among Mu patches, after fv-trim (CX stackfix order).
apply_patch xhci-input "$PATCH_XHCI" "Platforms/Samsung/a71Pkg/Include/DXE.inc" fatal
grep -q "UiApp/UiApp.inf" "$UEFI/Platforms/Samsung/a71Pkg/Include/DXE.inc" || fail "xhci-input: UiApp.inf missing in DXE.inc"

# Moorea common tables: moorea-fixed AMLs replace pristine at the path the
# v1 AcpiTables.inf resolves (Silicium-ACPI/Silicon/Qualcomm/Moorea/).
# CSRT/MCFG are dropped: INF lines removed by $PATCH2, files deleted here.
MOOREA_DIR="$UEFI/Silicium-ACPI/Silicon/Qualcomm/Moorea"
[ -d "$MOOREA_DIR" ] || fail "Moorea dir missing in copied tree: $MOOREA_DIR"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  cp "$MOOREA_FIXED/$t.aml" "$MOOREA_DIR/$t.aml"
done
rm -f "$MOOREA_DIR/CSRT.aml" "$MOOREA_DIR/MCFG.aml"

# Merged5 DSDT candidate replaces the old acpi/DSDT.aml at the v1 path.
iasl -p "$SCRATCH/DSDT" "$MERGED5_DSL" || fail "iasl failed on MERGED5_DSDT=$MERGED5_DSL"
[ -f "$SCRATCH/DSDT.aml" ] || fail "merged5 DSDT.aml not produced at $SCRATCH/DSDT.aml"
mkdir -p "$UEFI/Silicium-ACPI/Platforms/Samsung/a71"
cp "$SCRATCH/DSDT.aml" "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml"

# Remaining steps replicate scripts/fd-build.sh (v1) on the phase-fd9 copy.
mkdir -p "$WORK/edk2-conf"
CONF="$WORK/edk2-conf"
for n in target tools_def build_rule; do
  [ -f "$CONF/$n.txt" ] || cp "$MU_EDK2_DIR/BaseTools/Conf/$n.template" "$CONF/$n.txt"
done

python3 scripts/extract-stock-drivers.py "$A71_STOCK_XBL" "$UEFI/Binaries/a71/QcomPkg/Drivers"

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
build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b "${FD_BUILD_TYPE:-DEBUG}" -t CLANGPDB -n 4 \
  -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 \
  -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0 || fail "EDK2 build failed (see log above)"

FD="$UEFI/Build/a71Pkg/${FD_BUILD_TYPE:-DEBUG}_CLANGPDB/FV/SILICIUM_UEFI.fd"
[ -f "$FD" ] || fail "FD not produced at $FD"
mkdir -p "$ROOT/out"
cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows9.fd"
sha256sum "$ROOT/out/SILICIUM_UEFI-windows9.fd"
stat -c 'size %s' "$ROOT/out/SILICIUM_UEFI-windows9.fd"
echo "Windows FD v9: out/SILICIUM_UEFI-windows9.fd"
