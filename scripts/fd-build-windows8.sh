#!/usr/bin/env bash
# Windows-variant FD build v8: FD7 stack (patches/a71pkg-windows-acpi.patch
# + patches/a71pkg-moorea-fixed-acpi.patch + moorea-fixed AML copy) +
# memmap patches on MemoryMapLib.c (memmap-msa, then memmap-fwregions,
# then memmap-reserved, then memmap-reserved2, then GIC timer patch on
# a71.dsc (fatal, after reserved2 per acpi/GIC-STACK-AUDIT.md BQ edit 3),
# then comment-only negative memmap-modem attempted non-fatally;
# modem is comment-only/neutral).
# FD8 delta vs FD7 = merged5 DSDT only (GIC timer PCDs already folded in
# FD7: patches/a71pkg-gic-timer-fix.patch Virt 19 / Hyp 16 in a71.dsc,
# grep-asserted after apply; stack order reserved2 -> gic -> modem-attempt,
# gic is last fatal patch, modem non-fatal attempt follows).
# DSDT source: MERGED5_DSDT (default $ROOT/acpi/merged5/a71-merged5.dsl).
# Everything else (moorea-fixed tables, BootShim/DXE/EDK2 build steps) is
# identical to scripts/fd-build-windows7.sh.
# Fresh copy in tmp/phase-fd8/ every run.
# Output: out/SILICIUM_UEFI-windows8.fd. Sources config/a71.env if present
# (already-exported vars win). Fails cleanly naming the missing input.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
SCRATCH="${FD8_SCRATCH:-$ROOT/tmp/phase-fd8}"
UEFI="$SCRATCH/uefi"
WORK="$SCRATCH/work"
PATCH="$ROOT/patches/a71pkg-windows-acpi.patch"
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

# FD8 DSDT source: MERGED5_DSDT env (default merged5 under acpi/).
MERGED5_DSL="${MERGED5_DSDT:-$ROOT/acpi/merged5/a71-merged5.dsl}"

fail() { echo "BLOCKED: $*"; exit 1; }
[ -f "$PATCH" ] || fail "patch missing: $PATCH"
[ -f "$PATCH2" ] || fail "patch missing: $PATCH2"
[ -f "$PATCH_MSA" ] || fail "patch missing: $PATCH_MSA"
[ -f "$PATCH_FW" ] || fail "patch missing: $PATCH_FW"
[ -f "$PATCH_RES" ] || fail "patch missing: $PATCH_RES"
[ -f "$PATCH_RES2" ] || fail "patch missing: $PATCH_RES2"
[ -f "$PATCH_MODEM" ] || fail "patch missing: $PATCH_MODEM"
[ -f "$PATCH_GIC" ] || fail "patch missing: $PATCH_GIC"
command -v patch >/dev/null || fail "patch(1) not found"
[ -f "$MERGED5_DSL" ] || fail "MERGED5_DSDT missing: $MERGED5_DSL (FD8 DSDT source not delivered yet: wait for merge5 lane to land acpi/merged5/a71-merged5.dsl, or set MERGED5_DSDT to the merged5 DSL path; to rebuild FD7 unchanged use scripts/fd-build-windows7.sh)"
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
case "$SCRATCH" in "$ROOT"/tmp/phase-fd8|"$ROOT"/tmp/phase-fd8prep|"$ROOT"/tmp/phase-fd8prep/*) ;; *) fail "unsafe SCRATCH path: $SCRATCH";; esac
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

# 1-2. FD2 stack: windows ACPI, then moorea-fixed ACPI (stacked on 1).
apply_patch windows-acpi "$PATCH" "Platforms/Samsung/a71Pkg/a71.dsc" fatal
apply_patch moorea-fixed-acpi "$PATCH2" "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf" fatal
# 3-6. Memmap splits on MemoryMapLib.c (disjoint from 1-2 files):
# msa -> fwregions (FD4, 75 descriptors) -> reserved (78) -> reserved2 (89).
apply_patch memmap-msa "$PATCH_MSA" "$MEMMAP_C_REL" fatal
apply_patch memmap-fwregions "$PATCH_FW" "$MEMMAP_C_REL" fatal
apply_patch memmap-reserved "$PATCH_RES" "$MEMMAP_C_REL" fatal
apply_patch memmap-reserved2 "$PATCH_RES2" "$MEMMAP_C_REL" fatal
# 6b. GIC arch-timer PPIs (acpi/GIC-AUDIT.md items 14-15): Virt 27->19,
# Hyp 26->16 in a71.dsc. Dry-run: acpi/GIC-STACK-AUDIT.md (all rc0, desc 89).
apply_patch gic-timer-fix "$PATCH_GIC" "Platforms/Samsung/a71Pkg/a71.dsc" fatal
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum|19" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerVirtIntrNum|19 missing in a71.dsc"
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerHypIntrNum|16" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerHypIntrNum|16 missing in a71.dsc"
# 7. Modem negative patch (comment-only, neutral anywhere in stack):
# apply if clean, else skip + note. (After reserved2 -> gic in v7: gic is
# last fatal patch; this non-fatal modem attempt follows, per BQ position.)
apply_patch memmap-modem "$PATCH_MODEM" "$MEMMAP_C_REL" nonfatal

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

# Remaining steps replicate scripts/fd-build.sh (v1) on the phase-fd8 copy.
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
cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows8.fd"
sha256sum "$ROOT/out/SILICIUM_UEFI-windows8.fd"
stat -c 'size %s' "$ROOT/out/SILICIUM_UEFI-windows8.fd"
echo "Windows FD v8: out/SILICIUM_UEFI-windows8.fd"
