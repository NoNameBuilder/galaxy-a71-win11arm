#!/bin/sh
# Build the two files the phone needs from the verified UUP set:
#
#   tmp/uup/media/install.esd   Windows 11 Pro, ARM64 (solid)
#   tmp/uup/media/boot.wim      WinPE, one image, with our \a71 scripts
#
# Both come straight out of the metadata ESD with wimlib; the OS tree is never
# applied, so no 16 GiB ISO directory and no ISO are created.  The small
# package .cab files are captured into temp .esd files because the install
# image references their data.
#
# The WinPE image is WinRE (index 2, ~447 MB): it carries cmd.exe, diskpart,
# Dism, bcdboot and storufs.sys.  The Setup Media image (index 1) has no
# diskpart and no bcdboot, so it cannot run the install.  winpeshl.ini is
# replaced so that our startnet.cmd runs instead of the recovery app.
set -eu

ROOT=$(cd "$(dirname "$0")/.." && pwd)
FILES="$ROOT/tmp/uup/files"
META="$FILES/professional_en-us.esd"
WORK="$ROOT/tmp/uup/media"
TEMP="$WORK/temp"
BUNDLE="$WORK/bundle"

[ -f "$META" ] || { echo "no metadata ESD at $META" >&2; exit 2; }

rm -rf "$WORK"
mkdir -p "$TEMP" "$BUNDLE"

echo "== packages -> temp esd"
for file in $(find "$FILES" -maxdepth 1 -type f -iname '*.cab' \
    ! -iname '*windows1*-kb*' ! -iname 'ssu-*' \
    ! -iname '*desktopdeployment*' ! -iname '*aggregatedmetadata*' | sort); do
  name=$(basename "$file" .cab)
  mkdir -p "$WORK/extract"
  cabextract -q -k -d "$WORK/extract" "$file" || { echo "cabextract failed: $name" >&2; exit 1; }
  wimlib-imagex capture "$WORK/extract" "$TEMP/$name.esd" \
      --no-acls --norpfix "Edition Package" "Edition Package" >/dev/null
  rm -rf "$WORK/extract"
  echo "   $name"
done

# WinRE (image 2) is the PE that carries the tools the install needs:
# diskpart, Dism, bcdboot and storufs.sys. The Setup Media image (1) has no
# diskpart or bcdboot at all.
echo "== WinPE (metadata image 2, WinRE)"
wimlib-imagex export "$META" 2 "$WORK/boot.wim" \
    "Microsoft Windows PE (A71)" "Microsoft Windows PE (A71)" --boot --compress=LZX

echo "== the A71 scripts"
python3 "$ROOT/scripts/a71-install-stage.py" --out "$BUNDLE" --media Y: >/dev/null

printf '[LaunchApps]\n%%SYSTEMROOT%%\\System32\\cmd.exe,/c X:\\Windows\\System32\\startnet.cmd\n' \
    > "$BUNDLE/winpeshl.ini"

echo "== install A71Guard in the WinPE SYSTEM hive"
python3 "$ROOT/scripts/patch-winpe.py" --wim "$WORK/boot.wim" \
    --driver "$BUNDLE/drivers/A71Guard.sys"

{
  echo "add $BUNDLE/startnet.cmd /Windows/System32/startnet.cmd"
  echo "add $BUNDLE/winpeshl.ini /Windows/System32/winpeshl.ini"
  echo "add $BUNDLE/diskpart.txt /a71/diskpart.txt"
  echo "add $BUNDLE/install.cmd /a71/install.cmd"
  echo "add $BUNDLE/README.txt /a71/README.txt"
  echo "add $BUNDLE/BCD /a71/BCD"
  echo "add $BUNDLE/a71lun0.exe /a71/a71lun0.exe"
  echo "add $BUNDLE/drivers/A71Touch.sys /a71/drivers/A71Touch.sys"
  echo "add $BUNDLE/drivers/A71Touch.inf /a71/drivers/A71Touch.inf"
  echo "add $BUNDLE/drivers/A71Touch.cat /a71/drivers/A71Touch.cat"
  echo "add $BUNDLE/drivers/A71Guard.sys /a71/drivers/A71Guard.sys"
  echo "add $BUNDLE/drivers/A71Guard.inf /a71/drivers/A71Guard.inf"
  echo "add $BUNDLE/drivers/A71Guard.cat /a71/drivers/A71Guard.cat"
  for f in "$BUNDLE"/gpt/*.bin; do
    echo "add $f /a71/gpt/$(basename "$f")"
  done
  (cd "$BUNDLE/efi" && find . -type f -print) | while IFS= read -r rel; do
    rel=${rel#./}
    echo "add $BUNDLE/efi/$rel /a71/efi/$rel"
  done
} > "$WORK/wim-update.txt"
wimlib-imagex update "$WORK/boot.wim" 1 < "$WORK/wim-update.txt" >/dev/null
rm -f "$WORK/wim-update.txt"

echo "== install.esd (metadata image 3, solid, refs)"
# The payload packages are *.ESD (upper case) in the set and the metadata is
# *.esd (lower case): a plain *.esd glob silently drops the 1.5 GiB of payload.
refs=
for f in "$FILES"/*.esd "$FILES"/*.ESD "$TEMP"/*.esd "$TEMP"/*.ESD; do
  [ -e "$f" ] || continue
  refs="$refs --ref=$f"
done
# shellcheck disable=SC2086
wimlib-imagex export "$META" 3 "$WORK/install.esd" "Windows 11 Pro" \
    --solid --compress=LZMS $refs

rm -rf "$TEMP"
ls -l "$WORK/install.esd" "$WORK/boot.wim"
sha256sum "$WORK/install.esd" "$WORK/boot.wim"
df -h "$ROOT" | tail -1
