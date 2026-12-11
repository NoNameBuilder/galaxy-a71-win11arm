#!/usr/bin/env bash
# Host-side a71 FD build: replicate hakios fdbuild.sh intent (not its
# hardcoded paths). Requires:
#   A71_STOCK_XBL   stock A71 xbl.img/xbl.elf (DXE volume source)
#   MU_EDK2_DIR     Mu_Basecore feed with BaseTools (GenFw built)
#   A71_CLANG_BIN   clang/lld toolchain dir for CLANGPDB
#   MU_SILICIUM_DIR Mu-Silicium tree (default: copied to tmp/fdbuild/uefi
#                   from MU_SILICIUM_SRC if set, else tmp/reference/mu-silicium)
# Stock DXE .efi outputs are gitignored; only logs/hashes are kept.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
WORK="$ROOT/tmp/fdbuild/work"
UEFI="$ROOT/tmp/fdbuild/uefi"

fail() { echo "BLOCKED: $*"; exit 1; }
[ -n "${A71_STOCK_XBL:-}" ] || fail "A71_STOCK_XBL unset: set to stock A71 xbl.img/xbl.elf path (DXE volume, UFSDxe GUID 0D35CD8E-97EA-4F9A-96AF-0F0D89F76567)"
[ -f "$A71_STOCK_XBL" ] || fail "A71_STOCK_XBL not found: $A71_STOCK_XBL"
[ -n "${MU_EDK2_DIR:-}" ] || fail "MU_EDK2_DIR unset (Mu_Basecore feed with BaseTools/Source/C/bin/GenFw)"
[ -f "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw missing under $MU_EDK2_DIR (build BaseTools first)"
[ -n "${A71_CLANG_BIN:-}" ] || fail "A71_CLANG_BIN unset (clang/lld-link dir)"
[ -x "$A71_CLANG_BIN/clang" ] || fail "clang missing under $A71_CLANG_BIN"

if [ ! -f "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" ]; then
  SRC="${MU_SILICIUM_SRC:-$ROOT/tmp/reference/mu-silicium}"
  [ -f "$SRC/Platforms/Samsung/a71Pkg/a71.dsc" ] || fail "a71Pkg absent: clone Mu-Silicium (with a71Pkg) or set MU_SILICIUM_SRC (searched $SRC)"
  mkdir -p tmp/fdbuild
  rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"
fi

mkdir -p "$WORK/edk2-conf"
CONF="$WORK/edk2-conf"
for n in target tools_def build_rule; do
  [ -f "$CONF/$n.txt" ] || cp "$MU_EDK2_DIR/BaseTools/Conf/$n.template" "$CONF/$n.txt"
done

# Stock A71 DXE drivers (UFSDxe must be the phone's own: phoenix one resets).
python3 scripts/extract-stock-drivers.py "$A71_STOCK_XBL" "$UEFI/Binaries/a71/QcomPkg/Drivers"

rm -f "$UEFI/BootShim/BootShim.elf" "$UEFI/BootShim/BootShim.bin"
make -C "$UEFI/BootShim" REQUIRES_KERNEL_HEADER=1 FD_BASE=0x9FC00000 FD_SIZE=0x300000

export WORKSPACE="$UEFI"
export EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"
export CONF_PATH="$CONF"
# Silicium-ACPI entries mirror sister DeviceBuild.py PackagesPath (needed by
# the Windows variant's a71/AcpiTables.inf; harmless for the plain build).
export PACKAGES_PATH="$UEFI:$UEFI/Platforms/Samsung:$UEFI/Common/Mu:$UEFI/Common/Mu_OEM_Sample:$MU_EDK2_DIR:$UEFI/Silicon/Qualcomm:$UEFI/Silicon/Silicium:$UEFI/Silicium-ACPI:$UEFI/Silicium-ACPI/Platforms/Samsung:$UEFI/Silicium-ACPI/Silicon/Qualcomm${UNIXNU_PACKAGES:+:$UNIXNU_PACKAGES}"
export PYTHON_COMMAND=python3
export PATH="$MU_EDK2_DIR/BaseTools/BinWrappers/PosixLike:$MU_EDK2_DIR/BaseTools/Source/C/bin:$PATH"
export CLANG_BIN="${A71_CLANG_BIN%/}/"   # EDK2 concatenates CLANG_BIN+clang verbatim
export SOURCE_DATE_EPOCH=$(git -C "$UEFI" log -1 --format=%ct 2>/dev/null || echo 0)
cd "$UEFI"
build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b "${FD_BUILD_TYPE:-DEBUG}" -t CLANGPDB -n 4 \
  -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 \
  -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0
echo "FD built: $UEFI/Build/a71Pkg/${FD_BUILD_TYPE:-DEBUG}_CLANGPDB/FV/SILICIUM_UEFI.fd"
