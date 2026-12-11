# FD integration build #4 — FD3 stack + merged2 DSDT

Host-only, no device/flashing. Replacement lane AX.
Scope in: FD3 stack (windows-acpi + moorea-fixed-acpi + memmap-msa +
memmap-fwregions + comment-only memmap-modem, moorea-fixed common tables,
CSRT/MCFG absent) with the single FD4 delta vs FD3: DSDT compiled from
`acpi/merged2/a71-merged2.dsl` (MERGE2-REPORT.md: iasl 0/0, 2193 lines)
instead of the FD2/FD3 `acpi/merged/a71-merged.dsl`.
v1/v2/v3 files untouched (`scripts/fd-build-windows*.sh` v1-v3,
`scripts/test-fd2.py`, `scripts/test-fd3.py`, `out/*windows{,2,3}.fd`,
all original patch files, source Mu tree `/home/signalss/a71/uefi`
read-only copy only). `scripts/check-acpi.py` was not touched by this
lane (validator lanes active; see Checker below).

## Result

| Item | Value |
|---|---|
| Build method | **AS script used read-only** (below), not a tmp-adapted v3 |
| Build | `- Done -` first attempt, no retries (`logs/phase-fd4-build.log`) |
| Artifact | `out/SILICIUM_UEFI-windows4.fd` |
| sha256 | `86e5de24c7c7cb48add6da0cd542d285360cac7b118fe6b74208086b2ac563db` |
| Size | 3145728 B (0x300000, unchanged from FD3) |
| FVMAIN used | 8906832 / 8908800 B, 1968 B free (FD3: 8905520 used, 3280 B free; +1312) |
| FVMAIN_COMPACT used | 1591528 / 3145728 B (FD3: 1591464; +64 aligned) |
| iasl (merged2) | 0 Errors, 0 Warnings, 69 Remarks (`logs/phase-fd4-iasl.log`, also in build log) |
| Harness v4 (FD4) | **PASS** exit 0 (`logs/phase-fd4-harness-v4.log`) |
| Harness v4 seed FD3 | **FAIL** exit 1, expected — DSDT size+sha only (`logs/phase-fd4-harness-seed-fd3.log`) |
| Harness v4 seed FD2 | **FAIL** exit 1, expected — DSDT size+sha only, tables-only run (`logs/phase-fd4-harness-seed-fd2.log`) |
| Harness v4 post-clean | **PASS** exit 0 (`logs/phase-fd4-harness-postclean.log`) |
| Stackfix patch | **not needed** — every patch applied clean on first attempt; no `patches/a71pkg-fd4-stackfix.patch` produced |

## Method used (AS script, read-only execution)

`scripts/fd-build-windows4.sh` was **present at lane start** and stable:
sha256 `8c81f2f86b95da1a7ad9fbbfadf08aff1180655f0c2bad68a9c4a629e9ce5cec`
at snapshot (`logs/phase-fd4-inventory.log`, 2026-12-11T18:58+02:00) and
identical at every re-check (pre-build, post-build, post-clean). Per
lane instructions it was used **as-is, read-only, as the build driver**;
it was not edited, and no tmp-adapted v3 copy was needed. Context shas
at snapshot: `fd-build-windows3.sh` `b66ebc0b…`, `test-fd3.py` `65e9b476…`,
merged2 DSL `b04fa1a1…` (96885 B, 2193 lines).

Stack in the copied tree `tmp/phase-fd4/uefi` (fresh rsync from the Mu
source every run; `config/a71.env` sourced in-script, values not printed):

1. `patch -p1 patches/a71pkg-windows-acpi.patch` — **applied**
2. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` — **applied**
3. `patch -p1 patches/a71pkg-memmap-msa.patch` — **applied**
4. `patch -p1 patches/a71pkg-memmap-fwregions.patch` — **applied**
5. Optional `patches/a71pkg-memmap-stackfix.patch` — **absent, skipped**
6. `patch -p1 patches/a71pkg-memmap-modem.patch` — **applied clean**
   (comment-only negative)
7. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml` over
   pristine Moorea tables; delete `CSRT.aml`/`MCFG.aml`.
8. `iasl acpi/merged2/a71-merged2.dsl` → `tmp/phase-fd4/DSDT.aml`
   (0 Errors, 0 Warnings, 69 Remarks); copy to
   `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml`.
9. v1 `fd-build.sh` tail on the phase-fd4 copy (EDK2 conf,
   `extract-stock-drivers.py` from stock XBL, BootShim make,
   `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`).
10. Copy FD → `out/SILICIUM_UEFI-windows4.fd`; print sha256/size.

Env-fail probes still pass: `A71_STOCK_XBL=/nonexistent` and
`MU_SILICIUM_SRC=/nonexistent` both exit 1 naming the input
(`logs/phase-fd4-envfail.log`).

## Table identity vs FD3

Extracted from both FDs by the harness LZMA/FFS walk
(`logs/phase-fd4-table-compare.log`): **only DSDT differs**;
the other 8 tables are byte-identical (size + sha256), CSRT/MCFG
absent in both. Overall FD hash differs (`e5c80aaf…` FD3 →
`86e5de24…` FD4) from the DSDT change alone.

| Table | FD3 size | FD4 size | FD4 sha256 | vs FD3 |
|---|---|---|---|---|
| APIC | 724 B | 724 B | `93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036` | identical |
| DBG2 | 348 B | 348 B | `91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b` | identical |
| DSDT | 11250 B | **12563 B** | `dcfebbd1222995e19b82e31dce4d2397eb452a3c4ff12c6a50d4c00f65713939` | **+1313 B, new hash** (FD3: `10b8f8f5…`) |
| FACP | 276 B | 276 B | `e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062` | identical |
| FACS | 64 B | 64 B | `8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda` | identical |
| GTDT | 156 B | 156 B | `723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a` | identical |
| IORT | 1921 B | 1921 B | `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc` | identical |
| PPTT | 414 B | 414 B | `b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba` | identical |
| SSDT | 61 B | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` | identical |

DSDT size delta: **11250 → 12563 B (+1313 B)**.

## Memmap segments verified

Same as FD3 (memmap stack unchanged; FD4 delta is DSDT only). Heap
`DXE Heap 0x97700000+0x4500000` partitioned exactly into the MEMMAP-FW
5 segments (75 descriptors, ≤128), verified both on the harness tmp
stack (pristine `MemoryMapLib.c` + msa + fwregions patches) and on the
actual built-tree copy (`--memmap-c`, descriptors at lines 62–66;
`logs/phase-fd4-memmap-built-tree.log`, PASS exit 0):

| # | Segment | Range | Type |
|---|---|---|---|
| 1 | `PIL CDSP Heap Tail` | `0x97700000+0x00800000` | Reserv/MEM_RES/AddMem |
| 2 | `PIL ADSP` | `0x97F00000+0x02800000` | Reserv/MEM_RES/AddMem |
| 3 | `WLAN MSA` | `0x9A700000+0x00180000` | Reserv/MEM_RES/AddMem |
| 4 | `PIL NPU` | `0x9A880000+0x00080000` | Reserv/MEM_RES/AddMem |
| 5 | `DXE Heap Upper` | `0x9A900000+0x01300000` | Conv/SYS_MEM/AddMem |

Exact cover `0x800000+0x2800000+0x180000+0x80000+0x1300000 = 0x4500000`,
plus modem winner `0x8D000000+0x08C00000` fully inside stock
`PIL Reserved 0x8AB00000+0x0CB00000` (Reserv, zero Conv cover — modem
patch is comment-only by design). FD/display descriptors unchanged;
no heap segment overlaps FD/display. Open (unchanged from FD3):
IPA/GPU small regions still inside Conv tail segment 5 — carve before
enabling IPA/GPU.

## Harness: scripts/test-fd4.py

Stdlib, self-contained, standalone (no config values printed), adapted
from `scripts/test-fd3.py`. Part (a): test-fd3 LZMA/FFS method — all
9 tables vs inputs (merged2 DSDT recompiled on demand to
`tmp/phase-fd4/DSDT.aml` when absent, moorea-fixed AMLs,
`Common/SSDT.aml`), CSRT/MCFG absent asserted. Part (b): copy pristine
`MemoryMapLib.c` from the Mu source (resolution: `--mu-src` → env
`MU_SILICIUM_SRC` → `config/a71.env` → `/home/signalss/a71/uefi`),
apply msa + fwregions (+ memmap-stackfix / fd4-stackfix if present) in
`tmp/phase-fd4/memmap-harness`, parse `gMemoryDescriptor[]`, assert
the 5-segment partition + MSA subrange + modem-inside-PIL-Reserved.
`--memmap-c PATH` parses an explicit C file; `--seed` corrupts the
PIL ADSP base in the tmp copy. Exit: 0 PASS, 1 FAIL, 2 BLOCKED.

Results:

- FD4 artifact + stack: **PASS** exit 0 (`logs/phase-fd4-harness-v4.log`),
  including post-clean re-run PASS (`logs/phase-fd4-harness-postclean.log`;
  DSDT recompiled on demand after `tmp/phase-fd4/` removal).
- FD3 seed (`--fd out/SILICIUM_UEFI-windows3.fd`): **FAIL** exit 1,
  expected (`logs/phase-fd4-harness-seed-fd3.log`) — exactly the 2 DSDT
  asserts fail (`fd 11250B vs merged 12563B`, sha `10b8f8f5…` vs
  `dcfebbd1…`); all other tables + memmap pass. FD2 artifact likewise
  FAILs tables-only (`logs/phase-fd4-harness-seed-fd2.log`).
- Built-tree memmap: **PASS** exit 0 (`logs/phase-fd4-memmap-built-tree.log`).

## Checker (read-only, not part of harness verdict)

`scripts/check-acpi.py` was run read-only as a subprocess against
`acpi/merged2/a71-merged2.dsl` (`logs/phase-fd4-check-acpi.log`); this
lane did not edit it. **Its sha moved mid-lane** (validator lane
active): `925f55bd…` at snapshot → `019a518d…` at checker-run and
post-clean times. The live checker at run time **does** contain the
ThermalZone scope handling (`\b(Device|ThermalZone|…)` token,
line 305) — the 54 duplicate-path false FAILs MERGE2-REPORT recorded
against the snapshot checker are gone. Run result at sha `019a518d…`:
**50 PASS / 1 FAIL / 21 WARN, exit 1**; `PASS duplicate 0 duplicate
paths among 453 objects`, `PASS iasl 0 errors 0 warnings` (69 remarks
WARN). The sole FAIL is `irq-complete missing-_SB.URS0.USB0`
(expected-n=3, actual-gic-n=2) — a DSL/checker completeness question
for the validator/DSL lanes, not an FD-build defect. Because the
checker is still moving, treat any single-sha validator number as
time-stamped; the FD4 DSDT itself is iasl-clean (0/0) regardless.

## Residuals / NOT proven

- `_TMP` stubs: all 7 thermal zones (TZ1/3/5/9/15/18/40) still
  `Method (_TMP…) { Return (Zero) }` in merged2 — OSPM sees 0 K, no
  thermal protection can fire from temperature (MERGE2-REPORT §Pending).
- No Windows boot proof: host-only build + byte-level harness only;
  nothing was flashed or booted.
- Validator: 1 FAIL (USB0 irq-complete) + 69 iasl remarks gate at
  checker sha `019a518d…`; checker sha is volatile (validator lanes
  active during this lane).
- Memmap open item unchanged from FD3: IPA/GPU small regions inside
  the Conv tail segment 5.

## Files produced by this lane

- `scripts/fd-build-windows4.sh` — AS lane's script, **not edited by
  this lane** (executed read-only; sha above)
- `scripts/test-fd4.py` — stdlib harness (tables + memmap; PASS on FD4,
  FAIL on FD3/FD2 seeds)
- `out/SILICIUM_UEFI-windows4.fd` — artifact (sha256 above)
- `logs/phase-fd4-inventory.log`, `logs/phase-fd4-iasl.log`,
  `logs/phase-fd4-build.log`, `logs/phase-fd4-harness-v4.log`,
  `logs/phase-fd4-harness-seed-fd3.log`,
  `logs/phase-fd4-harness-seed-fd2.log`,
  `logs/phase-fd4-harness-postclean.log`,
  `logs/phase-fd4-memmap-built-tree.log`,
  `logs/phase-fd4-table-compare.log`, `logs/phase-fd4-envfail.log`,
  `logs/phase-fd4-check-acpi.log`
- `FD4-REPORT.md` — this file
- No `patches/a71pkg-fd4-stackfix.patch` (not needed: all patches
  applied clean on first attempt)

Scratch `tmp/phase-fd4/` (tree copy + build + harness dirs) removed at
end of lane; the harness recompiles the merged2 DSDT and rebuilds the
memmap tmp stack on demand if re-run.
