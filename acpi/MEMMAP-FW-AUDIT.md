# Firmware-region heap splits ADSP/CDSP/NPU — audit (lane AB)

Host-only, no device. Deliverables: `patches/a71pkg-memmap-fwregions.patch`
(stacked after `patches/a71pkg-memmap-msa.patch`, itself after
`patches/a71pkg-windows-acpi.patch`), `scripts/test-memmap-fw.py` (stdlib),
logs `logs/phase-memmapfw-*.log`. No FD script/FD2/DSL edited; source tree
`/home/signalss/a71/uefi` read-only (copies only under `tmp/phase-memmapfw/`,
cleaned at lane end). Mechanism and MSA precedent: `acpi/MEMMAP-AUDIT.md:11-27,88-107`;
region values traced in `acpi/QWLN-AUDIT.md:80-101,147-152`.

Hierarchy applied: stock > mainline > hakios cfg, conflicts preserved.
The values used are the **stock runtime** values: Samsung dtbo overlay
fragments @52–@64 applied by ABL (QWLN-AUDIT.md:40-51), which mainline
deliberately copies — "Reserved-region addresses below use the stock dtbo
runtime values (fragments @52-@64)" (`sm7150.dtsi:285-289`). The pre-overlay
stock-base DTB (`sdmmagpie.dtsi`) values are recorded per region as
conflicts, not used for the heap split, because ABL applies the overlay
(same fragment set/mechanism already settled for MSA, QWLN-AUDIT.md:46-51).

## 1. Evidence per region

Local trees: mainline `/home/signalss/a71-mainline/linux-mainline/`,
stock `/home/signalss/a71-mainline/linux-android/` (overlay r07 under
`arch/arm64/boot/dts/samsung/`, base under `.../qcom/sdmmagpie.dtsi`),
hakios cfg `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/uefipil.cfg`.

### ADSP — verdict SPLIT (full region inside heap)

| Source | Node / section | reg | file:line |
|---|---|---|---|
| stock runtime (dtbo overlay) | `pil_adsp_mem` = `/fragment@57:target:0` | `<0x0 0x97f00000 0x0 0x2800000>` | `sm7150-sec-a71-eur-overlay-r07.dts:4159-4165` (reg :4163), symbol :8296 |
| mainline DT | `pil_adsp_mem: adsp_mem: adsp@97f00000` | `<0 0x97f00000 0 0x2800000>` | `sm7150.dtsi:304-307` |
| stock device | `qcom,lpass@62400000`, `memory-region = <&pil_adsp_mem>`, firmware `adsp`, pas-id 1 | — | `sdmmagpie.dtsi:2437,2451,2456-2457` |
| hakios PILDxe cfg | `[ADSP]` `ResvMemoryStart/ResvMemorySize` | `0x97f00000` / `0x2800000` | `uefipil.cfg:56-62` (values :61-62) |
| stock base (pre-overlay, conflict) | `pil_adsp_mem: pil_adsp_region@95700000` | `<0 0x95700000 0 0x1e00000>` | `sdmmagpie.dtsi:550-554` |

hakios vs DT: **AGREE exact** with runtime DT (also INVENTORY.md:78).
Stock-base disagrees in base and size — preserved, not used.
Heap intersection: full `0x97F00000+0x2800000`.

### CDSP — verdict SPLIT (heap tail only, `0x800000`)

| Source | Node / section | reg | file:line |
|---|---|---|---|
| stock runtime (dtbo overlay) | `pil_cdsp_mem` = `/fragment@56:target:0` | `<0x0 0x96100000 0x0 0x1e00000>` | `sm7150-sec-a71-eur-overlay-r07.dts:4151-4157` (reg :4155), symbol :8295 |
| mainline DT | `pil_cdsp_mem: cdsp_mem: cdsp@96100000` | `<0 0x96100000 0 0x1e00000>` | `sm7150.dtsi:371-374` |
| stock/mainline device | stock `qcom,turing@8300000` `memory-region = <&pil_cdsp_mem>` pas-id 18; mainline `remoteproc_cdsp` `qcom,sm7150-cdsp-pas` `memory-region = <&cdsp_mem>` | — | `sdmmagpie.dtsi:2574,2588,2593-2594`; `sm7150.dtsi:2487-2490` |
| hakios PILDxe cfg | `[CDSP]` `ResvMemoryStart/ResvMemorySize` | `0x96100000` / `0x1e00000` | `uefipil.cfg:66-72` (values :71-72) |
| stock base (pre-overlay, conflict) | `pil_cdsp_mem: cdsp_regions@93900000` | `<0 0x93900000 0 0x1e00000>` | `sdmmagpie.dtsi:544-548` |

hakios vs DT: **AGREE exact** with runtime DT (also INVENTORY.md:79).
Stock-base disagrees in base only — preserved, not used.
Heap intersection: `0x97700000..0x97F00000` = `0x800000` (region tail).
Only this intersection gets a heap segment; the remainder
`0x96100000+0x1600000` below the heap stays as-is (not listed).

### NPU — verdict SPLIT (full region inside heap; NOT sister-only)

| Source | Node / section | reg | file:line |
|---|---|---|---|
| stock runtime (dtbo overlay) | `npu_mem` = `/fragment@59:target:0` | `<0x0 0x9a880000 0x0 0x80000>` | `sm7150-sec-a71-eur-overlay-r07.dts:4175-4181` (reg :4179), symbol :8298 |
| mainline DT | `npu_mem: npu@9a880000` | `<0 0x9a880000 0 0x80000>` | `sm7150.dtsi:314-317` |
| stock device (proof of existence) | `qcom,npu@0x9800000` `compatible = "qcom,pil-tz-generic"`, pas-id 23, firmware-name `"npu"`, `memory-region = <&npu_mem>`; plus `qcom,msm_npu`/`"qcom,msm-npu"` device included at `sdmmagpie.dtsi:3473` | `<0x9800000 0x800000>` (IO) | `sdmmagpie.dtsi:2702-2710`; `sdmmagpie-npu.dtsi:14-20` |
| hakios PILDxe cfg | **absent** — no `[NPU]` section, 0 hits for `npu` in file | — | `uefipil.cfg` whole file |
| stock base (pre-overlay, conflict) | `npu_mem: npu_region@97680000` | `<0 0x97680000 0 0x80000>` | `sdmmagpie.dtsi:562-566` |

hakios vs DT: **ABSENT** (neither agree nor disagree) — DT governs.
SM7150/sdmmagpie has a real NPU device node and a reserved region in all
three DT layers, so a SKIP verdict would be wrong; the region is not
SM6125/sister-only. Heap intersection: full `0x9A880000+0x80000`.

### WLAN MSA — verdict STILL SPLIT (from msa patch, unchanged)

| Source | Node | reg | file:line |
|---|---|---|---|
| mainline DT | `wlan_msa_mem: wlan-msa@9a700000` | `<0 0x9a700000 0 0x180000>` | `sm7150.dtsi:309-312` |
| stock runtime overlay | fragment@58 | `<0x0 0x9a700000 0x0 0x180000>` | `sm7150-sec-a71-eur-overlay-r07.dts:4167-4173` |
| stock base (conflict) | `wlan_msa_region@97500000` | `<0 0x97500000 0 0x180000>` | `sdmmagpie.dtsi:556-560` |

The fwregions patch keeps the `{"WLAN MSA", 0x9A700000, 0x00180000, ...}`
line byte-identical as context; harness asserts it still present.

## 2. Patch and final heap partition

`patches/a71pkg-memmap-fwregions.patch` touches only
`Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`, follows the
msa patch style exactly (`AddMem, MEM_RES, SYS_MEM_CAP, Reserv,
WRITE_BACK_XN` for Reserv segments, Payload precedent, MEMMAP-AUDIT.md:24-27).
Base = pristine file + msa patch (windows-acpi patch touches
`a71.dsc`/`a71.fdf`/`AcpiTables.inf` only — verified in harness
STACK-NOTE and `logs/phase-memmapfw-patch-apply.log`).

Final partition of DXE Heap `0x97700000+0x4500000` (address-ordered, 5 segments):

| # | Segment | Range | Type | Traced region |
|---|---|---|---|---|
| 1 | `PIL CDSP Heap Tail` | `0x97700000+0x00800000` .. `0x97F00000` | Reserv/MEM_RES | CDSP intersection only |
| 2 | `PIL ADSP` | `0x97F00000+0x02800000` .. `0x9A700000` | Reserv/MEM_RES | ADSP full |
| 3 | `WLAN MSA` | `0x9A700000+0x00180000` .. `0x9A880000` | Reserv/MEM_RES | MSA (msa patch) |
| 4 | `PIL NPU` | `0x9A880000+0x00080000` .. `0x9A900000` | Reserv/MEM_RES | NPU full |
| 5 | `DXE Heap Upper` | `0x9A900000+0x01300000` .. `0x9BC00000` | Conv/SYS_MEM | heap tail |

Exact: `0x800000+0x2800000+0x180000+0x80000+0x1300000 = 0x4500000`, ends
`0x97700000..0x9BC00000` unchanged; descriptor count 71 (stock) → 73 (msa)
→ 75 (fwregions), ≤128 (`MemoryMapLib.h:11`); FD/display/PIL Reserved
descriptors byte-unchanged, no heap segment overlaps
FD `0x9FC00000+0x300000` or display reserve `0x9C000000+0x1800000`.
Note segment 1 starts at the heap base, so no leading Conv remains —
the whole lower heap is firmware-reserved (CDSP tail is contiguous with ADSP).

## 3. Harness (`scripts/test-memmap-fw.py`, stdlib)

Builds temp stack under `tmp/phase-memmapfw/harness-stack/`: copies
`MemoryMapLib.c` from `/home/signalss/a71/uefi/...` (MEMMAP-AUDIT.md:15),
applies msa patch then fwregions patch via subprocess `patch --batch -p1`
(reports PATCH-FAIL → exit 2 on failure), parses `gMemoryDescriptor[]`
(hex pairs + types), asserts exact heap partition, per-region
Reserv coverage of each verified heap intersection with zero Conv overlap,
MSA still present, no FD/display overlap, FD/display/PIL descriptors
unchanged, count ≤128. Explicit file via arg/`MEMMAP_C` also supported.
Seed `--seed` (or `MEMMAP_FW_SEED=1`): ADSP base `+0x1000` in tmp copy.

Results: main run **PASS** (12 asserts, 5 heap segments) —
`logs/phase-memmapfw-harness.log`. Seed: **FAIL exit 1** (partition gap
`0x97F00000..0x97F01000` + overlap at MSA, ADSP/MSA coverage FAILs) —
`logs/phase-memmapfw-seed.log`. Stack apply/reverse-dry-run verified
independently — `logs/phase-memmapfw-patch-apply.log`.

## 4. Integration stack order

1. `patches/a71pkg-windows-acpi.patch` (current `scripts/fd-build-windows.sh:31-34`).
2. `patches/a71pkg-memmap-msa.patch`.
3. `patches/a71pkg-memmap-fwregions.patch`.
4. `python3 scripts/test-memmap-fw.py` — expect PASS.
5. Rebuild Windows FD.

**Note:** `scripts/fd-build-windows.sh` does not apply steps 2–3 yet —
integrator must add them (build scripts out of scope for this lane; do not
enable ADSP/CDSP/NPU/WLAN subsystems on an FD built without these splits).

## 5. Remaining heap risks

- **Modem region variant (PIL lane pending) — pending segment update:**
  runtime `0x8D000000+0x8C00000` (`sm7150.dtsi:376-379`, `uefipil.cfg:81-82`,
  overlay frag@54) vs stock-base `0x8B000000+0x8400000`
  (`sdmmagpie.dtsi:532-536`). Both variants sit outside the heap (inside FW
  `PIL Reserved`), so no heap segment now; if the PIL lane settles on a
  variant/cfg that moves the region, a segment update will be needed then.
  Harness prints both variants as PENDINGROW every run.
- **IPA/GPU small regions still inside the Conv tail (OPEN, out of scope):**
  `pil_ipa_fw_mem 0x9A900000+0x10000` (`sm7150.dtsi:319-322`),
  `pil_ipa_gsi_mem 0x9A910000+0x5000` (`sm7150.dtsi:324-327`),
  `pil_gpu_mem 0x9A915000+0x2000` (`sm7150.dtsi:329-332`) lie in segment 5
  (`DXE Heap Upper` Conv) after the NPU split. Carve them before enabling
  IPA/GPU (same rule as MEMMAP-AUDIT.md:114-118). Harness prints them OPEN.
- CDSP below-heap portion (`0x96100000+0x1600000`) is not given a descriptor
  by this patch (task rule: remainder stays as-is); it is already covered
  in part by FW `PIL Reserved` (`0x8AB00000+0xCB00000` .. `0x97600000`)
  with a `0x97600000..0x97700000` unlisted gap. PIL loading correctness for
  that portion is the PIL lane's concern, unchanged here.
- Stock-base vs runtime conflicts (§1) preserved; if a future boot path
  uses pre-overlay DTB values, ADSP/CDSP/NPU/MSA bases revert below the
  heap and these Reserv segments would reserve the wrong (runtime) ranges
  — acceptable only under the ABL-applies-overlay assumption traced in
  QWLN-AUDIT.md:40-51.
