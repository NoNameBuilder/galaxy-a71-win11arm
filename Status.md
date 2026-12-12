# Status

Device: Samsung Galaxy A71 (SM-A715F), Snapdragon 730 (SM7150-AA).
States are on-device facts, not host-side builds.

| Feature | Notes | Status |
|---|---|---|
| Boot — original Hakios | Reboot loop, no display (device) | ❌ |
| Boot — FD2 bisect | Display shown on device (user-confirmed) | ✅ |
| Boot — FD17 (Hakios + delta) | Built, first device test pending | ⚠️ |
| Boot — FD18 (FD17 + D1–D5 + gpu-v2) | Built, not flashed | ⚠️ |
| UEFI display (GOP) | Stock DisplayDxe; GOP resolution/panel mode mismatch unresolved | ⚠️ |
| Windows display | ACPI `_DOD` stub-only; companion display drivers absent | ❌ |
| GPU | `QCOM143A` INF binds, firmware staged; firmware load path unproven | ⚠️ |
| Wi-Fi | Driver demands 12 `.bin` firmware files not on disk; PIL load unproven | ❌ |
| ACPI | Checker passes; GPU0 `_DOD` is a stub, no child devices yet | ⚠️ |
| USB (XHCI) | Host modules present from FD16; device-unproven | ⚠️ |
| Touch, audio, cellular | No on-device evidence yet | ❌ |

Priorities: bugless boot first, then display, GPU and Wi-Fi.
