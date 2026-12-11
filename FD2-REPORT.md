# FD integration build #2 — merged DSDT + fixed Moorea common tables

Host-only, no device/flashing. Replacement lane Y.
Scope in: (1) merged DSDT candidate replaces old `acpi/DSDT.aml`;
(2) `acpi/moorea-fixed/` tables replace pristine Moorea common tables in
the FD AcpiTables component. v1 files (`scripts/fd-build-windows.sh`,
`patches/a71pkg-windows-acpi.patch`, `out/SILICIUM_UEFI-windows.fd`)
untouched.

## Result

| Item | Value |
|---|---|
| Build | `- Done -` first attempt, no retries needed (`logs/phase-fd2-build.log`) |
| Artifact | `out/SILICIUM_UEFI-windows2.fd` |
| sha256 | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` |
| Size | 3145728 B (0x300000, unchanged from v1) |
| FVMAIN used | 8895792 / 8896512 B, 720 B free (v1: 8916656 used, 336 free) |
| FVMAIN_COMPACT used | 1591184 / 3145728 B (v1: 1591016) |
| iasl (merged) | 0 Errors, 0 Warnings, 71 Remarks (`logs/phase-fd2-iasl.log`) |
| Harness v2 | **PASS** exit 0 (`logs/phase-fd2-harness-v2.log`) |
| Harness v1 seed | **FAIL** exit 1, expected (`logs/phase-fd2-harness-v1seed.log`) |

## Stack order (scripts/fd-build-windows2.sh, fresh copy every run)

1. Source `config/a71.env` (already-exported vars win, as v1); fail
   cleanly naming missing inputs (v1 message texts reused).
2. `rsync` `MU_SILICIUM_SRC` → `tmp/phase-fd2/uefi/` (exclude `Build`,
   `.git`, `__pycache__`). Source tree never modified.
3. `patch -p1 patches/a71pkg-windows-acpi.patch` (v1 stack).
4. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` (new, stacked on 3).
5. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml` over
   `Silicium-ACPI/Silicon/Qualcomm/Moorea/` in the copy; delete
   `CSRT.aml`/`MCFG.aml` there.
6. `iasl acpi/merged/a71-merged.dsl` → `tmp/phase-fd2/DSDT.aml`; copy to
   `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml` (v1 path).
7. v1 `fd-build.sh` tail replicated on the phase-fd2 copy (EDK2 conf,
   `extract-stock-drivers.py` from `A71_STOCK_XBL`, BootShim make,
   `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`).
8. Copy FD → `out/SILICIUM_UEFI-windows2.fd`; print sha256/size.

Env-fail probes pass: `A71_STOCK_XBL=/nonexistent` and
`MU_SILICIUM_SRC=/nonexistent` both exit 1 naming the input
(`logs/phase-fd2-envfail.log`).

## New patch: patches/a71pkg-moorea-fixed-acpi.patch

One hunk against the `AcpiTables.inf` created by the v1 windows patch:
removes `ASL|Moorea/CSRT.aml` and `ASL|Moorea/MCFG.aml` lines. That is the
only tree adjustment the stacked patch needs — no other CSRT/MCFG
references exist in `a71Pkg`/`MooreaPkg` (grep clean). The AML content
replacement itself is the copy step 5 (binary AMLs are not in a `patch(1)`
diff, same pattern as the v1 DSDT copy step).

## File mapping (exact)

| Source | Destination in copied tree | Notes |
|---|---|---|
| `acpi/merged/a71-merged.dsl` (iasl) | `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml` | 11250 B, sha256 `10b8f8f5c6ffa646…`; resolves via INF dir as `ASL\|DSDT.aml` |
| `acpi/moorea-fixed/APIC.aml` | `Silicium-ACPI/Silicon/Qualcomm/Moorea/APIC.aml` | 724 B, byte-identical to pristine |
| `acpi/moorea-fixed/DBG2.aml` | `…/Moorea/DBG2.aml` | 348 B, checksum byte fixed only |
| `acpi/moorea-fixed/FACP.aml` | `…/Moorea/FACP.aml` | 276 B, reset GAS zeroed + checksum |
| `acpi/moorea-fixed/FACS.aml` | `…/Moorea/FACS.aml` | 64 B, identical to pristine |
| `acpi/moorea-fixed/GTDT.aml` | `…/Moorea/GTDT.aml` | 156 B, identical to pristine |
| `acpi/moorea-fixed/IORT.aml` | `…/Moorea/IORT.aml` | 1921 B, binary-patched pristine (18→7 nodes); **not** regenerated from `IORT.asl` |
| `acpi/moorea-fixed/PPTT.aml` | `…/Moorea/PPTT.aml` | 414 B, identical to pristine |
| pristine `Moorea/CSRT.aml` (27457 B) | **absent** | INF line removed (patch), file deleted in copy |
| pristine `Moorea/MCFG.aml` (108 B) | **absent** | INF line removed (patch), file deleted in copy |
| pristine `Moorea/DSDT_Minimal.aml` (354 B) | present in copy, **not installed** | unreferenced by INF, as v1 |

`Moorea/*.aml` resolves through `PACKAGES_PATH` entry
`Silicium-ACPI/Silicon/Qualcomm` (the path v1 actually used; the INF dir
has no `Moorea/` subdir). `Common/SSDT.aml` unchanged (61 B).

## Table diffs vs v1 FD

Extracted by the harness from both FDs (primary method below):

| Table | v1 FD | v2 FD | Change |
|---|---|---|---|
| DSDT | 2831 B (`acpi/DSDT.aml`) | 11250 B (merged) | +8419 B; 54-device merged candidate |
| APIC | 724 B | 724 B | identical |
| CSRT | 27457 B present | absent | dropped (garbage MMIO, bad checksum) |
| DBG2 | 348 B | 348 B | same size, bytes differ (checksum fixed) |
| FACP | 276 B | 276 B | same size, bytes differ (reset neutralized + checksum) |
| FACS | 64 B | 64 B | identical |
| GTDT | 156 B | 156 B | identical |
| IORT | 3627 B, 18 nodes | 1921 B, 7 nodes | −1706 B; PCI/JPGE/ARPC/IPA/USBA/NPU0/QDSS/ADSP.ADCM/QUP/GPU0.AVS0/AMSS.QWLN nodes dropped, `\_SB.USB0`→`\_SB.URS0.USB0` |
| MCFG | 108 B present | absent | dropped (no PCIe in DTS) |
| PPTT | 414 B | 414 B | identical |
| SSDT | 61 B | 61 B | identical |

Net FVMAIN effect: −20864 B used despite the larger DSDT.

## Harness: scripts/test-fd2.py

Method (primary, artifact-only, stdlib only): find the FV_IMAGE FFS
(GUID `9E21FD93-9C72-4C15-8C4B-E77F1DB2D792`) in the FD, parse its GUIDED
section (LZMA GUID `EE4E5898-3914-4259-9D6E-DC7BD79403CF`), decompress
FVMAIN_COMPACT with `lzma` (FORMAT_ALONE), locate the AcpiTables FFS
(`7E374E25-8E01-4FEE-87F2-390C23C606CD`), walk RAW sections keyed by ACPI
signature, and assert size+sha256 of each payload against the expected
inputs (compiled merged DSDT — harness compiles it via iasl if
`tmp/phase-fd2/DSDT.aml` is absent — plus `acpi/moorea-fixed/*.aml`, plus
`Common/SSDT.aml` when locatable via `MU_SILICIUM_SRC`). CSRT/MCFG
absence asserted. Fallback (build-tree FFS sections) is accepted only
when `--expect-sha256` ties it to the FD; otherwise FAIL. Method is
printed on every run.

- v2 artifact: **PASS** (all 9 tables size+hash match, CSRT/MCFG absent).
- v1 artifact (negative seed): **FAIL** exit 1 with exactly 8 failures —
  DSDT size/hash, DBG2 hash, FACP hash, IORT size/hash, CSRT present,
  MCFG present. APIC/FACS/GTDT/PPTT/SSDT correctly pass on v1 (unchanged
  tables). Discrimination proven.

## NOT included (pending other lanes, do not wait for them here)

| Item | Owner |
|---|---|
| memmap MSA split | lane X |
| PIL PGCM INF patch (Windows-side driver INF, not FD) | PIL lane |
| THTZ table patch | lane R |
| validator v3 changes | validator lane |

## Next integration steps

1. Fold stack 3–6 into the default Windows build (promote
   `fd-build-windows2.sh` or add the moorea-fixed patch+copy steps to the
   v1 script in a later integration lane; this lane did not edit v1).
2. When lanes X/R, the PIL INF patch, and validator v3 land, rebuild as
   FD3 and re-run `test-fd2.py` (expect PASS) plus
   `check-acpi.py --strict` (remaining known FAILs from MERGE-REPORT:
   QWLN reserved-map, 10 IORT absent refs, 71-remark gate).
3. Adjudicate remaining MERGE-REPORT blockers (PEP thermal/power stubs,
   CPU `_LPI` FFixedHW encodings, fuel gauge, UCS0 pin104, BTNS map)
   before claiming bootability.
4. On-device smoke (separate, authorized step): confirm AcpiTableDxe
   installs the 9 tables (7 fixed + DSDT + SSDT), no CSRT/MCFG, IORT
   7 nodes, FACP PSCI reset path.

## Files produced by this lane

- `scripts/fd-build-windows2.sh` — fresh-copy reproducible v2 build
- `scripts/test-fd2.py` — stdlib harness (v2 PASS / v1-seed FAIL)
- `patches/a71pkg-moorea-fixed-acpi.patch` — drops CSRT/MCFG INF lines
- `out/SILICIUM_UEFI-windows2.fd` — artifact (sha256 above)
- `logs/phase-fd2-build.log`, `logs/phase-fd2-iasl.log`,
  `logs/phase-fd2-harness-v2.log`, `logs/phase-fd2-harness-v1seed.log`,
  `logs/phase-fd2-envfail.log`, `logs/phase-fd2-inventory.log`
- `FD2-REPORT.md` — this file

Scratch `tmp/phase-fd2/` (tree copy + build) removed at end of lane;
the harness recompiles the merged DSDT on demand if re-run.
