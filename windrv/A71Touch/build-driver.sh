#!/bin/sh
# Build A71Touch.sys (ARM64, KMDF HID miniport) with the WDK that was fetched
# into tmp/drv. No Visual Studio, no MSBuild: clang-cl compiles, lld-link links.
#
# Run from anywhere; paths are relative to this script.
set -eu

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
DRV="$ROOT/tmp/drv"
WDK="$DRV/wdk"
SDK="$DRV/sdk"
VER=10.0.28000.0
WDF=1.35
OUT="$HERE/out"

if [ ! -d "$WDK/c/Include/$VER" ]; then
  echo "WDK not found at $WDK (see docs/touch/TOUCH-PLAN.md)" >&2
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
-I $DRV/wdfinc
-I $WDK/c/Include/wdf/kmdf/$WDF
"

CFLAGS="--target=aarch64-pc-windows-msvc -O2 -GS- -W3 -Wno-ignored-pragma-intrinsic -Wno-unknown-pragmas -Wno-pragma-pack -Wno-nonportable-include-path -Wno-microsoft-enum-forward-reference -Wno-unused-but-set-variable -D_ARM64_ -DARM64 -DWIN32_LEAN_AND_MEAN=1"

echo "clang-cl: $(${CLANG_CL:-clang-cl} --version | head -1)"
for f in Transport.c Report.c A71Touch.c; do
  echo "  cc $f"
  # shellcheck disable=SC2086
  ${CLANG_CL:-clang-cl} $CFLAGS $INCLUDES -Fo"$OUT/${f%.c}.obj" -c "$HERE/$f"
done

LIB="$WDK/c/Lib/wdf/kmdf/ARM64/$WDF"
LIBS="$LIB/wdfdriverentry.lib $LIB/wdfldr.lib"
KM="$WDK/c/Lib/$VER/km/ARM64"
if [ -d "$KM" ]; then
  LIBS="$LIBS $KM/ntoskrnl.lib $KM/hal.lib $KM/bufferoverflowfastfailk.lib"
fi

echo "  link A71Touch.sys"
# shellcheck disable=SC2086
${LLD_LINK:-lld-link} /nologo /Brepro /subsystem:native /driver /machine:arm64 \
  /entry:FxDriverEntry /nodefaultlib /debug:none \
  /out:"$OUT/A71Touch.sys" \
  "$OUT/Transport.obj" "$OUT/Report.obj" "$OUT/A71Touch.obj" \
  $LIBS

sh "$ROOT/windrv/test-sign/sign.sh" "$OUT/A71Touch.sys"
python3 "$ROOT/scripts/a71-catalog.py" --inf "$HERE/A71Touch.inf" \
  --sys "$OUT/A71Touch.sys" --out "$OUT/A71Touch.cat"
echo "built $OUT/A71Touch.sys ($(wc -c < "$OUT/A71Touch.sys") bytes)"
