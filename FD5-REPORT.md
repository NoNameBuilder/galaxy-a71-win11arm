# FD integration build #5 — FD4 + memmap-reserved patches

Host-only, no device/flashing. Replacement parallel lane BH.
Scope in: FD4 stack (`scripts/fd-build-windows4.sh`, sha256 still
`8c81f2f8…` at snapshot, read-only) plus the two memmap descriptor
patches FD4 lacked — `patches/a71pkg-memmap-reserved.patch` (75→78)
then `patches/a71pkg-memmap-reserved2.patch` (78→89) — on
`MemoryMapLib.c`. DSDT unchanged vs FD4: compiled from
`acpi/merged2/a71-merged2.dsl` (sha256 `b04fa1a1…`, 2193 lines).
v4 files untouched (`scripts/fd-build-windows4.sh`,
`scripts/test-fd4.py`, `out/SILICIUM_UEFI-windows4.fd`, all original
patch files, source Mu tree `/home/signalss/a71/uefi` read-only copy
only).

## Result

| Item | Value |
|---|---|
| Build | `- Done -` first attempt, no retries (`logs/phase-fd5-build.log`) |
| Artifact | `out/SILICIUM_UEFI-windows5.fd` |
| sha256 | `b2aba2929ca94249e3bf9488627ff0cfb4c0bc556eb9f579ee47b5f1e3f3a852` |
| Size | 3145728 B (0x300000, unchanged from FD4) |
| FVMAIN used | 8949840 / 8953856 B, 4016 B free (FD4: 8906832 used, 1968 B free) |
| FVMAIN_COMPACT used | 1595984 / 3145728 B (FD4: 1591528; +4456) |
| iasl (merged2) | 0 Errors, 0 Warnings, 69 Remarks (in build log) |
| Harness v5 (FD5) | **PASS** exit 0, 66 PASS / 0 FAIL (`logs/phase-fd5-harness-v5.log`) |
| Harness v5 seed | **FAIL** exit 1, expected — corrupted CDSP SEC carve base (`logs/phase-fd5-harness-seed.log`) |
| Harness v5 vs FD4 artifact | **PASS** tables-only exit 0 (`logs/phase-fd5-harness-fd4-tables.log`) — see Tables |
| Harness v5 built-tree memmap | **PASS** exit 0 (`logs/phase-fd5-memmap-built-tree.log`) |
| Harness v5 post-clean | **PASS** exit 0 (`logs/phase-fd5-harness-postclean.log`) |
| Stackfix patch | **not needed** — every patch applied clean on first attempt; no `patches/a71pkg-fd5-stackfix.patch` produced |

## Stack (`scripts/fd-build-windows5.sh`, new, based on v4)

Fresh copy in `tmp/phase-fd5/uefi` every run (rsync from Mu source;
`config/a71.env` sourced in-script, values not printed):

1. `patch -p1 patches/a71pkg-windows-acpi.patch` — **applied**
2. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` — **applied**
3. `patch -p1 patches/a71pkg-memmap-msa.patch` — **applied**
4. `patch -p1 patches/a71pkg-memmap-fwregions.patch` — **applied**
5. `patch -p1 patches/a71pkg-memmap-reserved.patch` — **applied** (new in FD5)
6. `patch -p1 patches/a71pkg-memmap-reserved2.patch` — **applied** (new in FD5)
7. `patch -p1 patches/a71pkg-memmap-modem.patch` — **applied clean**
   (comment-only, neutral; attempted non-fatally as in v4)
8. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml`;
   delete `CSRT.aml`/`MCFG.aml`.
9. `iasl acpi/merged2/a71-merged2.dsl` → DSDT.aml (0/0, 69 remarks).
10. v1 `fd-build.sh` tail on the phase-fd5 copy (EDK2 conf,
    `extract-stock-drivers.py`, BootShim make, `build -p
    Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`).
11. Copy FD → `out/SILICIUM_UEFI-windows5.fd`; print sha256/size.

Env-fail probes pass: `A71_STOCK_XBL=/nonexistent` and
`MU_SILICIUM_SRC=/nonexistent` both exit 1 naming the input
(`logs/phase-fd5-envfail.log`).

## Tables vs FD4 — identical 9/9

Extracted from both FDs by the harness LZMA/FFS walk
(`logs/phase-fd5-table-compare.log`): **all 9 tables byte-identical**
(size + sha256), CSRT/MCFG absent in both. Expected: FD5 delta is
memmap-only, DSDT source unchanged. Overall FD hash still differs
(`86e5de24…` FD4 → `b2aba292…` FD5) from the larger descriptor table.

| Table | FD5 = FD4 size | sha256 |
|---|---|---|
| APIC | 724 B | `93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036` |
| DBG2 | 348 B | `91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b` |
| DSDT | 12563 B | `dcfebbd1222995e19b82e31dce4d2397eb452a3c4ff12c6a50d4c00f65713939` |
| FACP | 276 B | `e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062` |
| FACS | 64 B | `8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda` |
| GTDT | 156 B | `723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a` |
| IORT | 1921 B | `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc` |
| PPTT | 414 B | `b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba` |
| SSDT | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` |

DSDT = `iasl(merged2)` 12563 B in both (harness recompiles on demand
when `tmp/phase-fd5/DSDT.aml` absent).

## Memmap verified — descriptors 78 → 89

Descriptor delta **verified**: harness parses **89** descriptors from
the tmp stack (pristine + msa + fwregions + reserved + reserved2)
**and** from the actual built-tree `MemoryMapLib.c`
(`--memmap-c`, PASS exit 0). 89 ≤ 128 (`MemoryMapLib.h` limit).
Breakdown: FD4-era stack 75 → reserved patch1 +3 = 78 → reserved2
+11 = 89 (Above Kernel 1→10 segs +9, Above Payload 1→3 segs +2).

DXE heap `0x97700000+0x4500000` partition intact as 8 segments (the
5 MEMMAP-FW segments, with the 5th Conv tail carved by patch1):

| Segment | Range | Type |
|---|---|---|
| PIL CDSP Heap Tail | `0x97700000+0x00800000` | Reserv/MEM_RES |
| PIL ADSP | `0x97F00000+0x02800000` | Reserv/MEM_RES |
| WLAN MSA | `0x9A700000+0x00180000` | Reserv/MEM_RES |
| PIL NPU | `0x9A880000+0x00080000` | Reserv/MEM_RES |
| PIL IPA FW | `0x9A900000+0x00010000` | Reserv/MEM_RES (patch1) |
| PIL IPA GSI | `0x9A910000+0x00005000` | Reserv/MEM_RES (patch1) |
| PIL GPU | `0x9A915000+0x00002000` | Reserv/MEM_RES (patch1) |
| DXE Heap Upper | `0x9A917000+0x012E9000` | Conv/SYS_MEM |

Exact cover `0x800000+0x2800000+0x180000+0x80000+0x10000+0x5000+0x2000
+0x12E9000 = 0x4500000`. IPA/GPU carves present-exact (harness
asserts each). Modem `0x8D000000+0x08C00000` still inside stock
`PIL Reserved 0x8AB00000+0x0CB00000`, zero Conv cover.

reserved2's 6 carves present-exact (all Reserv/MEM_RES/AddMem):
`CDSP SEC 0xA4000000+0xC00000`, `TIMA Region 0xB0100000+0x100000`,
`RKP Region 0xB0200000+0x200000`, `Modem Shared 0xBA000000+0x6000000`,
`Camera Mem 0xC2000000+0x25800000`, `SEC DEBUG RDX 0x100000000+0x5900000`.

DT classification vs the 31-node runtime reserved-memory set:
**SPLIT-NEEDED == 0**; counts {21 RESERV-OK, 9 NO-CONV-SAFE,
0 SPLIT-NEEDED, 1 OUTSIDE-DRAM} — matches
`acpi/MEMMAP-RESERVED2-AUDIT.md`. FD/display descriptors unchanged;
no heap segment overlaps FD/display.

## Harness: `scripts/test-fd5.py`

Stdlib, standalone (no config values printed), adapted from
`scripts/test-fd4.py`. Part (a): test-fd4 LZMA/FFS method — 9 tables
vs inputs (merged2 DSDT on demand, moorea-fixed AMLs, `Common/SSDT.aml`),
CSRT/MCFG absent. Part (b): copy pristine `MemoryMapLib.c` (resolution
`--mu-src` → env `MU_SILICIUM_SRC` → `config/a71.env` → default
`/home/signalss/a71/uefi`), apply msa → fwregions → reserved →
reserved2 (+ `a71pkg-fd5-stackfix` if present) in
`tmp/phase-fd5/memmap-harness`, assert count 89, heap 8-seg partition,
IPA/GPU carves, 6 reserved2 carves, modem-in-PIL-Reserved, and DT
classification SPLIT-NEEDED==0. DT parse/classify logic **copied from
`scripts/test-memmap-reserved2.py`** (lane AZ, read-only; same DT
sources and merge rule overlay > stock > mainline). `--memmap-c PATH`
parses an explicit C file. Exit: 0 PASS, 1 FAIL, 2 BLOCKED.

Results:

- FD5 artifact + stack: **PASS** exit 0, 66/66 asserts
  (`logs/phase-fd5-harness-v5.log`); built-tree `--memmap-c` PASS
  (`logs/phase-fd5-memmap-built-tree.log`); post-clean re-run PASS
  (`logs/phase-fd5-harness-postclean.log`).
- Seed (`--seed`): **FAIL** exit 1, expected
  (`logs/phase-fd5-harness-seed.log`) — corrupt one reserved2 carve
  base (`CDSP SEC 0xA4000000 → 0xA4001000`) in the tmp-patched C.
  Exactly 3 asserts fail: `reserved2 carve CDSP SEC exact`,
  `DT classification counts exact` (cdsp_sec_mem RESERV-OK →
  NO-CONV-SAFE, reserv short 0x1000) and `reserved2 six DT nodes
  full-Reserv`. (SPLIT-NEEDED==0 itself still passes under this seed:
  the shifted head becomes an unlisted gap, not Conv.)
- FD4 artifact (`--fd out/SILICIUM_UEFI-windows4.fd --skip-memmap`):
  **PASS** exit 0 (`logs/phase-fd5-harness-fd4-tables.log`) — tables
  identical 9/9 as expected. Note the memmap section is source-based,
  not artifact-based, so a full run against FD4 would also pass
  memmap; the seed above is the memmap negative control.

## NOT included in FD5 (future merged3 / FD6)

- SMMU `_HRV` patch — lane BE pending, not in this build.
- DOD patch — lane BA pending, not in this build.
- Device-gap outcomes — lane BF pending, not in this build.

## Residuals / NOT proven

- No Windows boot proof: host-only build + byte-level harness only;
  nothing flashed or booted.
- `_TMP` stubs: all 7 thermal zones still `Return (Zero)` in merged2
  (unchanged from FD4) — OSPM sees 0 K.
- DT stock-base vs runtime conflicts and the qseecom runtime span
  over FV/FD BsData descriptors: flagged in the reserved audits,
  unchanged by this build (Conv-free either way).
- reserved2 security-region carves (rkp/tima/sec_debug/cdsp_sec) are
  allocator protection only — no TZ configuration change
  (MEMMAP-RESERVED2-AUDIT.md §5).

## Files produced by this lane

- `scripts/fd-build-windows5.sh` — new (based on v4; sha256
  `444fc6a2…` at report time)
- `scripts/test-fd5.py` — new stdlib harness (tables + memmap + DT
  classification; PASS on FD5, FAIL on seed)
- `out/SILICIUM_UEFI-windows5.fd` — artifact (sha256 above)
- `FD5-REPORT.md` — this file
- `logs/phase-fd5-inventory.log`, `logs/phase-fd5-envfail.log`,
  `logs/phase-fd5-build.log`, `logs/phase-fd5-harness-v5.log`,
  `logs/phase-fd5-harness-seed.log`,
  `logs/phase-fd5-harness-fd4-tables.log`,
  `logs/phase-fd5-memmap-built-tree.log`,
  `logs/phase-fd5-table-compare.log`,
  `logs/phase-fd5-harness-postclean.log`
- No `patches/a71pkg-fd5-stackfix.patch` (not needed: all patches
  applied clean on first attempt, modem included)

Scratch `tmp/phase-fd5/` (tree copy + build + harness dirs) removed
at end of lane; the harness recompiles the merged2 DSDT and rebuilds
the memmap tmp stack on demand if re-run.
