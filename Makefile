.PHONY: validate image build-check clean-image fd-build fd-build-windows acpi inf-patch inf-audit
all: validate

validate:
	python3 scripts/validate.py

build-check:
	bash scripts/build-check.sh

image:
	bash build.sh

clean-image:
	rm -f out/a71-win11arm.img

# Host UEFI FD build. Fails cleanly listing the missing env input
# (stock xbl, Mu EDK2 feed, clang toolchain) — see scripts/fd-build.sh.
fd-build:
	bash scripts/fd-build.sh

# Windows-variant FD: applies patches/a71pkg-windows-acpi.patch to the copied
# tree, builds acpi/DSDT.aml into it, then fd-build.sh flow →
# out/SILICIUM_UEFI-windows.fd. Sources config/a71.env.
fd-build-windows:
	bash scripts/fd-build-windows.sh

# Compile the A71 DSDT (fails cleanly if iasl is absent).
acpi:
	command -v iasl >/dev/null || { echo "FAIL: iasl not found (install acpica-tools)"; exit 1; }
	iasl -p acpi/DSDT acpi/a71.dsl

# Moorea BSP INF SUBSYS patch + audit. MOOREA_DIR defaults to the
# shallow clone in tmp/reference/moorea.
MOOREA_DIR ?= tmp/reference/moorea
inf-patch:
	[ -d "$(MOOREA_DIR)" ] || { echo "FAIL: Moorea tree missing at $(MOOREA_DIR) (git clone https://github.com/Project-Aloha/windows_silicon_qcom_moorea)"; exit 1; }
	python3 scripts/patch-moorea-infs.py $(MOOREA_DIR) tmp/patched-moorea patches/moorea-a71-subsys.patch

inf-audit:
	-python3 scripts/audit-infs.py $(MOOREA_DIR)
	python3 scripts/audit-infs.py tmp/patched-moorea
