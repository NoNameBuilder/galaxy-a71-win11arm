#!/bin/sh
# Build A71Guard.sys (ARM64, WDM disk lower filter) with the WDK fetched into
# tmp/drv. No Visual Studio, no MSBuild: clang-cl compiles, lld-link links.
set -eu

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
DRV="$ROOT/tmp/drv"
WDK="$DRV/wdk"
SDK="$DRV/sdk"
VER=10.0.28000.0
OUT="$HERE/out"

if [ ! -d "$WDK/c/Include/$VER/km" ]; then
  echo "WDK not found at $WDK" >&2
  exit 2
fi

mkdir -p "$OUT"

INCLUDES="
-I $WDK/c/Include/$VER/km
-I $WDK/c/Include/$VER/km/crt
-I $WDK/c/Include/$VER/km/inc
-I $WDK/c/Include/$VER/shared
-I $SDK/c/Include/$VER/shared
-I $SDK/c/Include/$VER/ucrt
"

CFLAGS="--target=aarch64-pc-windows-msvc -O2 -GS- -W3 -Wno-ignored-pragma-intrinsic -Wno-unknown-pragmas -Wno-pragma-pack -Wno-nonportable-include-path -Wno-microsoft-enum-forward-reference -Wno-unused-but-set-variable -Wno-ignored-attributes -Wno-visibility -Wno-microsoft-anon-tag -D_ARM64_ -DARM64 -DWIN32_LEAN_AND_MEAN=1"

echo "clang-cl: $(${CLANG_CL:-clang-cl} --version | head -1)"
for f in GuardCore.c A71Guard.c; do
  echo "  cc $f"
  # shellcheck disable=SC2086
  ${CLANG_CL:-clang-cl} $CFLAGS $INCLUDES -Fo"$OUT/${f%.c}.obj" -c "$HERE/$f"
done

KM="$WDK/c/Lib/$VER/km/ARM64"
LIBS="$KM/ntoskrnl.lib $KM/hal.lib $KM/bufferoverflowfastfailk.lib"

echo "  link A71Guard.sys"
# shellcheck disable=SC2086
${LLD_LINK:-lld-link} /nologo /Brepro /subsystem:native /driver /machine:arm64 \
  /entry:DriverEntry /nodefaultlib /debug:none \
  /out:"$OUT/A71Guard.sys" \
  "$OUT/GuardCore.obj" "$OUT/A71Guard.obj" \
  $LIBS

sh "$ROOT/windrv/test-sign/sign.sh" "$OUT/A71Guard.sys"
python3 "$ROOT/scripts/a71-catalog.py" --inf "$HERE/A71Guard.inf" \
  --sys "$OUT/A71Guard.sys" --out "$OUT/A71Guard.cat"
echo "built $OUT/A71Guard.sys ($(wc -c < "$OUT/A71Guard.sys") bytes)"
