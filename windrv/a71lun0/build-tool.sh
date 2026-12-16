#!/bin/sh
# Build a71lun0.exe (ARM64, user-mode console tool, no CRT) with clang-cl and
# lld-link. Only kernel32 is imported; the import library is generated from
# kernel32.def with llvm-dlltool.
set -eu

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
DRV="$ROOT/tmp/drv"
WDK="$DRV/wdk"
SDK="$DRV/sdk"
VER=10.0.28000.0
OUT="$HERE/out"
UEFI_LIB="$ROOT/../a71/uefi/Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib"

if [ ! -d "$SDK/c/Include/$VER/um" ]; then
  echo "SDK not found at $SDK" >&2
  exit 2
fi

mkdir -p "$OUT"

# The WDK/SDK headers are authored for a case-insensitive filesystem. Make
# lowercase symlinks next to the mixed-case headers in the scratch SDK tree so
# clang-cl on Linux resolves #include <winbase.h> and friends.
for d in "$SDK/c/Include/$VER/um" "$SDK/c/Include/$VER/shared" \
         "$SDK/c/Include/$VER/ucrt" "$SDK/c/Include/$VER/ucrt/sys" \
         "$WDK/c/Include/$VER/shared"; do
  [ -d "$d" ] || continue
  for f in "$d"/*.h "$d"/*.H; do
    [ -e "$f" ] || continue
    b=$(basename "$f")
    l=$(printf '%s' "$b" | tr 'A-Z' 'a-z')
    if [ "$b" != "$l" ] && [ ! -e "$d/$l" ]; then
      ln -s "$b" "$d/$l"
    fi
  done
done
for dll in kernel32 advapi32; do
  llvm-dlltool -m arm64 -d "$HERE/$dll.def" -l "$OUT/$dll.lib"
done

INCLUDES="
-I $WDK/c/Include/$VER/km
-I $WDK/c/Include/$VER/km/crt
-I $WDK/c/Include/$VER/km/inc
-I $SDK/c/Include/$VER/um
-I $SDK/c/Include/$VER/shared
-I $SDK/c/Include/$VER/ucrt
-I $WDK/c/Include/$VER/shared
-I $HERE/../A71Guard
-I $UEFI_LIB
"

CFLAGS="--target=aarch64-pc-windows-msvc -O2 -GS- -fno-builtin -W3 -Wno-ignored-pragma-intrinsic -Wno-unknown-pragmas -Wno-pragma-pack -Wno-nonportable-include-path -Wno-microsoft-enum-forward-reference -D_ARM64_ -DARM64 -DWIN32_LEAN_AND_MEAN=1"

echo "clang-cl: $(${CLANG_CL:-clang-cl} --version | head -1)"
for f in "$HERE/a71lun0.c" "$UEFI_LIB/A71Lun0Core.c"; do
  b=$(basename "$f" .c)
  echo "  cc $b.c"
  # shellcheck disable=SC2086
  ${CLANG_CL:-clang-cl} $CFLAGS $INCLUDES -Fo"$OUT/$b.obj" -c "$f"
done

echo "  link a71lun0.exe"
# shellcheck disable=SC2086
${LLD_LINK:-lld-link} /nologo /Brepro /subsystem:console /machine:arm64 \
  /entry:mainCRTStartup /nodefaultlib /debug:none \
  /out:"$OUT/a71lun0.exe" \
  "$OUT/a71lun0.obj" "$OUT/A71Lun0Core.obj" "$OUT/kernel32.lib" "$OUT/advapi32.lib"

echo "built $OUT/a71lun0.exe ($(wc -c < "$OUT/a71lun0.exe") bytes)"
