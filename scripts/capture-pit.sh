#!/usr/bin/env bash
# capture-pit.sh — one-command same-session PIT gate (Download mode only).
# Captures `heimdall print-pit` (PATH-resolved) into the dump file, parses
# it with scripts/pit-parse.py, and applies the size gate. NEVER flashes
# anything; flashing stays with scripts/flash-a71-boot.sh.
#
# PIT parser contract (scripts/pit-parse.py, quoted; same gate logic as
# scripts/flash-a71-boot.sh — do not diverge): success prints
#   BOOT raw_token=<tok> parsed_int=<value>
# then BOOT line(s); exit 0 found. Absent/unreadable:
#   BOOT-SIZE-NOT-FOUND
# exit 2. Parser performs NO multiplication/conversion. This script
# applies BOOT_bytes = parsed_int * 4096 (block count x 4096 B).
# Gate: image size must be <= BOOT_bytes else STOP — do not flash.
#
# Overwrite behaviour: ALWAYS writes a fresh capture (no refuse-on-
# existing), so a same-session dump replaces the stale 389B junk dump at
# the default path. Prints both old_size and new_size every run.
#
# Exit: 0 PIT-GO; 2 PIT-STOP rc2 (parser); 3 PIT-STOP-TOO-SMALL (or
# img missing); 4 PIT-STOP-HEIMDALL rc=<n> (heimdall missing/rc!=0/
# no output — dump file still written for diagnosis).
set -u

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/tmp/phase-flash-pit.txt"
IMG="$ROOT/out/Mu-a71-boot-bisect.img"

usage() {
  echo "usage: capture-pit.sh [--out FILE] [--img FILE]" >&2
}

while [ $# -gt 0 ]; do
  case "$1" in
    --out) [ $# -ge 2 ] || { usage; exit 1; }; OUT="$2"; shift 2 ;;
    --img) [ $# -ge 2 ] || { usage; exit 1; }; IMG="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    --*) echo "REFUSE: unknown option $1" >&2; usage; exit 1 ;;
    *) echo "REFUSE: unexpected argument $1" >&2; usage; exit 1 ;;
  esac
done

# Refuse --out == --img before any write: the redirect below truncates OUT,
# so a same-file IMG (same path, alias, symlink, or hardlink) would be
# destroyed before the parser/size gate ever reads it.
canon_same_file() {
  realpath -m -- "$1" 2>/dev/null || readlink -f -- "$1" 2>/dev/null || printf '%s\n' "$1"
}
OUT_CANON="$(canon_same_file "$OUT")"
IMG_CANON="$(canon_same_file "$IMG")"
SAME_FILE=0
if [ -n "$OUT_CANON" ] && [ "$OUT_CANON" = "$IMG_CANON" ]; then
  SAME_FILE=1
elif [ -e "$OUT" ] && [ -e "$IMG" ]; then
  OUT_ID="$(stat -c '%d:%i' -- "$OUT" 2>/dev/null || true)"
  IMG_ID="$(stat -c '%d:%i' -- "$IMG" 2>/dev/null || true)"
  if [ -n "$OUT_ID" ] && [ "$OUT_ID" = "$IMG_ID" ]; then SAME_FILE=1; fi
fi
if [ "$SAME_FILE" -eq 1 ]; then
  echo "REFUSE rc1: --out and --img are the same file (out=$OUT img=$IMG); refusing to overwrite image" >&2
  exit 1
fi

OLD_SIZE=0
if [ -f "$OUT" ]; then
  OLD_SIZE="$(stat -c%s -- "$OUT" 2>/dev/null || echo 0)"
fi

OUT_DIR="$(dirname -- "$OUT")"
if ! mkdir -p -- "$OUT_DIR"; then
  echo "PIT-STOP-HEIMDALL rc=1 out=$OUT old_size=$OLD_SIZE new_size=0 (cannot create out dir: $OUT_DIR)"
  exit 4
fi

# Fresh capture: stdout+stderr to OUT (redirect creates/truncates the
# dump even when heimdall is missing or fails, for diagnosis).
heimdall print-pit >"$OUT" 2>&1
HEIM_RC=$?
NEW_SIZE=0
if [ -f "$OUT" ]; then
  NEW_SIZE="$(stat -c%s -- "$OUT" 2>/dev/null || echo 0)"
fi
echo "pit_capture out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE heimdall_rc=$HEIM_RC"

if [ "$HEIM_RC" -ne 0 ] || [ "$NEW_SIZE" -eq 0 ]; then
  echo "PIT-STOP-HEIMDALL rc=$HEIM_RC out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE"
  exit 4
fi

# PIT parse. Parser rc2 (BOOT-SIZE-NOT-FOUND) -> PIT-STOP rc2, exit 2.
PIT_OUT="$(python3 "$ROOT/scripts/pit-parse.py" "$OUT" 2>&1)"
PIT_RC=$?
printf '%s\n' "$PIT_OUT"
if [ "$PIT_RC" -ne 0 ]; then
  echo "PIT-STOP rc$PIT_RC"
  exit 2
fi
PARSED_INT="$(printf '%s\n' "$PIT_OUT" | sed -n 's/.*parsed_int=\([0-9][0-9]*\).*/\1/p' | head -n 1)"
case "$PARSED_INT" in
  ''|*[!0-9]*) echo "PIT-STOP rc2 (no parsed_int in parser output)"; exit 2 ;;
esac
BOOT_BYTES=$((PARSED_INT * 4096))
echo "BOOT_bytes=parsed_int*4096=$BOOT_BYTES"

# Size gate: BOOT_bytes >= img size -> PIT-GO, else PIT-STOP-TOO-SMALL.
if [ ! -f "$IMG" ]; then
  echo "PIT-STOP-IMG-MISSING BOOT_bytes=$BOOT_BYTES img=$IMG (image not found)"
  exit 3
fi
IMG_SIZE="$(stat -c%s -- "$IMG")" || {
  echo "PIT-STOP-IMG-MISSING BOOT_bytes=$BOOT_BYTES img=$IMG (cannot stat)"
  exit 3
}
if [ "$BOOT_BYTES" -ge "$IMG_SIZE" ]; then
  echo "PIT-GO BOOT_bytes=$BOOT_BYTES img=$IMG_SIZE"
  exit 0
fi
echo "PIT-STOP-TOO-SMALL BOOT_bytes=$BOOT_BYTES img=$IMG_SIZE"
exit 3
