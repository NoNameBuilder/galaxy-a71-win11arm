#!/usr/bin/env bash
# flash-a71-boot.sh — ONLY sanctioned way to flash candidate BOOT images.
# Enforces PIT gate + known-sha gate in code. Dry-run by default: prints
# the exact heimdall command and executes NOTHING. --execute additionally
# requires env PITGO=1, and only then execs heimdall.
#
# PIT parser contract (scripts/pit-parse.py, quoted): success prints
#   BOOT raw_token=<tok> parsed_int=<value>
# then BOOT line(s); exit 0 found. Absent/unreadable:
#   BOOT-SIZE-NOT-FOUND
# exit 2. Parser performs NO multiplication/conversion. This script
# applies BOOT_bytes = parsed_int * 4096 (block count x 4096 B, history:
# 16384 x 4096 = 67108864 B web BOOT; same-session measured dump governs).
# Gate: image size must be <= BOOT_bytes else STOP — do not flash.
# PIT parse failure (incl. current 389B junk dump, rc2) refuses rc2.
set -u

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PIT_FILE="$ROOT/tmp/phase-flash-pit.txt"
EXECUTE=0
ALLOW_UNKNOWN=0
IMG=""

usage() {
  echo "usage: flash-a71-boot.sh <boot.img> [--pit FILE] [--execute] [--allow-unknown-sha]" >&2
}

while [ $# -gt 0 ]; do
  case "$1" in
    --pit) [ $# -ge 2 ] || { usage; exit 1; }; PIT_FILE="$2"; shift 2 ;;
    --execute) EXECUTE=1; shift ;;
    --allow-unknown-sha) ALLOW_UNKNOWN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    --*) echo "REFUSE: unknown option $1" >&2; usage; exit 1 ;;
    *) [ -z "$IMG" ] || { echo "REFUSE: multiple images given" >&2; exit 1; }
       IMG="$1"; shift ;;
  esac
done

[ -n "$IMG" ] || { usage; exit 1; }

# Gate 1: image exists.
if [ ! -f "$IMG" ]; then
  echo "REFUSE rc1: image not found: $IMG"
  exit 1
fi
IMG_SIZE="$(stat -L -c%s -- "$IMG")" || { echo "REFUSE rc1: cannot stat $IMG"; exit 1; }

# Gate 2: PIT parse. Parser rc2 (BOOT-SIZE-NOT-FOUND) -> refuse rc2.
PIT_OUT="$(python3 "$ROOT/scripts/pit-parse.py" "$PIT_FILE" 2>&1)"
PIT_RC=$?
printf '%s\n' "$PIT_OUT"
if [ "$PIT_RC" -ne 0 ]; then
  echo "REFUSE rc2: PIT gate failed (parser rc=$PIT_RC, BOOT size unknown): $PIT_FILE"
  echo "STOP — do not flash."
  exit 2
fi
PARSED_INT="$(printf '%s\n' "$PIT_OUT" | sed -n 's/.*parsed_int=\([0-9][0-9]*\).*/\1/p' | head -n 1)"
case "$PARSED_INT" in
  ''|*[!0-9]*) echo "REFUSE rc2: no parsed_int in parser output"; exit 2 ;;
esac
BOOT_BYTES=$((PARSED_INT * 4096))

# Gate 3: size <= BOOT_bytes.
if [ "$IMG_SIZE" -gt "$BOOT_BYTES" ]; then
  echo "REFUSE rc1: oversize img_size=$IMG_SIZE > BOOT_bytes=$BOOT_BYTES (parsed_int=$PARSED_INT x4096)"
  echo "STOP — do not flash."
  exit 1
fi

# Gate 4: known-sha table (live-verified vs BISECT-PROTOCOL.md artifacts
# table; splits vs R08FD2/R11FD2/R09FD4-AUDIT.md; boot12-fd12 vs
# FD12BUILD-AUDIT.md; boot13-fd13/boot14-fd14/boot15-fd15 vs
# FD13BUILD/FD14BUILD/FD15BUILD-AUDIT.md). Unknown basename -> refuse.
IMG_SHA="$(sha256sum -- "$IMG" | cut -d' ' -f1)"
BASE="$(basename -- "$IMG")"
EXPECTED=""
case "$BASE" in
  Mu-a71-boot-bisect.img)    EXPECTED="c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82" ;;
  Mu-a71-boot-pristine.img)  EXPECTED="d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7" ;;
  Mu-a71-boot-seclog.img)    EXPECTED="75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3" ;;
  Mu-a71-boot10.img)         EXPECTED="ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032" ;;
  Mu-a71-boot11.img)         EXPECTED="592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17" ;;
  Mu-a71-boot12.img)         EXPECTED="81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5" ;;
  Mu-a71-boot12-fd12.img)    EXPECTED="5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15" ;;
  Mu-a71-boot13-fd13.img)    EXPECTED="704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be" ;;
  Mu-a71-boot14-fd14.img)    EXPECTED="f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51" ;;
  Mu-a71-boot15-fd15.img)    EXPECTED="d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed" ;;
  Mu-a71-boot16-fd16.img)    EXPECTED="daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a" ;;
  Mu-a71-boot-memmaprev.img) EXPECTED="731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4" ;;
  Mu-a71-boot-r08rev.img)    EXPECTED="7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb" ;;
  Mu-a71-boot-r11rev.img)    EXPECTED="cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b" ;;
  Mu-a71-boot-r09rev.img)    EXPECTED="10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d" ;;
  Mu-hakios-orig.img)        EXPECTED="82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188" ;;
  Mu-hakios-fd17.img)        EXPECTED="f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56" ;;
  Mu-hakios-fd18.img)        EXPECTED="981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41" ;;
  Mu-hakios-fd17-r08rev.img) EXPECTED="ddc84bad1a727cf7ac5a22d40a677596efd0dee98431c08e773b9bc295d93ece" ;;
  Mu-hakios-fd17-r11rev.img) EXPECTED="a73cd34700e595d207e1a68210fca3d6cefbc51262db984f9f4aff9165ede5f1" ;;
  Mu-hakios-fd17-r09rev.img) EXPECTED="318d9d9d800e4719552bd6994319bcfd82519c7ae89db92eaa351b7d1fa6543e" ;;
  Mu-hakios-fd17-r12rev.img) EXPECTED="3727e9d42bf899d09c93188f9262cc42b88966e8cee3bfe70356c9b66c4253f3" ;;
  Mu-hakios-fd17-el3off.img) EXPECTED="29412ae1c51c410e8f627fefbb8841453f85e25e786fadfdabcc20e3bb1c5d80" ;;
  Mu-hakios-fd17-r14false.img) EXPECTED="55f37d11d08c86af9baafacfd71e9c941424ac8ef95d0c9decd759b5b24b1efc" ;;
  Mu-hakios-fd17-post2equiv.img) EXPECTED="6418f6befe15336e70799ab7e00dc7bbe5f5f3d099cd0e5560b91d834a98616f" ;;
esac
if [ -n "$EXPECTED" ]; then
  if [ "$IMG_SHA" != "$EXPECTED" ]; then
    echo "REFUSE rc1: sha mismatch $BASE live=$IMG_SHA expected=$EXPECTED"
    exit 1
  fi
  SHA_GATE="KNOWN MATCH expected=$EXPECTED"
else
  if [ "$ALLOW_UNKNOWN" -ne 1 ]; then
    echo "REFUSE rc1: unknown sha (basename not in known table): $BASE sha256=$IMG_SHA (use --allow-unknown-sha to override)"
    exit 1
  fi
  SHA_GATE="UNKNOWN OVERRIDDEN (--allow-unknown-sha) sha256=$IMG_SHA"
fi

# All gates passed: report gate values + exact command. Execute NOTHING
# unless --execute AND PITGO=1 (checked after printing the command).
echo "img=$IMG"
echo "img_size=$IMG_SIZE"
echo "img_sha256=$IMG_SHA"
echo "sha_gate=$SHA_GATE"
echo "pit_file=$PIT_FILE"
echo "parsed_int=$PARSED_INT"
echo "BOOT_bytes=parsed_int*4096=$BOOT_BYTES"
echo "size_gate=PASS ($IMG_SIZE <= $BOOT_BYTES)"
echo "heimdall flash --BOOT $IMG"
if [ "$EXECUTE" -eq 1 ]; then
  if [ "${PITGO:-}" != "1" ]; then
    echo "REFUSE rc1: --execute requires env PITGO=1 (PITGO=${PITGO:-unset}); not executing."
    exit 1
  fi
  echo "PITGO=1: executing."
  exec heimdall flash --BOOT "$IMG"
fi
echo "dry-run: nothing executed (pass --execute with PITGO=1 to flash)."
exit 0
