# Windows FD memory-map split around WLAN MSA — audit (lane X)

Host-only, no device/flashing. Deliverables: `patches/a71pkg-memmap-msa.patch`,
`scripts/test-memmap-msa.py` (stdlib), logs `logs/phase-memmap-*.log`.
Requirement source: `acpi/QWLN-AUDIT.md:142-152` (MSA inside FW DXE Heap Conv;
split before WLAN enable). No a71Pkg source in `/home/signalss/a71/uefi` edited;
verification used copies under `tmp/phase-memmap/` (cleaned at lane end).

## 1. Heap mechanism trace (real patch, not PCD, not binary-only)

Heap `0x97700000+0x4500000` Conv is **not** a PCD. It is a runtime C table:

| Fact | Evidence |
|---|---|
| Single heap descriptor, stock XBL map | `a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:48` `{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN}` (hash `3f4872e5…bfde99`, identical hakios-devices copy) |
| Table returned to MemoryInit | `MemoryMapLib.c:115-123` `GetMemoryMap()` → `gMemoryDescriptor` (`:18`); coarse XBL "Kernel" container dropped `:3-9` |
| Descriptor struct + limits | `Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h:42-51` (Name, Address, Length, HobOption, ResourceType, ResourceAttribute, MemoryType, ArmAttributes); count limit 128 `:11` |
| Type macros used by split | `MEM_RES`=EFI_RESOURCE_MEMORY_RESERVED (`MemoryMapLib.h:59`), `SYS_MEM` `:62`, `SYS_MEM_CAP` `:71`, `Conv`=EfiConventionalMemory `:85`, `Reserv`=EfiReservedMemoryType `:92` |
| Lib binding | `a71Pkg/a71.dsc:123` `MemoryMapLib\|a71Pkg/Library/MemoryMapLib/MemoryMapLib.inf` |
| DRAM base PCD (not heap) | `a71Pkg/a71.dsc:68` `PcdSystemMemoryBase\|0x80000000`; `a71.dec` is 0 bytes (no heap PCD declared); MooreaPkg tree: 0 hits for `MemoryMapLib`/`PcdSystemMemoryBase`/`97700000` |
| Neighbours unchanged | `PIL Reserved 0x8AB00000` `:47`, `Sched Heap 0x9BC00000` `:49`, `Display Reserved 0x9C000000+0x1800000` `:50`, `UEFI FD 0x9FC00000+0x300000` `:53` |
| FD base/size | `a71Pkg/a71.fdf:22-23` `$(FD_BASE)\|PcdFdBaseAddress`, `$(FD_SIZE)\|PcdFdSize`; build defines `FD_BASE=0x9FC00000 FD_SIZE=0x300000` (`scripts/fd-build.sh:41,55`) |

Same-file split precedent followed exactly — "Payload" (`MemoryMapLib.c:37-43`):
a Reserv entry (`AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN`) cut out
of a Conv range, ends unchanged, comment states it. The patch entries below
reuse those exact field values; only the Conv head/tail names differ.

## 2. Sister precedent (surya / a52q): no heap split, and why A71 differs

| Platform | DXE Heap (Conv) | PIL container (Reserv) | WLAN region | WLAN inside heap? |
|---|---|---|---|---|
| surya | `0x81320000+0x3600000` (`suryaPkg/.../MemoryMapLib.c:11`) | `PIL_REGION 0x8AB00000+0xDA00000` Reserv (`:20`) | `wlan_msa_region 0x97500000+0x180000` (`surya.dts:23202-23205`); ADSP `0x95700000+0x1E00000` (`:23195-23198`), CDSP `0x93900000+0x1E00000` (`:23188-23191`) | No — MSA/ADSP/CDSP all inside Reserv `PIL_REGION`, heap far below (`..0x84920000`) |
| a52q | `0xA2D70000+0x4800000` (`a52qPkg/.../MemoryMapLib.c:38`) | `PIL Reserved 0x8B000000+0xFE00000` Reserv (`:17`) | `wlan_fw_region 0x93900000+0x200000` (`a52q.dts:22687-22690`); ADSP `0x93C00000+0x3E00000` (`:22680-22683`), CDSP `0x98900000+0x1E00000` (`:22673-22676`), modem `0x8B000000+0x8900000` (`:22645-22648`) | No — all inside Reserv `PIL Reserved (..0x9AE00000)`, heap above (`0xA2D70000..0xA7570000`) |
| a71 (this lane) | `0x97700000+0x4500000` Conv (`a71Pkg/.../MemoryMapLib.c:48`) | `PIL Reserved 0x8AB00000+0xCB00000` Reserv (`:47`, ends `0x97600000`) | runtime `wlan_msa_mem 0x9A700000+0x180000` (`sm7150.dtsi:309-312`; overlay frag@58, QWLN-AUDIT.md:94) | **Yes — whole MSA inside Conv heap** |

Why A71 must split when sisters didn't: sisters' stock PIL containers already
cover their WLAN regions. A71's stock-base regions also fit its FW
`PIL Reserved` (see §3 stock rows: modem `..0x93400000`, ADSP `..0x97500000`,
MSA `0x97500000+0x180000..0x97680000`, NPU ending exactly at heap start
`0x97700000`). The Samsung-overlay **runtime** values that ABL actually applies
(QWLN-AUDIT.md:36-51) move MSA/ADSP/CDSP/NPU up into `0x97700000..0x9BC00000`.
Windows allocates from EFI Conventional memory; an ACPI `Memory32Fixed`
window does not stop the general allocator (QWLN-AUDIT.md:145-146). Hence the
firmware map itself must carve the MSA out before WLAN enable.

## 3. Full overlap audit (harness table, runtime/hakios-cfg values)

Heap original `0x97700000..0x9BC00000`. Primary rows use hakios `uefipil.cfg` /
INVENTORY runtime values; stock-base variants printed separately (conflict
preserved). Full machine output: `logs/phase-memmap-harness.log`.

| Region | Range | Overlap w/ heap | Class (patched) | Source |
|---|---|---|---|---|
| PIL modem | `0x8D000000+0x8C00000` | 0 | outside-ok | `uefipil.cfg:81-82`; INVENTORY.md:78 |
| PIL video | `0x95C00000+0x500000` | 0 | outside-ok | `sm7150.dtsi:299-302` via QWLN-AUDIT.md:91 |
| PIL CDSP | `0x96100000+0x1E00000` | `0x800000` (`0x97700000..0x97F00000` tail) | **inside-heap-split-needed (OPEN)** | `uefipil.cfg:71-72` |
| PIL ADSP | `0x97F00000+0x2800000` | `0x2800000` (full) | **inside-heap-split-needed (OPEN)** | `uefipil.cfg:61-62` |
| **WLAN MSA** | `0x9A700000+0x180000` | `0x180000` (full) | outside-ok via exact Reserv split (this patch) | `sm7150.dtsi:309-312`; QWLN-AUDIT.md:94 |
| NPU | `0x9A880000+0x80000` | `0x80000` (full) | **inside-heap-split-needed (OPEN)** | `sm7150.dtsi:314-317` via QWLN-AUDIT.md:95 |
| modem_shared | `0xBA000000+0x6000000` | 0 | outside-ok | overlay frag@50, QWLN-AUDIT.md:101 |
| WLAN MMIO1 | `0x18800000+0x800000` | 0 (device MMIO) | outside-ok | QWLN-AUDIT.md:21 |
| WLAN MMIO2 | `0x0C250000+0x10` | 0 (device MMIO) | outside-ok | QWLN-AUDIT.md:22 (sisters-only, unverified A71) |
| Display Reserved (ref) | `0x9C000000+0x1800000` | 0 | REF | `MemoryMapLib.c:50` |
| UEFI FD (ref) | `0x9FC00000+0x300000` | 0 | REF | `MemoryMapLib.c:53` |

**Overlap count: 4 firmware regions touch the heap** (CDSP partial, ADSP full,
MSA full, NPU full); within the task-scoped PIL+MSA subset (modem/CDSP/ADSP/MSA)
it is 3 touching (2 full + CDSP partial). No primary row overlaps FD/display
(BAD count 0). Note the CDSP tail + ADSP are contiguous (`0x97700000..0x9A700000`
= the whole lower Conv segment after the patch) — recorded as observation only,
not patched here (see §5 boundary).

Stock-base variants (all outside-ok vs heap, harness `STOCKROW`): modem
`0x8B000000+0x8400000` (`sdmmagpie.dtsi:532-536`), video `0x93400000+0x500000`
(`:538-542`), CDSP `0x93900000+0x1E00000` (`:544-548`), ADSP
`0x95700000+0x1E00000` (`:550-554`), MSA `0x97500000+0x180000` (`:556-560`),
NPU `0x97680000+0x80000` (`:562-566`). So the modem variant conflict does not
change heap classification (both modem variants sit inside FW `PIL Reserved`),
but ADSP/CDSP/MSA/NPU classification flips stock→runtime — that flip is the
entire reason the split exists. DT splash (`0x9C000000+0x1700000`, subset of
display reserve, QWLN-AUDIT.md:60-63) is an intentional REF overlap, excluded
from BAD by construction. Discrepancy preserved: hakios baseline prose says
ADSP "ends at `0xA0700000`" (`docs/hardware-baseline.md:73-74`); its own
base+size gives `0x97F00000+0x2800000 = 0x9A700000` (matches DT neighbour
QWLN-AUDIT.md:77) — arithmetic/table used here, prose end rejected.

## 4. Patch (`patches/a71pkg-memmap-msa.patch`, real)

Base: pristine `a71Pkg` sources (`/home/signalss/a71/uefi`), **stacked after**
`patches/a71pkg-windows-acpi.patch`. Conflict: none — windows patch touches
`a71.dsc`/`a71.fdf`/`Silicium-ACPI/.../AcpiTables.inf` only; this patch touches
`Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` only. Stack
verified on a temp copy (pristine + windows-acpi + memmap-msa, both dry-run and
apply, reverse dry-run): `logs/phase-memmap-patch-apply.log`.

One entry replaced by three (`MemoryMapLib.c:48` → `:53-55` patched):

```
0x97700000+0x03000000 Conv    SYS_MEM/MEM_RES pattern per Payload precedent
0x9A700000+0x00180000 Reserv  AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN
0x9A880000+0x01380000 Conv
```

Partition exact: `0x3000000+0x180000+0x1380000 = 0x4500000`, ends
`0x97700000..0x9BC00000` unchanged; descriptor count 71→73 (≤128,
`MemoryMapLib.h:11`); FD/display/PIL descriptors byte-unchanged.

## 5. Scope boundary (honest)

This patch implements **only** the QWLN-traced MSA split (no invented
addresses/types beyond QWLN-AUDIT.md:147-152). ADSP, CDSP-tail and NPU remain
inside Conventional segments and are labelled
`inside-heap-split-needed` = OPEN required carves **before enabling those
subsystems** (same rule hakios baseline states for DSPs: carve first, or DXE
may allocate over the region). They are printed by the harness on every run;
a future DSP/NPU lane must add those Reserv entries (values already traced
above) — not silently done here.

## 6. Harness (`scripts/test-memmap-msa.py`, stdlib)

Parses patched `MemoryMapLib.c` (explicit arg/`MEMMAP_C`, else auto-candidate,
else patch-file fallback after tmp cleanup). Hard asserts (exit 1): exact heap
partition (no gap/overlap), MSA exactly `Reserv/MEM_RES/AddMem` with zero Conv
overlap, FD/display/PIL descriptors unchanged and outside heap, count ≤128,
no BAD row, MSA row outside-ok. Open splits and stock variants printed-only.

Results: main run **PASS** (9 asserts, split_open_remaining=3) —
`logs/phase-memmap-harness.log`. Seed (MSA base `+0x1000` → `0x9A701000` in tmp
copy): **FAIL exit 1** (partition gap `0x9A700000..0x9A701000` + overlap, MSA
exact assert) — `logs/phase-memmap-seed.log`.

## 7. Integration order

1. Apply `patches/a71pkg-windows-acpi.patch` to the copied uefi tree
   (current `scripts/fd-build-windows.sh:31-35` does this).
2. Apply `patches/a71pkg-memmap-msa.patch` on the same tree. **Note:**
   `fd-build-windows.sh` does not apply it yet — integrator must add that step
   (build scripts were out of scope for this lane; do not rebuild FD without it
   if WLAN will be enabled).
3. Run `python3 scripts/test-memmap-msa.py` (auto-finds `tmp/fdbuild/uefi/...`
   patched file) — expect PASS.
4. Rebuild Windows FD (`bash scripts/fd-build-windows.sh`).

## 8. Open items

- **Modem-region variant (PIL lane pending):** runtime modem
  `0x8D000000+0x8C00000` (hakios cfg, used here) vs stock-base
  `0x8B000000+0x8400000`. Heap classification unaffected (both outside heap,
  inside FW `PIL Reserved`); which region Windows PIL cfg must use stays with
  the PIL lane. ADSP/CDSP/MSA/NPU stock-vs-runtime flip (§3) likewise awaits
  PIL-lane confirmation, but the MSA runtime value is settled by QWLN audit
  (overlay applied by ABL).
- ADSP/CDSP/NPU Reserv carves (§5) before enabling those subsystems.
