#!/bin/sh
# Build the ARM64 WinPE disk probe with clang-cl + lld-link and no CRT.
# kernel32.lib is generated from kernel32.def by llvm-dlltool, so the SDK's
# user-mode libraries are not needed (only their headers).
set -eu

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
DRV="$ROOT/tmp/drv"
SDK="$DRV/sdk"
VER=10.0.28000.0
OUT="$ROOT/tmp/pe-probe"

if [ ! -d "$SDK/c/Include/$VER/um" ]; then
  echo "SDK headers not found at $SDK (see docs/touch/TOUCH-PLAN.md)" >&2
  exit 2
fi

mkdir -p "$OUT"

llvm-dlltool -m arm64 -d "$HERE/kernel32.def" -l "$OUT/kernel32.lib"

CFLAGS="--target=aarch64-pc-windows-msvc -O1 -GS- -W3 -D_ARM64_ -DARM64 -DWIN32_LEAN_AND_MEAN=1 -Wno-unused-but-set-variable"
INCLUDES="-I $SDK/c/Include/$VER/um -I $SDK/c/Include/$VER/shared -I $SDK/c/Include/$VER/ucrt"

# shellcheck disable=SC2086
clang-cl $CFLAGS $INCLUDES -Fo"$OUT/probe.obj" -c "$HERE/probe.c"

lld-link /nologo /subsystem:console /machine:arm64 /entry:probe_main \
  /nodefaultlib /debug:none /out:"$OUT/probe.exe" \
  "$OUT/probe.obj" "$OUT/kernel32.lib"

llvm-readobj --file-headers --coff-imports "$OUT/probe.exe" |
  sed -n 's/^  Machine: /machine=/p; s/^  Name: /import=/p'

echo "built $OUT/probe.exe ($(wc -c < "$OUT/probe.exe") bytes)"
