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
# Capture goes to a temp file in the out dir, capped at 1048576 bytes,
# then installed. A failed heimdall (rc!=0) whose temp nevertheless
# parses as a PIT is NOT installed (previous dump preserved/absent):
# that dump was never validated in this session, yet a later session
# would trust it as same-session. Unparseable/empty failure output is
# installed as before, for diagnosis. Invalid OUT (empty, trailing
# slash, existing non-regular, read-only, overlong basename) and empty
# IMG refuse rc1 before heimdall runs.
#
# Exit: 0 PIT-GO; 1 REFUSE (CLI/collision/invalid out); 2 PIT-STOP rc2
# (parser); 3 PIT-STOP-TOO-SMALL (or img missing); 4 PIT-STOP-HEIMDALL
# rc=<n> (heimdall missing/rc!=0/no output/over-cap — dump file still
# written for diagnosis unless it parses or exceeds the cap).
set -u

ROOT="$({ cd "$(dirname "$0")/.." && pwd; } 2>/dev/null)"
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

if [ -z "$OUT" ] || [ -z "$IMG" ]; then
  echo "REFUSE rc1: --out and --img must be non-empty (out=$OUT img=$IMG)" >&2
  exit 1
fi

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

# Refuse OUT forms a bare redirect would mishandle (bash dump, hang, or
# truncation): trailing slash, existing non-regular (dir/fifo/device incl.
# /dev/null and symlinks to them), symlink loop / broken symlink whose
# target parent is missing, basename >255 chars, existing read-only file.
case "$OUT" in
  */) echo "REFUSE rc1: --out has a trailing slash (out=$OUT)" >&2; exit 1 ;;
esac
if [ -e "$OUT" ] && [ ! -f "$OUT" ]; then
  echo "REFUSE rc1: --out exists and is not a regular file (out=$OUT)" >&2
  exit 1
fi
if [ -L "$OUT" ] && [ ! -e "$OUT" ]; then
  _tgt="$(readlink -- "$OUT" 2>/dev/null || true)"
  case "$_tgt" in
    /*) _tpath="$_tgt" ;;
    *) _tpath="$(dirname -- "$OUT")/$_tgt" ;;
  esac
  if [ -e "$_tpath" ] || [ -L "$_tpath" ]; then
    echo "REFUSE rc1: --out is a symbolic link loop or chain to a missing target (out=$OUT)" >&2
    exit 1
  fi
  if [ ! -d "$(dirname -- "$_tpath")" ]; then
    echo "REFUSE rc1: --out symbolic link target parent does not exist (out=$OUT)" >&2
    exit 1
  fi
fi
_out_base="${OUT##*/}"
if [ "${#_out_base}" -gt 255 ]; then
  echo "REFUSE rc1: --out basename exceeds 255 chars (out=$OUT)" >&2
  exit 1
fi
if [ -f "$OUT" ] && [ ! -w "$OUT" ]; then
  echo "REFUSE rc1: --out exists and is not writable (out=$OUT)" >&2
  exit 1
fi

OLD_SIZE=0
if [ -f "$OUT" ]; then
  OLD_SIZE="$(stat -c%s -- "$OUT" 2>/dev/null || echo 0)"
fi

OUT_DIR="$(dirname -- "$OUT")"
if ! mkdir -p -- "$OUT_DIR" 2>/dev/null; then
  echo "PIT-STOP-HEIMDALL rc=1 out=$OUT old_size=$OLD_SIZE new_size=0 (cannot create out dir: $OUT_DIR)"
  exit 4
fi

# Fresh capture to a temp file in OUT_DIR, capped at 1048576 bytes (+1
# sentinel byte from head), then installed. See header: a failed
# heimdall whose temp parses is not installed; unparseable/empty
# failure output is installed for diagnosis as before.
TMP_OUT=""
PIT_TMP=""
if command -v mktemp >/dev/null 2>&1; then
  TMP_OUT="$(mktemp -- "$OUT_DIR/.capture-pit.XXXXXX" 2>/dev/null)" || {
    echo "PIT-STOP-HEIMDALL rc=1 out=$OUT old_size=$OLD_SIZE new_size=0 (cannot create temp capture in: $OUT_DIR)"
    exit 4
  }
else
  TMP_OUT="$OUT_DIR/.capture-pit.$$"
  printf '' 2>/dev/null >"$TMP_OUT" || {
    echo "PIT-STOP-HEIMDALL rc=1 out=$OUT old_size=$OLD_SIZE new_size=0 (cannot create temp capture in: $OUT_DIR)"
    exit 4
  }
fi
trap 'rm -f -- "$TMP_OUT" 2>/dev/null; if [ -n "$PIT_TMP" ]; then rm -f -- "$PIT_TMP" 2>/dev/null; fi' EXIT
heimdall print-pit 2>&1 | head -c 1048577 >"$TMP_OUT"
HEIM_RC=${PIPESTATUS[0]}
NEW_SIZE="$(stat -c%s -- "$TMP_OUT" 2>/dev/null || echo 0)"
echo "pit_capture out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE heimdall_rc=$HEIM_RC"

install_tmp() {
  CAP_TMP="$TMP_OUT" CAP_OUT="$OUT" python3 -c 'import os,shutil,sys
try:
    shutil.copyfile(os.environ["CAP_TMP"], os.environ["CAP_OUT"])
except Exception:
    sys.exit(1)' 2>/dev/null
}

if [ "$NEW_SIZE" -gt 1048576 ]; then
  echo "PIT-STOP-HEIMDALL rc=$HEIM_RC out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE (capture exceeds 1048576-byte cap; not installed)"
  exit 4
fi
if [ "$HEIM_RC" -ne 0 ] || [ "$NEW_SIZE" -eq 0 ]; then
  if [ "$HEIM_RC" -ne 0 ] && [ "$NEW_SIZE" -gt 0 ]; then
    python3 "$ROOT/scripts/pit-parse.py" "$TMP_OUT" >/dev/null 2>&1
    if [ "$?" -eq 0 ]; then
      echo "PIT-STOP-HEIMDALL rc=$HEIM_RC out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE (failed capture parses as PIT; not installed)"
      exit 4
    fi
  fi
  if ! install_tmp; then
    echo "PIT-STOP-HEIMDALL rc=1 out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE (cannot install capture)"
    exit 4
  fi
  echo "PIT-STOP-HEIMDALL rc=$HEIM_RC out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE"
  exit 4
fi
if ! install_tmp; then
  echo "PIT-STOP-HEIMDALL rc=1 out=$OUT old_size=$OLD_SIZE new_size=$NEW_SIZE (cannot install capture)"
  exit 4
fi

# PIT parse. Parser rc2 (BOOT-SIZE-NOT-FOUND) -> PIT-STOP rc2, exit 2.
# Parser output goes to a temp file, never a $() capture: the verbatim
# BOOT line may contain NUL bytes, which make bash warn on stderr.
if command -v mktemp >/dev/null 2>&1; then
  PIT_TMP="$(mktemp -- "$OUT_DIR/.pit-parse.XXXXXX" 2>/dev/null)" || PIT_TMP=""
fi
if [ -z "$PIT_TMP" ]; then
  PIT_TMP="$OUT_DIR/.pit-parse.$$"
  : >"$PIT_TMP" 2>/dev/null || { echo "PIT-STOP rc2 (no parsed_int in parser output)"; exit 2; }
fi
python3 "$ROOT/scripts/pit-parse.py" "$OUT" >"$PIT_TMP" 2>&1
PIT_RC=$?
cat -- "$PIT_TMP"
if [ "$PIT_RC" -ne 0 ]; then
  echo "PIT-STOP rc$PIT_RC"
  exit 2
fi
PARSED_INT="$(sed -n 's/.*parsed_int=\([0-9][0-9]*\).*/\1/p' -- "$PIT_TMP" | head -n 1)"
case "$PARSED_INT" in
  ''|*[!0-9]*) echo "PIT-STOP rc2 (no parsed_int in parser output)"; exit 2 ;;
esac
# Exact product: parser accepts up to 20-digit counts that overflow
# bash int64 arithmetic; python3 big ints cannot wrap.
BOOT_BYTES="$(CAP_N="$PARSED_INT" python3 -c 'import os; print(int(os.environ["CAP_N"]) * 4096)' 2>/dev/null)"
case "$BOOT_BYTES" in
  ''|*[!0-9]*) echo "PIT-STOP rc2 (no parsed_int in parser output)"; exit 2 ;;
esac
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
if CAP_BB="$BOOT_BYTES" CAP_IS="$IMG_SIZE" python3 -c 'import os,sys; sys.exit(0 if int(os.environ["CAP_BB"]) >= int(os.environ["CAP_IS"]) else 1)' 2>/dev/null; then
  echo "PIT-GO BOOT_bytes=$BOOT_BYTES img=$IMG_SIZE"
  exit 0
fi
echo "PIT-STOP-TOO-SMALL BOOT_bytes=$BOOT_BYTES img=$IMG_SIZE"
exit 3
