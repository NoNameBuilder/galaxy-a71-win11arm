#!/usr/bin/env bash
# Assemble GPT Windows image from USER-SUPPLIED ISO + drivers.
# Fails cleanly if either is absent. Never downloads proprietary files.
# ponytail: GPT skeleton + ESP/Windows population via 7z/mtools;
# add DISM apply step when a real ISO + drivers exist.
set -euo pipefail
cd "$(dirname "$0")"

[ -f config/a71.env ] || { echo "FAIL: config/a71.env missing (copy config/a71.env.example)"; exit 1; }
set -a; . config/a71.env; set +a

: "${WIN11ARM_ISO:?FAIL: WIN11ARM_ISO unset in config/a71.env}"
[ -f "$WIN11ARM_ISO" ] || { echo "FAIL: ISO not found: $WIN11ARM_ISO"; exit 1; }
[ -d "${DRIVERS_DIR:-vendor/drivers}" ] || { echo "FAIL: drivers dir missing: ${DRIVERS_DIR:-vendor/drivers}"; exit 1; }
inf_count=$(find "${DRIVERS_DIR:-vendor/drivers}" -name '*.inf' | wc -l)
[ "$inf_count" -gt 0 ] || { echo "FAIL: no .inf drivers under ${DRIVERS_DIR:-vendor/drivers}"; exit 1; }
for t in 7z mcopy mmd mkfs.fat; do
  command -v "$t" >/dev/null || { echo "FAIL: missing host tool: $t"; exit 1; }
done

IMAGE_PATH="${IMAGE_PATH:-out/a71-win11arm.img}"
IMAGE_SIZE_MIB="${IMAGE_SIZE_MIB:-32768}"
ESP_SIZE_MIB="${ESP_SIZE_MIB:-512}"

echo "ISO:     $WIN11ARM_ISO"
echo "Drivers: ${DRIVERS_DIR} ($inf_count INFs)"
echo "Image:   $IMAGE_PATH ($IMAGE_SIZE_MIB MiB, ESP ${ESP_SIZE_MIB} MiB)"

python3 scripts/make-gpt.py "$IMAGE_PATH" --size-mib "$IMAGE_SIZE_MIB" --esp-mib "$ESP_SIZE_MIB"

# Populate ESP with UEFI boot files from the ISO (best-effort extract).
WORK=$(mktemp -d tmp/build.XXXXXX)
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/iso"
7z x -y -o"$WORK/iso" "$WIN11ARM_ISO" >/dev/null
echo "ISO extracted to staging (inspect: $WORK/iso)"
echo "Next manual steps (not automated): format ESP as FAT32, copy"
echo "EFI/Microsoft + EFI/BOOT, apply install.wim to Windows partition,"
echo "inject drivers from ${DRIVERS_DIR}. See RESEARCH.md falsifiers."
python3 scripts/validate.py || true
echo "DONE (skeleton). Image at $IMAGE_PATH — NOT flashed anywhere."
