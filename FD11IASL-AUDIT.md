# FD11IASL audit — iasl `-vw 6035` fix + FD11 rebuild (lane FD11IASL)

Host-only build, no device ops, no flash, no boot.img pack, no git ops.
Sources read: `FD11BUILD-AUDIT.md`, `scripts/fd-build-windows11.sh`,
`scripts/fd-build-windows10.sh`, `MERGE8-REPORT.md`, `scripts/test-fd10fv.py`,
`scripts/test-fd11build.py`.

## Verdict

**BUILD rc0. FD11 artifact built, DWC3-in-FV YES (GUID-proven below).
Built WITHOUT heap2 (patch absent at start, override used) = NOT a
flash-fix: same GCD assert expected on device. Do not pack/flash.**

## iasl sites fixed

| Site | File:line | Change |
|---|---|---|
| DSDT compile (only DSL-compile site) | `scripts/fd-build-windows11.sh:257` (was 255) | `iasl -p …` → `iasl -vw 6035 -p …`, plus 2-line comment above (lines 255–256): narrow suppression of Error 6035, `_HID suffix must be all hex digits`, merged8 `TAS256X` HID non-hex suffix `X` (MERGE8-REPORT.md). `|| fail "iasl failed on MERGED8_DSDT/…"` preserved. |
| Presence check, untouched | `scripts/fd-build-windows11.sh:126` | `command -v iasl …` — not a compile, left alone. |

No other iasl invocations exist in the script (grep: only lines 126, 257).
FD10 script (`fd-build-windows10.sh:188`) used plain `iasl -p` — worked
pre-TAS256X (merged7 has no `TAS256X` HID); not edited (out of scope).
`bash -n scripts/fd-build-windows11.sh` rc0. Script sha256
`d983760fdbe5ea17378032274ae801338f85d8946ddd2670602aef9d89525629`.

## Heap2 snapshot

| Moment | `patches/memmap-heap2-fix.patch` |
|---|---|
| Lane start (2026-12-11T21:00+02:00) | **ABSENT** → override used |
| End (21:03+02:00) | **ABSENT** (rechecked in `logs/phase-fd11iasl-cleanup.log`) |

## Build

```bash
set -a; source config/a71.env; set +a
FD11_ALLOW_NO_HEAP2=1 MERGED8_DSDT=$PWD/acpi/merged8/a71-merged8.dsl bash scripts/fd-build-windows11.sh > logs/phase-fd11iasl-build.log 2>&1
```

| Item | Value |
|---|---|
| rc | **0** (`BUILD_RC=0 2026-12-11T21:01:58+02:00`, last log line) |
| EDK2 build time | 67 s; `- Done -` |
| Build log | `logs/phase-fd11iasl-build.log` (1906 lines, 1926184 B, sha256 `7412b6ca899ecc6985da26094b920c65a2c88a3d024f5bd03fe3316ef6c465b6`) |
| iasl step | merged8 compiled rc0 (log line 355: `AML Output: …/tmp/phase-fd11/DSDT.aml - 16357 bytes`) — no 6035 |
| dwc3-host patch | applied (log line 51 `PATCH dwc3-host applied`) |
| heap2 gate | `WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only` |

## Artifact / FV verification (independent parse, test-fd10fv patterns)

| Check | Result |
|---|---|
| `out/SILICIUM_UEFI-windows11.fd` size | 3145728 B (FD_SIZE 0x300000) |
| sha256 | `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` |
| Outer/inner `_FVH` signatures | both intact |
| XhciDxe `B7F50E91-A759-412C-ADE4-DCD03E7F7C28` | **present**, UI `XhciDxe`, 98352 B |
| XhciPciEmulationDxe `BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1` | **present**, UI `XhciPciEmulation`, 41266 B |
| UiApp `462CAA21-7614-4503-836E-8AB6F4662331` | present, 136288 B |
| DisplayReEnablerDxe `BB137A47-…` | absent (GUID + UI string) |
| Inner-module count | 97 (FD10 95 + DWC3 pair) |
| AcpiTables FFS | present, 20418 B |
| DSDT.aml in FV | **16357 B, sha256 `76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b`** == merged8 expected |
| Raw `DXE Heap\0` / `DXE Heap Upper` | **2 / 0** |
| FVMAIN free | 1776 B (FvLength 9232384; GenFv log agrees) |
| FVMAIN_COMPACT free | 1504392 B (52% full; GenFv log agrees) |

## Harness / seed

`scripts/test-fd11iasl.py` (stdlib): script-token asserts (`-vw 6035` at
the sole DSL-compile site, precedes `-p`, fail-clean kept, TAS256X/6035
comment, `bash -n` rc0), live FV asserts above with embedded
size/sha/free constants, build-log tokens.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd11iasl.py` | **PASS rc0** | `logs/phase-fd11iasl-harness.log` |
| `--seed` (strip `-vw 6035` in tmp script copy) | **FAIL rc1**, 2 asserts (token present / precedes `-p`) | `logs/phase-fd11iasl-seed.log` |
| Post-cleanup re-runs | **PASS rc0 / seed FAIL rc1** (same) | `logs/phase-fd11iasl-harness-postclean.log`, `logs/phase-fd11iasl-seed-postclean.log` |

Harness/seed self-clean their `tmp/phase-fd11iasl/` subdirs.

## Gate restated / deliverables / cleanup

- **Built without heap2 = NOT flash-fix, same GCD assert expected.**
  No boot.img packed, nothing flashed.
- Deliverables: `scripts/fd-build-windows11.sh` (edited),
  `out/SILICIUM_UEFI-windows11.fd`, this audit,
  `scripts/test-fd11iasl.py`, `logs/phase-fd11iasl-*.log`.
- Scratch `tmp/phase-fd11/` (962M build tree) and
  `tmp/phase-fd11iasl/` deleted; verified absent after post-cleanup
  harness/seed runs (`logs/phase-fd11iasl-cleanup.log`);
  `tmp/stockxbl/` untouched.
