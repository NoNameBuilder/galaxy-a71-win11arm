# QWLN MMIO reserved-map adjudication (lane S)

Host-only, no device. Scope: validator FAIL on `AMSS.QWLN` window
`0x9A700000` (MERGE-REPORT.md:62-66,182-183). Harness:
`scripts/test-qwln-map.py` (stdlib; parses DT + DSL, prints the table
below, asserts parse completeness). Log: `logs/phase-qwln-harness.log`.
No DSL/fragment/Makefile/FD file edited.

Validator snapshot: `scripts/check-acpi.py` read-only here. Hash at lane
start `41e93b83…44aaac`; it drifted mid-lane to `8c3cb37b…2d426a3e`
(validator-v2 lane editing concurrently; harness locates `RESERVED`
dynamically and prints the live hash + block every run — see log).
Range **values** were identical in both snapshots:
`DRAM 0x80000000..0x100000000`, `FD 0x9FC00000+0x300000`,
`DISPLAY_RESERVE 0x9C000000+0x1800000`.

## Verdict (summary)

| QWLN window (extra-wlan-bt.dsl) | Verdict |
|---|---|
| MMIO1 `0x18800000+0x800000` (:108) | `DT-MMIO-EXACT` — no conflict |
| MMIO2 `0x0C250000+0x10` (:109) | `SISTERS-ONLY-UNVERIFIED` — still absent from every DT searched; no reserved-map conflict |
| MMIO3/MSA `0x9A700000+0x180000` (:110) | **`FALSE-POSITIVE`** vs validator map; exact DT node `wlan_msa_mem`. Separate firmware action required (below) |

## Q1 — what is at 0x9A700000?

A dedicated DT reserved-memory carveout, not free DRAM and not an
MMIO hole: `wlan_msa_mem: wlan-msa@9a700000 { reg = <0 0x9a700000 0
0x180000>; no-map; }` — mainline `sm7150.dtsi:309-312`, inside
`reserved_memory: reserved-memory` (`sm7150.dtsi:254`). Size
`0x180000` (1.5 MiB), exactly the QWLN window. The wifi device points
at it: `wifi@18800000 … memory-region = <&wlan_msa_mem>`
(`sm7150.dtsi:2304-2322`, reg :2306, `iommus = <&apps_smmu 0x240 0x1>`
:2308, `qcom,msa-fixed-perm` :2322).

Stock-vs-mainline conflict (preserved): the **pre-overlay base DTB**
puts the same named node at `0x97500000+0x180000`
(`sdmmagpie.dtsi:556-560`, icnss `qcom,wlan-msa-fixed-region =
<&wlan_msa_mem>` `sdmmagpie.dtsi:2712-2733`). The Samsung A71 EUR
dtbo overlay overrides that node's reg to `0x9A700000`:
`fragment@58 … reg = <0x0 0x9a700000 0x0 0x180000>`
(`sm7150-sec-a71-eur-overlay-r07.dts:4167-4173`), symbol
`wlan_msa_mem = "/fragment@58:target:0"` (:8297). All A71 EUR
overlays r00–r07 carry the identical `0x9A700000` fragment@58 reg
(checked programmatically). Mainline models the runtime value on
purpose: "Reserved-region addresses below use the stock dtbo runtime
values (fragments @52-@64)" (`sm7150.dtsi:285-289`); board file:
ABL applies overlay r06, "r06/r07 content is identical"
(`sm7150-samsung-a71.dts:5-8`). Neighbours in the same overlay agree:
fragment@59 npu `0x9a880000+0x80000` (r07:4175-4181), contiguous with
the MSA end.

Named-node rule (stated for any dual-claim): if two DT nodes claimed
the same range, the named upstream node wins and the conflict is
preserved, not resolved. That case does **not** occur at
`0x9A700000` in the runtime set (harness: 0 internal overlaps, below);
the 975-vs-9A7 difference is base-DTB vs applied-overlay versioning
of the *same* named node `wlan_msa_mem`, and the overlay runtime
value wins for A71 EUR. (A real dual-claim exists at the display
base in the stock-base tree — `cont_splash_region@9c000000+0x1700000`
inside `disp_rdump_region@9c000000+0x1800000`,
`sdmmagpie.dtsi:638-644`; firmware/validator use the larger
`0x1800000` — see recipe.)

Programmatic overlaps of MSA `[0x9A700000,0x9A880000)` (harness
`OVERLAP-QWLN-MSA` lines):

| Other range | Overlap? | Evidence |
|---|---|---|
| Display reserve validator/XBL `0x9C000000+0x1800000` → `0x9D800000` | none, gap `0x1780000` | `check-acpi.py` RESERVED; hakios `MemoryMapLib.c:50`; baseline:31 |
| DT splash `cont_splash_mem 0x9C000000+0x1700000` → `0x9D700000` | none, gap `0x1780000` | `sm7150.dtsi:361-364`; board `framebuffer@9c000000` `sm7150-samsung-a71.dts:53-55` |
| FD `0x9FC00000+0x300000` → `0x9FF00000` | none, gap `0x5380000` | `MemoryMapLib.c:53`; hakios `board.dts:57-62` |
| Kernel reserve (INVENTORY) `0x80000000+0x22B00000` → `0xA2B00000` | yes — whole MSA inside | `INVENTORY.md:20`; coarse container, see Q2 |
| Validator DRAM-open `0x80000000..0x100000000` | yes — whole MSA inside | validator RESERVED |
| FW `PIL Reserved 0x8AB00000+0xCB00000` → `0x97600000` | none, gap `0x3100000` | `MemoryMapLib.c:47` |
| FW `DXE Heap 0x97700000+0x4500000` (Conv) → `0x9BC00000` | **yes — whole MSA inside** | `MemoryMapLib.c:48`; firmware carve-out required, see Q2 |
| DT neighbours | none: adsp ends exactly `0x9A700000`, npu starts exactly `0x9A880000` | `sm7150.dtsi:304-317` |
| `mrind` | no such range | 0 hits for `mrind` in dtsi/board/overlay/sdmmagpie/MemoryMapLib — no owner by that name exists in the searched evidence |

DT runtime reserved set (mainline 21 nodes + overlay fragment@50
adds, ramoops overlay-merge deduped) has **0 internal overlaps**
(harness, pairwise). Full parsed list is in the harness log
(`DT-RESERVED` lines). Key entries with sources:

| Range | Owner node | Source |
|---|---|---|
| `0x0C3F000C+0x8` | `cmd_db_mem` | sm7150.dtsi:279-282 |
| `0x85700000+0x600000` | `hyp_mem` | sm7150.dtsi:259-262 |
| `0x86200000+0x5600000` | `removed_region` (overlay frag@52 same) | sm7150.dtsi:290-293; r07:4119-4125 |
| `0x8D000000+0x8C00000` | `pil_modem_mem` | sm7150.dtsi:376-379 |
| `0x95C00000+0x500000` | `pil_video_mem` | sm7150.dtsi:299-302 |
| `0x96100000+0x1E00000` | `pil_cdsp_mem` | sm7150.dtsi:371-374 |
| `0x97F00000+0x2800000` | `pil_adsp_mem` | sm7150.dtsi:304-307 |
| **`0x9A700000+0x180000`** | **`wlan_msa_mem`** | **sm7150.dtsi:309-312; r07 frag@58:4171** |
| `0x9A880000+0x80000` | `npu_mem` | sm7150.dtsi:314-317 |
| `0x9C000000+0x1700000` | `cont_splash_mem` | sm7150.dtsi:361-364 |
| `0x9E400000+0x2400000` | `qseecom_mem` | sm7150.dtsi:355-358 |
| `0xA1300000+0x100000` | `ramoops` (frag@50 re-add = same node) | sm7150.dtsi:346-353; r07:4054-4061 |
| `0xA1400000+0x800000` | `sec_debug_region` (frag@50 add) | r07:4063-4068 |
| `0x80001000+0x1000` | `kaslr_region` (frag@50 add) | r07:4083-4087 |
| `0xBA000000+0x6000000` | `modem_shared_mem_region` (frag@50 add) | r07:4102-4107 |

Board file note: there is no `sm7150-samsung-a715f.dts` on disk; the
A715F board file is `sm7150-samsung-a71.dts` (model/compatible
:3,25-26), includes the dtsi (:22), declares `memory@80000000`
`0x80000000+0x180000000` (:76-79) and the splash framebuffer above.

## Q2 — is the kernel-reserve range valid for Windows?

Origin (verified, not INVENTORY hearsay): `0x80000000+0x22B00000`
("Kernel") is a **stock XBL descriptor** — hakios baseline table
copied "verbatim" from `xbl.elf` into MemoryMapLib
(`docs/hardware-baseline.md:20-25,34`), and hakios `dts/a71.dts:8-14`:
"stock XBL memory map reserves 0x80000000..0xA2B00000 ("Kernel") for
the bootloader, PIL, display, FV and the UEFI stack/FD… exports
0xA2B00000 upward to XNU" (low range kept as disabled inventory).
It is a coarse container whose real content is the sub-descriptors
(PIL, DXE Heap, Display Reserved, FD…).

Decisive line, from the same firmware library the Windows FD build
uses (Mu a71Pkg copy, hash-identical to hakios-devices copy
`3f4872e5…bfde99`; `a71.dsc:68` `PcdSystemMemoryBase|0x80000000`,
`a71.dsc:123` MemoryMapLib): "The coarse "Kernel" reservation is
**dropped** so UEFI can use the DRAM below HYP"
(`MemoryMapLib.c:3-9`). Only its tail is restated, for a
hakios-bootloader reason: bootloader keeps kernel/DT/initrd at the
top of the reservation, so `Kernel High 0xA0000000+0x1400000` +
`Kernel Top 0xA1C01000+0xEFF000` are mapped `Reserv` so the tree
read doesn't fault (`MemoryMapLib.c:23-31`; baseline:88-98 — the
"XNU image placement" mechanics). Windows PE/UEFI owns DRAM through
the EFI memory map built from these descriptors, not through the
XBL "Kernel" container.

**Verdict: validator FALSE-POSITIVE** for `0x9A700000`. Both
validator inputs that hit it are coarse containers, not owners:
(a) `VAL-DRAM-OPEN` — DRAM *existence* (`0x80000000+`) misused as
reserved-for-other; every DT PIL/MSA/display carveout lives inside
it. (b) `INV-KERNEL-RESERVE` — not even a separate validator tuple
in either snapshot (only `INVENTORY.md:20` lists it; validator
subsumes it via DRAM-open); and hakios firmware explicitly drops it.

Real firmware requirement (separate from the validator verdict):
in the current traced firmware map the MSA sits inside
`{"DXE Heap", 0x97700000, 0x04500000, …, Conv}` (`MemoryMapLib.c:48`).
Windows allocates from EFI Conventional memory; an ACPI
`Memory32Fixed` window does not stop the general allocator.
**Windows-side memory map must split DXE Heap** in
`a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` `gMemoryDescriptor[]`:
`0x97700000+0x3000000 Conv` + `0x9A700000+0x180000 MEM_RES/Reserv`
+ `0x9A880000+0x1380000 Conv` (ends unchanged `0x9BC00000`), before
the QWLN/WLAN driver is enabled. FD/display/PIL descriptors stay
as-is (`MemoryMapLib.c:47,50,53`). No firmware file edited here.

## Q3 — MMIO2 0x0C250000

Still sisters-only. Harness DT search for `0x0C250000`: **0 hits** in
mainline dtsi, board dts, overlay r07, stock-base sdmmagpie.
(extra-AUDIT.md:61 already flagged it; re-verified.) It hits no
validator range and no DT reserved node, so it is not a
reserved-map conflict — it is an unverified-on-A71 window kept
verbatim from surya/a52q (`surya DSDT:29431`, `a52q DSDT:40934` in
the Silicium-ACPI clone). MMIO1 by contrast is DT-exact in both
trees: mainline `wifi@18800000` reg `0x18800000+0x800000`
(sm7150.dtsi:2306); stock icnss first reg entry identical
(sdmmagpie.dtsi:2714; its other two regs are named IOVA windows
`reg-names` :2717, not QWLN _CRS).

## Validator recipe (prose, for validator owner)

1. **Remove** the `("DRAM", 0x80000000, 0x100000000)` tuple from
   `RESERVED` — DRAM base is memory existence, not a reservation.
2. **Do not add** `0x80000000+0x22B00000` kernel reserve; it is the
   dropped XBL container (MemoryMapLib.c:4), already subsumed.
3. **Keep** FD `0x9FC00000+0x300000` and DISPLAY
   `0x9C000000+0x1800000` as hard reserved (XBL/FW superset of DT
   splash `0x1700000`; MemoryMapLib.c:50,53).
4. **Replace** the DRAM tuple with the DT-derived reserved set the
   validator already parses (reserved-memory nodes from its DTS
   inputs) ∪ {FD, DISPLAY}: a `Memory32Fixed` exactly matching a DT
   reserved node (`wlan_msa_mem`) or DT device reg (wifi membase)
   settles as DT-owned, not reserved-hit. Net effect: QWLN MSA
   passes; a bogus window inside display reserve still FAILs
   (harness seed: `0x9C001000+0x1000` → CONFLICT via VAL-DISPLAY +
   DT splash).

## Harness assertions (encoded evidence verdicts)

Parse asserts (exit 2 on failure): all inputs exist; reserved nodes
parsed mainline >0, stock-base >0, overlay frag@50 adds >0; wlan
device found in both trees; QWLN has exactly 3 Memory32Fixed;
overlay fragment@58 == mainline node; seed bogus in display reserve
classifies CONFLICT.

Evidence asserts (printed `ASSERT-EVIDENCE`, exit unaffected):
MMIO1=DT-MMIO-EXACT; MMIO2=SISTERS-ONLY with 0 DT hits;
MSA=FALSE-POSITIVE (exact DT node, coarse-only validator hits);
runtime DT set internal overlaps=0; MSA inside FW DXE Heap Conv
(carve-out requirement). All PASS in `logs/phase-qwln-harness.log`
(drifted validator hash in that log is the concurrent-edit snapshot;
range values unchanged).
