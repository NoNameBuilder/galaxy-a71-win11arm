#!/usr/bin/env bash
# Windows-variant FD build: phase-2 fd-build.sh flow + a71pkg-windows-acpi.patch
# (ACPI component on, Darwin loader DXEs off) + A71 DSDT AML in the copied tree.
# Output: out/SILICIUM_UEFI-windows.fd. Sources config/a71.env if present
# (already-exported vars win). Fails cleanly naming the missing input.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$PWD
UEFI="$ROOT/tmp/fdbuild/uefi"
PATCH="$ROOT/patches/a71pkg-windows-acpi.patch"

if [ -f config/a71.env ]; then
  while IFS='=' read -r k v; do
    case "$k" in ''|'#'*) continue;; esac
    [ -n "${!k:-}" ] && continue
    export "$k=$v"
  done < config/a71.env
fi

fail() { echo "BLOCKED: $*"; exit 1; }
[ -f "$PATCH" ] || fail "patch missing: $PATCH"
command -v patch >/dev/null || fail "patch(1) not found"

# Fresh copy gets the patch; an existing copy gets it if not yet applied.
if [ ! -f "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" ]; then
  SRC="${MU_SILICIUM_SRC:-$ROOT/tmp/reference/mu-silicium}"
  [ -f "$SRC/Platforms/Samsung/a71Pkg/a71.dsc" ] || fail "a71Pkg absent: set MU_SILICIUM_SRC (searched $SRC)"
  mkdir -p tmp/fdbuild
  rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"
fi
if patch -p1 -d "$UEFI" --dry-run -R < "$PATCH" >/dev/null 2>&1; then
  echo "patch already applied: patches/a71pkg-windows-acpi.patch"
else
  patch -p1 -d "$UEFI" < "$PATCH" || fail "cannot apply $PATCH to $UEFI"
fi

# DSDT AML: build from acpi/a71.dsl (reused as-is, see acpi/AUDIT.md).
if command -v iasl >/dev/null; then
  iasl -p acpi/DSDT acpi/a71.dsl >/dev/null || fail "iasl failed on acpi/a71.dsl (see make acpi)"
fi
[ -f acpi/DSDT.aml ] || fail "acpi/DSDT.aml missing and iasl unavailable to build it"
mkdir -p "$UEFI/Silicium-ACPI/Platforms/Samsung/a71"
cp acpi/DSDT.aml "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml"

bash scripts/fd-build.sh

FD="$UEFI/Build/a71Pkg/${FD_BUILD_TYPE:-DEBUG}_CLANGPDB/FV/SILICIUM_UEFI.fd"
[ -f "$FD" ] || fail "FD not produced at $FD"
mkdir -p out
cp "$FD" out/SILICIUM_UEFI-windows.fd
sha256sum out/SILICIUM_UEFI-windows.fd
stat -c 'size %s' out/SILICIUM_UEFI-windows.fd
echo "Windows FD: out/SILICIUM_UEFI-windows.fd"
