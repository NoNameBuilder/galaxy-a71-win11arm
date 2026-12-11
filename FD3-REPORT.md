# FD integration build #3 — FD2 stack + memmap heap splits

Host-only, no device/flashing. Replacement lane AK.
Scope in: FD2 stack (merged DSDT + moorea-fixed tables, CSRT/MCFG absent)
plus memmap patches on `MemoryMapLib.c` in the copied tree
(`a71pkg-memmap-msa` + `a71pkg-memmap-fwregions`, comment-only negative
`a71pkg-memmap-modem` attempted). DSDT/tables unchanged from FD2 expected.
v2 files untouched (`scripts/fd-build-windows2.sh`, `scripts/test-fd2.py`,
`out/SILICIUM_UEFI-windows2.fd`, all original patch files).

## Result

| Item | Value |
|---|---|
| Build | `- Done -` first attempt, no retries (`logs/phase-fd3-build.log`) |
| Artifact | `out/SILICIUM_UEFI-windows3.fd` |
| sha256 | `e5c80aaf7186bd29440e7d79c229379ac14f3d14445070db3cac721475f9542b` |
| Size | 3145728 B (0x300000, unchanged from FD2) |
| FVMAIN used | 8905520 / 8908800 B, 3280 B free (FD2: 8895792 used, 720 B free) |
| FVMAIN_COMPACT used | 1591464 / 3145728 B (FD2: 1591184) |
| iasl (merged) | 0 Errors, 0 Warnings, 71 Remarks (`logs/phase-fd3-iasl.log`) |
| Harness v3 (FD3) | **PASS** exit 0 (`logs/phase-fd3-harness-v3.log`) |
| Harness v3 seed | **FAIL** exit 1, expected (`logs/phase-fd3-harness-seed.log`) |
| Harness v3 post-clean | **PASS** exit 0 (`logs/phase-fd3-harness-postclean.log`) |
| Stackfix patch | **not needed** — every patch applied clean on first attempt |

## Stack order (scripts/fd-build-windows3.sh, fresh copy every run)

Scratch `tmp/phase-fd3/` only; source Mu tree copied, never modified
(config sourced in-script only, values not printed).

1. Source `config/a71.env` (already-exported vars win, as v2); fail cleanly
   naming missing inputs (v2 message texts reused).
2. `rsync` `MU_SILICIUM_SRC` → `tmp/phase-fd3/uefi/` (exclude `Build`,
   `.git`, `__pycache__`).
3. `patch -p1 patches/a71pkg-windows-acpi.patch` — **applied**
   (pre-patch assert: `a71Pkg/a71.dsc` exists).
4. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` — **applied**
   (pre-patch assert: `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf`,
   created by step 3).
5. `patch -p1 patches/a71pkg-memmap-msa.patch` — **applied**
   (pre-patch assert: `a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`).
6. `patch -p1 patches/a71pkg-memmap-fwregions.patch` — **applied** (same assert).
7. Optional `patches/a71pkg-memmap-stackfix.patch` — **absent, skipped**.
   The script applies it fatally after step 6 if a future iteration creates
   it; this build needed no adjustment hunks (steps 3–4 touch
   `a71.dsc`/`a71.fdf`/`AcpiTables.inf` only, steps 5–6 touch
   `MemoryMapLib.c` only, so no context drift vs the FD2 tree state).
   Original patch files were not edited; no stackfix file was produced.
8. `patch -p1 patches/a71pkg-memmap-modem.patch` — **applied clean**
   (comment-only negative; non-fatal-by-design fallback in the script logs
   `FAILED` and continues without it, but it was not needed).
9. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml` over
   pristine Moorea tables in the copy; delete `CSRT.aml`/`MCFG.aml` (as FD2).
10. `iasl acpi/merged/a71-merged.dsl` → `tmp/phase-fd3/DSDT.aml` (as FD2);
    copy to `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml`.
11. v1 `fd-build.sh` tail on the phase-fd3 copy (EDK2 conf,
    `extract-stock-drivers.py` from stock XBL, BootShim make,
    `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`).
12. Copy FD → `out/SILICIUM_UEFI-windows3.fd`; print sha256/size.

Each patch step asserts its target exists pre-patch and logs
`PATCH <label> applied` / `PATCH <label> FAILED` (fatal except step 8).
Env-fail probes pass: `A71_STOCK_XBL=/nonexistent` and
`MU_SILICIUM_SRC=/nonexistent` both exit 1 naming the input
(`logs/phase-fd3-envfail.log`).

Built-tree `MemoryMapLib.c` (modem comment included, descriptors at
lines 62–66) parses to the same 75 descriptors
(`logs/phase-fd3-memmap-built-tree.log`, `--memmap-c` on the built copy).

## Table identity vs FD2

Extracted from both FDs by the harness LZMA/FFS walk
(`logs/phase-fd3-table-compare.log`): **all 9 tables byte-identical**
(size + sha256), CSRT/MCFG absent in both. Only the overall FD hash
differs (`0c30ac8a…` FD2 → `e5c80aaf…` FD3), from the memmap code change.

| Table | Size (FD2 = FD3) | sha256 (both FDs) |
|---|---|---|
| APIC | 724 B | `93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036` |
| DBG2 | 348 B | `91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b` |
| DSDT | 11250 B | `10b8f8f5c6ffa6466dcc3da9c814fb17e7796a54969b201006d3bdd87b49648b` |
| FACP | 276 B | `e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062` |
| FACS | 64 B | `8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda` |
| GTDT | 156 B | `723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a` |
| IORT | 1921 B | `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc` |
| PPTT | 414 B | `b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba` |
| SSDT | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` |

DSDT is the FD2 merged candidate (11250 B), not regenerated from perfect2.

## Memmap segments verified

Heap `DXE Heap 0x97700000+0x4500000` (Conv, stock) partitioned exactly into
the MEMMAP-FW 5 segments (descriptor count 71 → 75, ≤128):

| # | Segment | Range | Type |
|---|---|---|---|
| 1 | `PIL CDSP Heap Tail` | `0x97700000+0x00800000` | Reserv/MEM_RES/AddMem |
| 2 | `PIL ADSP` | `0x97F00000+0x02800000` | Reserv/MEM_RES/AddMem |
| 3 | `WLAN MSA` | `0x9A700000+0x00180000` | Reserv/MEM_RES/AddMem |
| 4 | `PIL NPU` | `0x9A880000+0x00080000` | Reserv/MEM_RES/AddMem |
| 5 | `DXE Heap Upper` | `0x9A900000+0x01300000` | Conv/SYS_MEM/AddMem |

Exact: `0x800000+0x2800000+0x180000+0x80000+0x1300000 = 0x4500000`, ends
unchanged. Verified count: **5/5 heap segments exact**, WLAN MSA Reserv
subrange present, CDSP-tail/ADSP/MSA/NPU heap intersections Reserv-covered
with zero Conv overlap, plus modem winner `0x8D000000+0x08C00000` fully
inside stock `PIL Reserved 0x8AB00000+0x0CB00000` (Reserv, zero Conv
cover — the modem patch is comment-only by design). FD/display
descriptors unchanged; no heap segment overlaps FD/display.

Open (unchanged, out of scope): IPA/GPU small regions still inside the
Conv tail segment 5 (`MEMMAP-FW-AUDIT.md` §5) — carve before enabling
IPA/GPU. Modem base-vs-r07 variant risk is a PIL/TZ load question, not an
allocator one (both variants inside `PIL Reserved`).

## Harness: scripts/test-fd3.py

Stdlib, self-contained, standalone (no config values printed).
Part (a): test-fd2 LZMA/FFS method adapted — all 9 tables vs inputs
(merged DSDT recompiled on demand to `tmp/phase-fd3/DSDT.aml` when absent,
moorea-fixed AMLs, `Common/SSDT.aml`), CSRT/MCFG absent asserted.
Part (b): copy pristine `MemoryMapLib.c` from the Mu source (resolution:
`--mu-src` arg → env `MU_SILICIUM_SRC` → `config/a71.env` → default
`/home/signalss/a71/uefi`), apply msa + fwregions (+ stackfix if present)
in `tmp/phase-fd3/memmap-harness`, parse `gMemoryDescriptor[]`, assert
the 5-segment partition + MSA subrange + modem-inside-PIL-Reserved.
`--memmap-c PATH` parses an explicit C file instead; `--seed` corrupts
the PIL ADSP base (`0x97F00000` → `0x97F01000`) in the tmp copy.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (stack build/parse failure, no assert fail).

Results:

- FD3 artifact + stack: **PASS** exit 0 (`logs/phase-fd3-harness-v3.log`),
  including post-clean re-run PASS (`logs/phase-fd3-harness-postclean.log`).
- Seed (ADSP base +0x1000): **FAIL** exit 1 (`logs/phase-fd3-harness-seed.log`)
  — partition gap `0x97F00000..0x97F01000` + overlap at MSA, 4 asserts fail.
- FD2 artifact: tables PASS (identical, see above; preflight
  `logs/phase-fd3-preflight-fd2.log`). Note part (b) reconstructs the
  patch stack from pristine sources, so it passes on FD2 too — it does
  not extract descriptors from FD bytes; the built-tree `--memmap-c`
  run (`logs/phase-fd3-memmap-built-tree.log`) ties the actual FD3
  build copy to the same descriptors. Seed discrimination is via `--seed`.

## NOT included (pending other lanes)

| Item | Owner | Note |
|---|---|---|
| perfect2 re-merge | AG/AI lanes | `acpi/merged/` DSDT stays the FD2 merged candidate |
| PILC `_SUB` patch | AD lane | not in this DSDT |
| THTZ table | R lane | needs the perfect2 re-merge first; no THTZ table in FD3 |
| PIL PGCM INF | Windows-side PIL lane | driver INF, not FD content |
| validator v4 | AJ lane | `check-acpi` changes not folded in here |

## FD4 prerequisites

1. perfect2 re-merge lands (AG/AI): new merged DSL replaces
   `acpi/merged/a71-merged.dsl` input in step 10; DSDT hash/size change
   expected, harness recompiles on demand.
2. PILC `_SUB` patch (AD) folded into that re-merged DSDT.
3. THTZ table (R, after re-merge): add `THTZ.aml` to the AcpiTables INF
   (stacked patch/step) — table count becomes 10, so `test-fd3.py`
   `EXPECTED_SIGS` must gain `THTZ` in the FD4 harness copy.
4. Re-run FD3 stack + harness (expect PASS with new DSDT/THTZ) plus
   validator v4 (AJ) and `check-acpi.py --strict` adjudication of the
   remaining MERGE-REPORT blockers before claiming bootability.

## Files produced by this lane

- `scripts/fd-build-windows3.sh` — fresh-copy reproducible v3 build
- `scripts/test-fd3.py` — stdlib harness (tables + memmap; PASS/seed-FAIL)
- `out/SILICIUM_UEFI-windows3.fd` — artifact (sha256 above)
- `logs/phase-fd3-build.log`, `logs/phase-fd3-iasl.log`,
  `logs/phase-fd3-harness-v3.log`, `logs/phase-fd3-harness-seed.log`,
  `logs/phase-fd3-harness-postclean.log`,
  `logs/phase-fd3-memmap-built-tree.log`,
  `logs/phase-fd3-table-compare.log`, `logs/phase-fd3-envfail.log`,
  `logs/phase-fd3-preflight-fd2.log`, `logs/phase-fd3-preflight-seed.log`,
  `logs/phase-fd3-inventory.log`
- `FD3-REPORT.md` — this file
- No `patches/a71pkg-memmap-stackfix.patch` (not needed, see stack step 7)

Scratch `tmp/phase-fd3/` (tree copy + build + harness dirs) removed at end
of lane; the harness recompiles the merged DSDT and rebuilds the memmap
tmp stack on demand if re-run.
