#!/bin/sh
# Phase-3b compile proof: merge acpi/extra-wlan-bt.dsl into a TEMP copy
# of acpi/a71.dsl (source never modified) and iasl it.
# Usage: scripts/test-extra-acpi.sh   (exit = iasl exit)
set -u
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TMP="$ROOT/tmp/phase3b"
LOG="$ROOT/logs/phase3b-iasl.log"
mkdir -p "$TMP" "$ROOT/logs"
MERGED="$TMP/merged.dsl"
{
    echo "== test-extra-acpi $(date -u +%FT%TZ)"
    echo "root: $ROOT"
    command -v iasl || { echo "ERROR: iasl not found"; exit 1; }
    iasl -v 2>&1 | head -2
    # a71.dsl ends with _SB-scope '}' then DefinitionBlock '}'.
    # Drop the final '}', append fragment, close DefinitionBlock.
    head -n -1 "$ROOT/acpi/a71.dsl" > "$MERGED"
    cat "$ROOT/acpi/extra-wlan-bt.dsl" >> "$MERGED"
    echo "}" >> "$MERGED"
    echo "merged: $MERGED ($(wc -l < "$MERGED") lines)"
    echo "--- iasl output ---"
    iasl -p "$TMP/DSDT" "$MERGED"
    rc=$?
    echo "--- iasl exit: $rc ---"
    ls -l "$TMP/DSDT.aml" 2>&1 || echo "(no AML produced)"
    exit $rc
} >>"$LOG" 2>&1
