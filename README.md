# Galaxy A71 (SM-A715F) — Windows 11 ARM port

## Description

Project Mu UEFI firmware port for the Samsung Galaxy A71 (SM-A715F,
Snapdragon 730 / SM7150-AA), plus Windows 11 ARM driver research.
Priorities: boot, bugless base firmware, Wi-Fi, GPU, display.

The firmware base is the original Hakios `a71Pkg` tree. This repo
carries only the Windows delta as patches in `patches/`, the build
and flash tooling in `scripts/`, and ACPI sources in `acpi/`.

## Resources

- [Status](Status.md) — per-feature support state
- [Building](Building.md) — build, test and flash instructions
- Flash tool: `scripts/flash-a71-boot.sh` (dry-run by default)

## Frequently asked questions

### Is my device supported?

No stable release yet. FD2 boots to a display on real hardware;
FD17 is built and awaiting its first device test. See
[Status](Status.md).

### What if my device isn't supported?

Clone the repo, follow [Building](Building.md), and check the
harnesses in `scripts/test-*.py` for what is proven and what is not.

## Credits

[Microsoft](https://github.com/microsoft/) Project Mu,
[WOA-Project](https://github.com/WOA-Project/) `mu_andromeda_platforms`,
[Project Silicium](https://github.com/Project-Silicium/) `Mu-Silicium`,
[Project Aloha](https://github.com/Project-Aloha/) `mu_aloha_platforms`,
and the original Hakios `a71Pkg` tree used as the FD17 base.

## License

Upstream Project Mu / Silicium code is BSD-2-Clause (see upstream
LICENSE files). Patches and scripts in this repo are derived from
that code. No separate license file is included yet.
