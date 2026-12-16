#!/bin/sh
# Add the embedded Authenticode test signature required for a boot-start
# driver.  The certificate and throw-away private key in this directory are
# for the A71 test image only; with TESTSIGNING on Windows accepts any
# embedded signature, so the certificate does not need to be trusted.
set -eu

HERE=$(cd "$(dirname "$0")" && pwd)
[ "$#" -eq 1 ] || { echo "usage: $0 DRIVER.sys" >&2; exit 2; }
FILE=$1
[ -f "$FILE" ] || { echo "sign.sh: no such file: $FILE" >&2; exit 2; }

MONO=${MONO:-mono}
SIGNCODE=/usr/lib/mono/4.5/signcode.exe
command -v "$MONO" >/dev/null 2>&1 || { echo "sign.sh: mono missing" >&2; exit 2; }
[ -f "$SIGNCODE" ] || { echo "sign.sh: $SIGNCODE missing" >&2; exit 2; }

"$MONO" "$SIGNCODE" -spc "$HERE/A71-test.spc" -v "$HERE/A71-test.pvk" \
  -a sha256 -$ commercial -n "A71 test driver" "$FILE" >/dev/null
echo "signed $FILE ($(wc -c < "$FILE") bytes)"
