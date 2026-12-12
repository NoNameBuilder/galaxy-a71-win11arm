# FD11BUILD audit — full FD11 build attempt (lane FD11BUILD)

Host-only build, no device ops, no flash, no boot.img pack, no git ops.
Original Mu tree read-only (script copies into its own scratch).
Sources read: `FD11PREP-AUDIT.md`, `acpi/FD11VENDOR-AUDIT.md`,
`FD10-REPORT.md`, `config/a71.env` (var names only, values not copied
here), `scripts/fd-build-windows11.sh`, `scripts/test-fd10fv.py`,
`MERGE8-REPORT.md` (§ FD11 note).

## Verdict

**BUILD FAILED rc=1, pre-EDK2, at the DSDT `iasl` step. No FD11 artifact
exists. DWC3-in-FV is UNPROVEN** (EDK2 `build` never started).

Exact first error (`logs/phase-fd11build-build.log` lines 200, 374, 376):

```
Error    6035 -                                                     _HID suffix must be all hex digits ^  (X)
Compilation failed. 1 Errors, 0 Warnings, 99 Remarks
BLOCKED: iasl failed on MERGED8_DSDT/MERGED7_DSDT/MERGED6_DSDT=/home/signalss/galaxy-a71-win11arm/acpi/merged8/a71-merged8.dsl
```

Root cause: `scripts/fd-build-windows11.sh:255` runs plain
`iasl -p "$SCRATCH/DSDT" "$MERGED6_DSL"`. Merged8 DSDT contains HID
`TAS256X` (non-hex suffix `X` → Error 6035 under plain iasl). Per
`MERGE8-REPORT.md` FD11 note (lines 98–101), the script must use
`iasl -vw 6035 -p …`. That one-line script fix was **not applied in
this lane** (script is not in this lane's deliver-only list); it is
the required next step for the parent lane, then rerun.

Proof the DSL itself is valid: harness recompiled merged8 with
`iasl -vw 6035` → rc0, AML 16357 B, sha256
`76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b`
(matches `MERGE8-REPORT.md`).

## Flash-gate statement (plain)

**FD11 was NOT built with the heap2 fix. This run built nothing at all:
the `iasl` failure stopped the build before EDK2 ever ran, so there is
no `out/SILICIUM_UEFI-windows11.fd` to flash. Even after the `-vw 6035`
script fix, a build run with `FD11_ALLOW_NO_HEAP2=1` produces an
artifact built WITHOUT the heap2 fix — the same GCD assert is expected
on device. Such an artifact is build-proof only, NOT a flash-fix.
Do not pack `boot.img` from it and do not flash it.** No boot.img was
packed and nothing was flashed in this lane.

## Env (names only; values sourced locally, not copied)

- Sourced from project root per command: `config/a71.env` provides
  `A71_STOCK_XBL`, `MU_EDK2_DIR`, `MU_SILICIUM_SRC`, `A71_CLANG_BIN`
  (already-exported vars win, per script convention).
- Command env: `FD11_ALLOW_NO_HEAP2=1` (required, see heap2 below),
  `MERGED8_DSDT=$PWD/acpi/merged8/a71-merged8.dsl`.
- DWC3 vendor staging: default `vendor/dwc3-host/Binaries` (script's
  pre-copy check passed — build proceeded past it to rsync/patches;
  the post-extract `cp -a` into `$UEFI/Binaries/` was never reached).

## Command and result

```bash
set -a; source config/a71.env; set +a
FD11_ALLOW_NO_HEAP2=1 MERGED8_DSDT=$PWD/acpi/merged8/a71-merged8.dsl bash scripts/fd-build-windows11.sh
```

| Item | Value |
|---|---|
| rc | **1** (`BUILD_RC=1` last log line, 2026-12-11T20:48:59+02:00) |
| Full log | `logs/phase-fd11build-build.log` (377 lines, sha256 `539aa2b24fb82591fe21125e0e77561e62a0f6a74ce99464c27c9ad98f605073`) |
| `out/SILICIUM_UEFI-windows11.fd` | **ABSENT** (did not exist at start; not produced) |
| EDK2 build invoked? | **No** — failed at DSDT compile, before BootShim/EDK2 |

Stack progress in log (all before the failure): windows-acpi →
mu-sister-sync → fv-trim-fix → moorea-fixed-acpi → memmap-msa →
memmap-fwregions → memmap-reserved → memmap-reserved2 →
gic-timer-fix → memmap-modem → memmap-heap-fix →
`WARN heap2-gate` → xhci-input → **dwc3-host applied** (text patch +
INF greps passed in the copied tree) → moorea AML copy → **iasl FAIL**.

## Heap2 status

| Snapshot | `patches/memmap-heap2-fix.patch` |
|---|---|
| Start (2026-12-11T20:46:09+02:00) | **ABSENT** → override used (`FD11_ALLOW_NO_HEAP2=1` included in command) |
| End of build (20:48:59) | **ABSENT** (rechecked 20:49:05; GCD lane had not landed) |

## Artifact / FV verification

| Check | Result |
|---|---|
| FD size / sha256 | N/A — artifact absent |
| XhciDxe `B7F50E91…` FFS in FV | **UNPROVEN** — no FV exists; dwc3 text patch applied, vendor pre-check passed, EDK2 never ran |
| XhciPciEmulationDxe `BEB12BEE…` FFS in FV | **UNPROVEN** (same) |
| UiApp present / DisplayReEnabler absent in FV | UNPROVEN for FD11 (xhci-input + fv-trim-fix patches applied pre-failure) |
| DSDT.aml in FV == merged8 (16357 B, `76b4f20f…`) | Not in any FV. Expected AML independently produced via `iasl -vw 6035` == 16357 B `76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b` |
| Raw `DXE Heap\0` == 2 / `DXE Heap Upper` == 0 | N/A — no FD bytes |
| FVMAIN / FVMAIN_COMPACT free ≥ 0 | N/A — no FD bytes |

Harness `scripts/test-fd11build.py` implements the full live FV branch
above for when an artifact exists (embedded FD11 sha is `None`: no
artifact was ever built in the recorded run, so no sha is invented);
in the recorded absent state it asserts the failure-log tokens plus
the `-vw 6035` DSDT proof.

## Harness / seed

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd11build.py` | **PASS rc0** (failure-token asserts + `-vw 6035` AML match) | `logs/phase-fd11build-harness.log` |
| `--seed` (FV header byte 0x28 flip in tmp copy) | **FAIL rc1**, 5 asserts incl. outer `_FVH` signature (`b'\xa0FVH'`) | `logs/phase-fd11build-seed.log` |
| Post-cleanup re-runs | **PASS rc0 / seed FAIL rc1** (same as above, after scratch deletion; harness/seed self-clean their tmp dirs) | `logs/phase-fd11build-harness-postclean.log`, `logs/phase-fd11build-seed-postclean.log` |

Seed note: with no FD11 artifact, seed source fell back (labelled
`FALLBACK`) to `out/SILICIUM_UEFI-windows10.fd` purely to prove flip
detection — the signature assert fails on the flip itself; the other
seed failures (GUIDs/DSDT) are expected fallback-content mismatches,
not FD11 evidence.

## Deliverables / cleanup

- `FD11BUILD-AUDIT.md` (this file); **no `.fd`** (build failed).
- `scripts/test-fd11build.py` (stdlib harness above).
- `logs/phase-fd11build-*.log` (build, harness, seed, postclean, cleanup).
- Scratch `tmp/phase-fd11build/` (797M script tree in
  `tmp/phase-fd11/`) deleted at lane end, verified absent again after
  post-cleanup harness/seed runs (2026-12-11T20:58+02:00);
  `tmp/stockxbl/` untouched (`logs/phase-fd11build-cleanup.log`).
- Heap2 rechecked at lane end (20:58): still **ABSENT**.

## Next step for parent lane (not done here)

1. One-line fix in `scripts/fd-build-windows11.sh`: plain `iasl -p`
   → `iasl -vw 6035 -p` (MERGE8-REPORT FD11 note).
2. Rerun full build; only then do FV asserts (Xhci GUIDs, DSDT in FV,
   heap counts, FVMAIN free) become live via `test-fd11build.py`.
3. Heap2/GCD gate unchanged: without `patches/memmap-heap2-fix.patch`
   any artifact remains build-proof only, never a flash candidate.
