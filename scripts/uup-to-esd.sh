#!/bin/sh
# Turn the fetched UUP file set into install.esd + boot.wim, without an ISO.
#
# The upstream Linux converter assumes a desktop with room for ISODIR *and* an
# ISO. Here we only need the two files that go to the phone, so this script
# runs a patched copy of the converter that
#   1. deletes each .cab right after capturing it into a temp .esd,
#   2. drops the ISO payload tree once boot.wim is built,
#   3. stops after the install.esd export (no ISO, no cleanup of the result).
#
# Compression is solid (esd): 26200 arm64 images are ~3.5 GB that way.
set -eu

ROOT=$(cd "$(dirname "$0")/.." && pwd)
CONV="$ROOT/tmp/uup/conv"
FILES="$ROOT/tmp/uup/files"
WORK="$ROOT/tmp/uup/work"

[ -x "$CONV/convert.sh" ] || { echo "no converter at $CONV" >&2; exit 2; }
[ -d "$FILES" ] || { echo "no UUP files at $FILES" >&2; exit 2; }

mkdir -p "$WORK"
cp "$CONV/convert.sh" "$WORK/convert-local.sh"
chmod +x "$WORK/convert-local.sh"

python3 - "$WORK/convert-local.sh" <<'PY'
import sys
p = sys.argv[1]
s = open(p).read()

# 1. the source cab is no longer needed once its package is a temp .esd
old = '''  errorHandler $? "Failed to create $fileName.esd"

  rm -rf "$extractDir"'''
new = '''  errorHandler $? "Failed to create $fileName.esd"

  rm -rf "$extractDir"
  rm -f "$file"                     # the temp .esd is the reference copy now'''
assert old in s
s = s.replace(old, new)

# 2. the applied tree is only needed until boot.wim exists
old = '''echo ""
indexesExported=0'''
new = '''# the install image is assembled from the metadata and the temp .esd refs, not
# from this tree: keep only what the phone needs
rm -rf ISODIR/Windows ISODIR/ProgramData ISODIR/Program\\ Files ISODIR/Program\\ Files\\ \\(x86\\)
rm -rf ISODIR/setup.exe ISODIR/sources/setup.exe
ls -d ISODIR/sources/* 2>/dev/null

echo ""
indexesExported=0'''
assert old in s
s = s.replace(old, new)

# 3. stop after the export: no ISO
old = '''info=`wimlib-imagex info "$firstMetadata" 3`'''
new = '''echo "install image done: ISODIR/sources/install.$type"
ls -l ISODIR/sources/install.$type ISODIR/sources/boot.wim
exit 0

info=`wimlib-imagex info "$firstMetadata" 3`'''
assert old in s
s = s.replace(old, new)

open(p, "w").write(s)
print("patched", p)
PY

cd "$WORK"
exec ./convert-local.sh esd "$FILES"
