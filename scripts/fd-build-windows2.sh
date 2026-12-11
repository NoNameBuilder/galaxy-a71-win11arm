#!/usr/bin/env bash
# Windows-variant FD build v2: v1 stack (patches/a71pkg-windows-acpi.patch)
# + patches/a71pkg-moorea-fixed-acpi.patch (drop CSRT/MCFG from AcpiTables.inf)
# + acpi/moorea-fixed/*.aml replacing pristine Moorea tables + merged DSDT
# (acpi/merged/a71-merged.dsl). Fresh copy in tmp/phase-fd2/ every run.
# Output: out/SILICIUM_UEFI-windows2.fd. Sources config/a71.env if present
# (already-exported vars win). Fails cleanly naming the missing input.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
SCRATCH="$ROOT/tmp/phase-fd2"
UEFI="$SCRATCH/uefi"
WORK="$SCRATCH/work"
PATCH="$ROOT/patches/a71pkg-windows-acpi.patch"
PATCH2="$ROOT/patches/a71pkg-moorea-fixed-acpi.patch"
MERGED_DSL="$ROOT/acpi/merged/a71-merged.dsl"
MOOREA_FIXED="$ROOT/acpi/moorea-fixed"

if [ -f config/a71.env ]; then
  while IFS='=' read -r k v; do
    case "$k" in ''|'#'*) continue;; esac
    [ -n "${!k:-}" ] && continue
    export "$k=$v"
  done < config/a71.env
fi

fail() { echo "BLOCKED: $*"; exit 1; }
[ -f "$PATCH" ] || fail "patch missing: $PATCH"
[ -f "$PATCH2" ] || fail "patch missing: $PATCH2"
command -v patch >/dev/null || fail "patch(1) not found"
[ -f "$MERGED_DSL" ] || fail "merged DSL missing: $MERGED_DSL"
[ -d "$MOOREA_FIXED" ] || fail "moorea-fixed dir missing: $MOOREA_FIXED"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  [ -f "$MOOREA_FIXED/$t.aml" ] || fail "moorea-fixed AML missing: $MOOREA_FIXED/$t.aml"
done
command -v iasl >/dev/null || fail "iasl not found (needed to compile $MERGED_DSL)"
[ -n "${A71_STOCK_XBL:-}" ] || fail "A71_STOCK_XBL unset: set to stock A71 xbl.img/xbl.elf path (DXE volume, UFSDxe GUID 0D35CD8E-97EA-4F9A-96AF-0F0D89F76567)"
[ -f "$A71_STOCK_XBL" ] || fail "A71_STOCK_XBL not found: $A71_STOCK_XBL"
[ -n "${MU_EDK2_DIR:-}" ] || fail "MU_EDK2_DIR unset (Mu_Basecore feed with BaseTools/Source/C/bin/GenFw)"
[ -f "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw missing under $MU_EDK2_DIR (build BaseTools first)"
[ -n "${A71_CLANG_BIN:-}" ] || fail "A71_CLANG_BIN unset (clang/lld-link dir)"
[ -x "$A71_CLANG_BIN/clang" ] || fail "clang missing under $A71_CLANG_BIN"
SRC="${MU_SILICIUM_SRC:-$ROOT/tmp/reference/mu-silicium}"
[ -f "$SRC/Platforms/Samsung/a71Pkg/a71.dsc" ] || fail "a71Pkg absent: set MU_SILICIUM_SRC (searched $SRC)"

# Fresh copy (scratch only; guard the rm -rf target before deleting).
case "$UEFI" in "$ROOT"/tmp/phase-fd2/uefi) ;; *) fail "unsafe UEFI path: $UEFI";; esac
case "$WORK" in "$ROOT"/tmp/phase-fd2/work) ;; *) fail "unsafe WORK path: $WORK";; esac
rm -rf "$UEFI" "$WORK"
mkdir -p "$SCRATCH"
rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"

patch -p1 -d "$UEFI" < "$PATCH" || fail "cannot apply $PATCH to $UEFI"
patch -p1 -d "$UEFI" < "$PATCH2" || fail "cannot apply $PATCH2 to $UEFI (stacked on a71pkg-windows-acpi.patch)"

# Moorea common tables: moorea-fixed AMLs replace pristine at the path the
# v1 AcpiTables.inf resolves (Silicium-ACPI/Silicon/Qualcomm/Moorea/).
# CSRT/MCFG are dropped: INF lines removed by $PATCH2, files deleted here.
MOOREA_DIR="$UEFI/Silicium-ACPI/Silicon/Qualcomm/Moorea"
[ -d "$MOOREA_DIR" ] || fail "Moorea dir missing in copied tree: $MOOREA_DIR"
for t in APIC DBG2 FACP FACS GTDT IORT PPTT; do
  cp "$MOOREA_FIXED/$t.aml" "$MOOREA_DIR/$t.aml"
done
rm -f "$MOOREA_DIR/CSRT.aml" "$MOOREA_DIR/MCFG.aml"

# Merged DSDT candidate replaces the old acpi/DSDT.aml at the v1 path.
iasl -p "$SCRATCH/DSDT" "$MERGED_DSL" || fail "iasl failed on $MERGED_DSL"
[ -f "$SCRATCH/DSDT.aml" ] || fail "merged DSDT.aml not produced at $SCRATCH/DSDT.aml"
mkdir -p "$UEFI/Silicium-ACPI/Platforms/Samsung/a71"
cp "$SCRATCH/DSDT.aml" "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml"

# Remaining steps replicate scripts/fd-build.sh (v1) on the phase-fd2 copy.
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
cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows2.fd"
sha256sum "$ROOT/out/SILICIUM_UEFI-windows2.fd"
stat -c 'size %s' "$ROOT/out/SILICIUM_UEFI-windows2.fd"
echo "Windows FD v2: out/SILICIUM_UEFI-windows2.fd"
