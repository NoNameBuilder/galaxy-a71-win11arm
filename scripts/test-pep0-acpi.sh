#!/bin/sh
# Phase-pep0 compile proof wrapper: runs scripts/test-pep0-acpi.py
# (stdlib only; builds temp merged DSDT in tmp/phase-pep0/, runs
# iasl, asserts 0 errors / no duplicates / _LPI traces to DT /
# SEC07150). Log: logs/phase-pep0-pyharness.log
set -u
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
LOG="$ROOT/logs/phase-pep0-pyharness.log"
mkdir -p "$ROOT/logs" "$ROOT/tmp/phase-pep0"
python3 "$ROOT/scripts/test-pep0-acpi.py" > "$LOG" 2>&1
rc=$?
cat "$LOG"
echo "--- test-pep0-acpi exit: $rc ---"
exit $rc
