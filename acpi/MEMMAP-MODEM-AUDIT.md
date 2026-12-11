# Modem below-heap region in gMemoryDescriptor — NEGATIVE (already Reserv) — audit (lane AE)

Host-only, no device. Deliverables: `patches/a71pkg-memmap-modem.patch`
(header-comment-only NEGATIVE, stacked after `patches/a71pkg-memmap-fwregions.patch`),
`scripts/test-memmap-modem.py` (stdlib), logs `logs/phase-memmapmodem-*.log`.
No FD script/DSL/other patch edited; source `/home/signalss/a71/uefi` read-only
(copies only under `tmp/phase-memmapmodem/`, cleaned at lane end).
Context: `acpi/MEMMAP-FW-AUDIT.md` (modem segment pending), `acpi/PIL-AUDIT.md`
(winner modem `0x8D000000+0x8C00000` stock r07 `pil_modem_mem`; loser
`0x8B000000+0x8400000` base-map), `acpi/MEMMAP-AUDIT.md` (mechanism).

**Verdict: NEGATIVE.** Modem winner sits entirely inside stock
`PIL Reserved 0x8AB00000+0x0CB00000` (Reserv/MEM_RES, `..0x97600000`).
No Conv segment covers it; Windows/DXE allocator cannot hand it out.
No split needed. Patch adds a 6-line comment above that entry only;
descriptor rows byte-identical pre/post (75 = 75, diff-empty proof in
`logs/phase-memmapmodem-patch-apply.log`).

## 1. Mechanism (file:line)

| Fact | Evidence |
|---|---|
| Table | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:18` `gMemoryDescriptor[]` (stock), returned `:115-123` `GetMemoryMap()` |
| Modem-containing entry (stock) | `:47` `{"PIL Reserved", 0x8AB00000, 0x0CB00000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN}` (ends `0x97600000`) |
| Heap below-boundary neighbour | `:48` stock `DXE Heap 0x97700000+0x04500000` Conv (split by msa+fwregions into 5 segments) |
| Unlisted = no HOB | `:8-15` comment: mapped only what is listed; `0x88F00000..0x8AB00000` hole deliberately unlisted, stays out of DXE |
| Modem/MBA-named entries | **none** — grep `MBA\|MPSS\|modem` over stock file: 0 hits. No modem witness segment exists; `PIL Reserved` container is the only cover |
| Count limit | `MemoryMapLib.h:11` max 128 (MEMMAP-AUDIT.md:17) |

Line numbers below: pre-modem table = after msa+fwregions (PIL Reserved
still :47); post-modem = +6 comment lines at/after :47 (PIL Reserved :53).
Content rows identical.

## 2. What covers the modem range (pre = post)

Modem winner `0x8D000000+0x08C00000 .. 0x95C00000` (PIL-AUDIT.md winner:
r07 frag@54 `sm7150-sec-a71-eur-overlay-r07.dts:4135-4141`, mainline
`sm7150.dtsi:376-379`, hakios `uefipil.cfg:81-82`):

| Covering descriptor | Range | Type | Modem overlap |
|---|---|---|---|
| `PIL Reserved` (:47 pre / :53 post) | `0x8AB00000+0x0CB00000 ..0x97600000` | Reserv/MEM_RES AddMem UNCACHEABLE | full `0x08C00000`, Conv overlap 0 |

Not a big Conv segment; not split. One stock Reserv container.

### Neighbours in sorted table (harness-parsed)

| Relation | Entry / hole | Range |
|---|---|---|
| Immediately below containing segment | `Removed Region (QTEE/TZApps)` :46 | `0x86200000+0x02D00000 ..0x88F00000` |
| Hole (unlisted, no HOB) | — | `0x88F00000..0x8AB00000` (deliberate, :11-15) |
| Modem head margin inside PIL Reserved | `PIL Reserved` start `0x8AB00000` → modem `0x8D000000` | `0x02500000` of container below modem |
| Modem tail margin inside PIL Reserved | modem end `0x95C00000` → container end `0x97600000` | `0x01A00000` (video/CDSP winner-map areas, all Reserv) |
| Immediately above containing segment | hole `0x97600000..0x97700000`, then `PIL CDSP Heap Tail` (heap seg 1) | `0x97700000+0x00800000` Reserv |

Below-heap DRAM coverage `0x80000000..0x97700000`, gaps exactly
(harness `dram-to-heap-gaps-exact`): `0x80000000..0x85F20000`,
`0x85F40000..0x86000000`, `0x88F00000..0x8AB00000`,
`0x97600000..0x97700000`. Unlisted ⇒ no mapping/HOB ⇒ out of DXE.

### Loser base-map variant

`0x8B000000+0x08400000 ..0x93400000` (`sdmmagpie.dtsi:532-536`,
PIL-AUDIT.md loser) ⊂ `PIL Reserved` (`0x8AB00000..0x97600000`):
Reserv-covered, Conv 0 (harness `LOSERROW`). In the A71 table this is
fine/correct — the container is the stock XBL PIL reservation and both
variants stay out of the allocator. Loser risk is bootloader/DTB variant
selection (which region TZ/PIL expects), not allocator overlap; no
descriptor change can or should encode both variants.

Heap-side check (AB): modem ends `0x95C00000`, heap starts `0x97700000` —
zero heap intersection, so AB's "pending segment update" is settled:
no segment update needed under either modem variant.

## 3. Patch (negative)

`patches/a71pkg-memmap-modem.patch`: 6 comment lines inserted above
`PIL Reserved` in after-fwregions `MemoryMapLib.c`, stating modem +
loser already inside the container (proof here). No descriptor added,
removed, or resized; count 75 → 75. Stack-apply + reverse-dry-run +
pre/post descriptor diff: `logs/phase-memmapmodem-patch-apply.log`.

A real split (`PIL Reserved` → below `0x2500000` / modem `0x8C00000` /
above `0x1A00000`, all Reserv) would be semantically identical and was
rejected: fragmentation without allocation change (YAGNI).

## 4. Full descriptor tables (sorted by base; pre = after fwregions, post = + modem comment)

Pre-modem (75 rows):

| Name | Base | Size | End | Hob/Rsrc/MemType | Line |
|---|---|---|---|---|---|
| GCC CLK CTL | 0x00100000 | 0x00B0000 | 0x001B0000 | AddDev/MMAP_IO/MmIO | 76 |
| SECURITY CONTROL | 0x00780000 | 0x0007000 | 0x00787000 | AddDev/MMAP_IO/MmIO | 77 |
| PRNG_CFG_PRNG | 0x00790000 | 0x0010000 | 0x007A0000 | AddDev/MMAP_IO/MmIO | 78 |
| SDC1_REG | 0x007C0000 | 0x0005000 | 0x007C5000 | AddDev/MMAP_IO/MmIO | 79 |
| QUPV3_0_GSI | 0x00800000 | 0x00D0000 | 0x008D0000 | AddDev/MMAP_IO/MmIO | 80 |
| QUPV3_1_GSI | 0x00A00000 | 0x00D0000 | 0x00AD0000 | AddDev/MMAP_IO/MmIO | 81 |
| UFS UFS REGS | 0x01D80000 | 0x0020000 | 0x01DA0000 | AddDev/MMAP_IO/MmIO | 82 |
| CRYPTO0 CRYPTO | 0x01DC0000 | 0x0040000 | 0x01E00000 | AddDev/MMAP_IO/MmIO | 83 |
| TCSR_TCSR_REGS | 0x01FC0000 | 0x0030000 | 0x01FF0000 | AddDev/MMAP_IO/MmIO | 84 |
| TLMM_WEST | 0x03500000 | 0x0300000 | 0x03800000 | AddDev/MMAP_IO/MmIO | 85 |
| TLMM_NORTH | 0x03900000 | 0x0300000 | 0x03C00000 | AddDev/MMAP_IO/MmIO | 86 |
| TLMM_SOUTH | 0x03D00000 | 0x0300000 | 0x04000000 | AddDev/MMAP_IO/MmIO | 87 |
| GPU_CC | 0x05090000 | 0x0010000 | 0x050A0000 | AddDev/MMAP_IO/MmIO | 88 |
| GPU_CPR | 0x0509A000 | 0x0004000 | 0x0509E000 | AddDev/MMAP_IO/MmIO | 89 |
| PERIPH_SS | 0x08800000 | 0x0200000 | 0x08A00000 | AddDev/MMAP_IO/MmIO | 92 |
| MCCC_MCCC_MSTR | 0x090B0000 | 0x0001000 | 0x090B1000 | AddDev/MMAP_IO/MmIO | 93 |
| NPU_CC | 0x09910000 | 0x0010000 | 0x09920000 | AddDev/MMAP_IO/MmIO | 107 |
| USB30_PRIM | 0x0A600000 | 0x011B000 | 0x0A71B000 | AddDev/MMAP_IO/MmIO | 94 |
| USB_RUMI | 0x0A720000 | 0x0010000 | 0x0A730000 | AddDev/MMAP_IO/MmIO | 95 |
| VIDEO_CC | 0x0AB00000 | 0x0010000 | 0x0AB10000 | AddDev/MMAP_IO/MmIO | 106 |
| TITAN_CAM_CC | 0x0AD00000 | 0x0010000 | 0x0AD10000 | AddDev/MMAP_IO/MmIO | 108 |
| MDSS | 0x0AE00000 | 0x0134000 | 0x0AF34000 | AddDev/MMAP_IO/MmIO | 119 |
| DISP_CC | 0x0AF00000 | 0x0020000 | 0x0AF20000 | AddDev/MMAP_IO/MmIO | 109 |
| PDC_DISPLAY | 0x0B2A0000 | 0x0010000 | 0x0B2B0000 | AddDev/MMAP_IO/MmIO | 96 |
| PDC_DISP_SEQ | 0x0B4A0000 | 0x0010000 | 0x0B4B0000 | AddDev/MMAP_IO/MmIO | 97 |
| RPMH_BCM_BCM_TOP | 0x0BA00000 | 0x0200000 | 0x0BC00000 | AddDev/MMAP_IO/MmIO | 98 |
| RPMH_CPRF | 0x0C200000 | 0x000F000 | 0x0C20F000 | AddDev/MMAP_IO/MmIO | 90 |
| SLP_CNTR | 0x0C221000 | 0x0001000 | 0x0C222000 | AddDev/MMAP_IO/MmIO | 99 |
| TSENS0 | 0x0C222000 | 0x0001000 | 0x0C223000 | AddDev/MMAP_IO/MmIO | 100 |
| TSENS1 | 0x0C223000 | 0x0001000 | 0x0C224000 | AddDev/MMAP_IO/MmIO | 101 |
| TSENS0_TM | 0x0C263000 | 0x0001000 | 0x0C264000 | AddDev/MMAP_IO/MmIO | 102 |
| PSHOLD | 0x0C264000 | 0x0001000 | 0x0C265000 | AddDev/MMAP_IO/MmIO | 103 |
| TSENS1_TM | 0x0C265000 | 0x0001000 | 0x0C266000 | AddDev/MMAP_IO/MmIO | 104 |
| AOP_SS_MSG_RAM | 0x0C300000 | 0x0100000 | 0x0C400000 | NoHob/MMAP_IO/Conv | 73 |
| PMIC ARB SPMI | 0x0C400000 | 0x2800000 | 0x0EC00000 | AddDev/MMAP_IO/MmIO | 105 |
| IMEM Base | 0x14680000 | 0x002B000 | 0x146AB000 | NoHob/MMAP_IO/Conv | 74 |
| IMEM Cookie Base | 0x146AA000 | 0x0001000 | 0x146AB000 | AddDev/MMAP_IO/Conv | 75 |
| SMMU | 0x15000000 | 0x00D0000 | 0x150D0000 | AddDev/MMAP_IO/MmIO | 120 |
| APSS_GIC500_GICD | 0x17A00000 | 0x0010000 | 0x17A10000 | AddDev/MMAP_IO/MmIO | 114 |
| APSS_GIC500_GICR | 0x17A60000 | 0x0100000 | 0x17B60000 | AddDev/MMAP_IO/MmIO | 115 |
| QTIMER | 0x17C00000 | 0x0110000 | 0x17D10000 | AddDev/MMAP_IO/MmIO | 116 |
| APSS_WDT_TMR1 | 0x17C10000 | 0x0001000 | 0x17C11000 | AddDev/MMAP_IO/MmIO | 117 |
| APSS_RSC_RSCCR | 0x18200000 | 0x0030000 | 0x18230000 | AddDev/MMAP_IO/MmIO | 113 |
| SILVER_CLK_CTL | 0x18280000 | 0x0001000 | 0x18281000 | AddDev/MMAP_IO/MmIO | 110 |
| GOLD_CLK_CTL | 0x18282000 | 0x0001000 | 0x18283000 | AddDev/MMAP_IO/MmIO | 111 |
| L3_CLK_CTL | 0x18284000 | 0x0001000 | 0x18285000 | AddDev/MMAP_IO/MmIO | 112 |
| APSS_ACTPM_WRAP | 0x18300000 | 0x00B0000 | 0x183B0000 | AddDev/MMAP_IO/MmIO | 118 |
| QUPV3_SSC_GSI | 0x62600000 | 0x00D0000 | 0x626D0000 | AddDev/MMAP_IO/MmIO | 91 |
| AOP CMD DB | 0x85F20000 | 0x0020000 | 0x85F40000 | AddMem/MEM_RES/Reserv | 44 |
| SMEM | 0x86000000 | 0x0200000 | 0x86200000 | AddMem/MEM_RES/Reserv | 45 |
| Removed Region (QTEE/TZApps) | 0x86200000 | 0x2D00000 | 0x88F00000 | AddMem/MEM_RES/Reserv | 46 |
| PIL Reserved | 0x8AB00000 | 0xCB00000 | 0x97600000 | AddMem/MEM_RES/Reserv | 47 |
| PIL CDSP Heap Tail | 0x97700000 | 0x0800000 | 0x97F00000 | AddMem/MEM_RES/Reserv | 56 |
| PIL ADSP | 0x97F00000 | 0x2800000 | 0x9A700000 | AddMem/MEM_RES/Reserv | 57 |
| WLAN MSA | 0x9A700000 | 0x0180000 | 0x9A880000 | AddMem/MEM_RES/Reserv | 58 |
| PIL NPU | 0x9A880000 | 0x0080000 | 0x9A900000 | AddMem/MEM_RES/Reserv | 59 |
| DXE Heap Upper | 0x9A900000 | 0x1300000 | 0x9BC00000 | AddMem/SYS_MEM/Conv | 60 |
| Sched Heap | 0x9BC00000 | 0x0400000 | 0x9C000000 | AddMem/SYS_MEM/BsData | 61 |
| Display Reserved | 0x9C000000 | 0x1800000 | 0x9D800000 | AddMem/MEM_RES/Reserv | 62 |
| FV Region | 0x9F800000 | 0x0200000 | 0x9FA00000 | AddMem/SYS_MEM/BsData | 63 |
| ABOOT FV | 0x9FA00000 | 0x0200000 | 0x9FC00000 | AddMem/SYS_MEM/Reserv | 64 |
| UEFI FD | 0x9FC00000 | 0x0300000 | 0x9FF00000 | AddMem/SYS_MEM/BsData | 65 |
| SEC Heap | 0x9FF00000 | 0x008C000 | 0x9FF8C000 | AddMem/SYS_MEM/BsData | 66 |
| CPU Vectors | 0x9FF8C000 | 0x0001000 | 0x9FF8D000 | AddMem/SYS_MEM/BsData | 67 |
| MMU PageTables | 0x9FF8D000 | 0x0003000 | 0x9FF90000 | AddMem/SYS_MEM/BsData | 68 |
| UEFI Stack | 0x9FF90000 | 0x0040000 | 0x9FFD0000 | AddMem/SYS_MEM/BsData | 69 |
| DBI Dump | 0x9FFD0000 | 0x0027000 | 0x9FFF7000 | AddMem/SYS_MEM/RtData | 70 |
| Log Buffer | 0x9FFF7000 | 0x0008000 | 0x9FFFF000 | AddMem/SYS_MEM/RtData | 71 |
| Info Blk | 0x9FFFF000 | 0x0001000 | 0xA0000000 | AddMem/SYS_MEM/RtData | 72 |
| Kernel High | 0xA0000000 | 0x1400000 | 0xA1400000 | AddMem/MEM_RES/Reserv | 30 |
| SEC DEBUG/LOG | 0xA1400000 | 0x0800000 | 0xA1C00000 | AddMem/MEM_RES/Reserv | 22 |
| Kernel Top | 0xA1C01000 | 0x0EFF000 | 0xA2B00000 | AddMem/MEM_RES/Reserv | 31 |
| DRAM Above Kernel | 0xA2B00000 | 0x4D500000 | 0xF0000000 | AddMem/SYS_MEM/Conv | 36 |
| Payload | 0xF0000000 | 0x4000000 | 0xF4000000 | AddMem/MEM_RES/Reserv | 42 |
| DRAM Above Payload | 0xF4000000 | 0x108B00000 | 0x1FCB00000 | AddMem/SYS_MEM/Conv | 43 |

Post-modem (75 rows; rows identical, lines ≥PIL Reserved shifted +6 by comment):

| Name | Base | Size | End | Hob/Rsrc/MemType | Line |
|---|---|---|---|---|---|
| GCC CLK CTL | 0x00100000 | 0x00B0000 | 0x001B0000 | AddDev/MMAP_IO/MmIO | 82 |
| SECURITY CONTROL | 0x00780000 | 0x0007000 | 0x00787000 | AddDev/MMAP_IO/MmIO | 83 |
| PRNG_CFG_PRNG | 0x00790000 | 0x0010000 | 0x007A0000 | AddDev/MMAP_IO/MmIO | 84 |
| SDC1_REG | 0x007C0000 | 0x0005000 | 0x007C5000 | AddDev/MMAP_IO/MmIO | 85 |
| QUPV3_0_GSI | 0x00800000 | 0x00D0000 | 0x008D0000 | AddDev/MMAP_IO/MmIO | 86 |
| QUPV3_1_GSI | 0x00A00000 | 0x00D0000 | 0x00AD0000 | AddDev/MMAP_IO/MmIO | 87 |
| UFS UFS REGS | 0x01D80000 | 0x0020000 | 0x01DA0000 | AddDev/MMAP_IO/MmIO | 88 |
| CRYPTO0 CRYPTO | 0x01DC0000 | 0x0040000 | 0x01E00000 | AddDev/MMAP_IO/MmIO | 89 |
| TCSR_TCSR_REGS | 0x01FC0000 | 0x0030000 | 0x01FF0000 | AddDev/MMAP_IO/MmIO | 90 |
| TLMM_WEST | 0x03500000 | 0x0300000 | 0x03800000 | AddDev/MMAP_IO/MmIO | 91 |
| TLMM_NORTH | 0x03900000 | 0x0300000 | 0x03C00000 | AddDev/MMAP_IO/MmIO | 92 |
| TLMM_SOUTH | 0x03D00000 | 0x0300000 | 0x04000000 | AddDev/MMAP_IO/MmIO | 93 |
| GPU_CC | 0x05090000 | 0x0010000 | 0x050A0000 | AddDev/MMAP_IO/MmIO | 94 |
| GPU_CPR | 0x0509A000 | 0x0004000 | 0x0509E000 | AddDev/MMAP_IO/MmIO | 95 |
| PERIPH_SS | 0x08800000 | 0x0200000 | 0x08A00000 | AddDev/MMAP_IO/MmIO | 98 |
| MCCC_MCCC_MSTR | 0x090B0000 | 0x0001000 | 0x090B1000 | AddDev/MMAP_IO/MmIO | 99 |
| NPU_CC | 0x09910000 | 0x0010000 | 0x09920000 | AddDev/MMAP_IO/MmIO | 113 |
| USB30_PRIM | 0x0A600000 | 0x011B000 | 0x0A71B000 | AddDev/MMAP_IO/MmIO | 100 |
| USB_RUMI | 0x0A720000 | 0x0010000 | 0x0A730000 | AddDev/MMAP_IO/MmIO | 101 |
| VIDEO_CC | 0x0AB00000 | 0x0010000 | 0x0AB10000 | AddDev/MMAP_IO/MmIO | 112 |
| TITAN_CAM_CC | 0x0AD00000 | 0x0010000 | 0x0AD10000 | AddDev/MMAP_IO/MmIO | 114 |
| MDSS | 0x0AE00000 | 0x0134000 | 0x0AF34000 | AddDev/MMAP_IO/MmIO | 125 |
| DISP_CC | 0x0AF00000 | 0x0020000 | 0x0AF20000 | AddDev/MMAP_IO/MmIO | 115 |
| PDC_DISPLAY | 0x0B2A0000 | 0x0010000 | 0x0B2B0000 | AddDev/MMAP_IO/MmIO | 102 |
| PDC_DISP_SEQ | 0x0B4A0000 | 0x0010000 | 0x0B4B0000 | AddDev/MMAP_IO/MmIO | 103 |
| RPMH_BCM_BCM_TOP | 0x0BA00000 | 0x0200000 | 0x0BC00000 | AddDev/MMAP_IO/MmIO | 104 |
| RPMH_CPRF | 0x0C200000 | 0x000F000 | 0x0C20F000 | AddDev/MMAP_IO/MmIO | 96 |
| SLP_CNTR | 0x0C221000 | 0x0001000 | 0x0C222000 | AddDev/MMAP_IO/MmIO | 105 |
| TSENS0 | 0x0C222000 | 0x0001000 | 0x0C223000 | AddDev/MMAP_IO/MmIO | 106 |
| TSENS1 | 0x0C223000 | 0x0001000 | 0x0C224000 | AddDev/MMAP_IO/MmIO | 107 |
| TSENS0_TM | 0x0C263000 | 0x0001000 | 0x0C264000 | AddDev/MMAP_IO/MmIO | 108 |
| PSHOLD | 0x0C264000 | 0x0001000 | 0x0C265000 | AddDev/MMAP_IO/MmIO | 109 |
| TSENS1_TM | 0x0C265000 | 0x0001000 | 0x0C266000 | AddDev/MMAP_IO/MmIO | 110 |
| AOP_SS_MSG_RAM | 0x0C300000 | 0x0100000 | 0x0C400000 | NoHob/MMAP_IO/Conv | 79 |
| PMIC ARB SPMI | 0x0C400000 | 0x2800000 | 0x0EC00000 | AddDev/MMAP_IO/MmIO | 111 |
| IMEM Base | 0x14680000 | 0x002B000 | 0x146AB000 | NoHob/MMAP_IO/Conv | 80 |
| IMEM Cookie Base | 0x146AA000 | 0x0001000 | 0x146AB000 | AddDev/MMAP_IO/Conv | 81 |
| SMMU | 0x15000000 | 0x00D0000 | 0x150D0000 | AddDev/MMAP_IO/MmIO | 126 |
| APSS_GIC500_GICD | 0x17A00000 | 0x0010000 | 0x17A10000 | AddDev/MMAP_IO/MmIO | 120 |
| APSS_GIC500_GICR | 0x17A60000 | 0x0100000 | 0x17B60000 | AddDev/MMAP_IO/MmIO | 121 |
| QTIMER | 0x17C00000 | 0x0110000 | 0x17D10000 | AddDev/MMAP_IO/MmIO | 122 |
| APSS_WDT_TMR1 | 0x17C10000 | 0x0001000 | 0x17C11000 | AddDev/MMAP_IO/MmIO | 123 |
| APSS_RSC_RSCCR | 0x18200000 | 0x0030000 | 0x18230000 | AddDev/MMAP_IO/MmIO | 119 |
| SILVER_CLK_CTL | 0x18280000 | 0x0001000 | 0x18281000 | AddDev/MMAP_IO/MmIO | 116 |
| GOLD_CLK_CTL | 0x18282000 | 0x0001000 | 0x18283000 | AddDev/MMAP_IO/MmIO | 117 |
| L3_CLK_CTL | 0x18284000 | 0x0001000 | 0x18285000 | AddDev/MMAP_IO/MmIO | 118 |
| APSS_ACTPM_WRAP | 0x18300000 | 0x00B0000 | 0x183B0000 | AddDev/MMAP_IO/MmIO | 124 |
| QUPV3_SSC_GSI | 0x62600000 | 0x00D0000 | 0x626D0000 | AddDev/MMAP_IO/MmIO | 97 |
| AOP CMD DB | 0x85F20000 | 0x0020000 | 0x85F40000 | AddMem/MEM_RES/Reserv | 44 |
| SMEM | 0x86000000 | 0x0200000 | 0x86200000 | AddMem/MEM_RES/Reserv | 45 |
| Removed Region (QTEE/TZApps) | 0x86200000 | 0x2D00000 | 0x88F00000 | AddMem/MEM_RES/Reserv | 46 |
| PIL Reserved | 0x8AB00000 | 0xCB00000 | 0x97600000 | AddMem/MEM_RES/Reserv | 53 |
| PIL CDSP Heap Tail | 0x97700000 | 0x0800000 | 0x97F00000 | AddMem/MEM_RES/Reserv | 62 |
| PIL ADSP | 0x97F00000 | 0x2800000 | 0x9A700000 | AddMem/MEM_RES/Reserv | 63 |
| WLAN MSA | 0x9A700000 | 0x0180000 | 0x9A880000 | AddMem/MEM_RES/Reserv | 64 |
| PIL NPU | 0x9A880000 | 0x0080000 | 0x9A900000 | AddMem/MEM_RES/Reserv | 65 |
| DXE Heap Upper | 0x9A900000 | 0x1300000 | 0x9BC00000 | AddMem/SYS_MEM/Conv | 66 |
| Sched Heap | 0x9BC00000 | 0x0400000 | 0x9C000000 | AddMem/SYS_MEM/BsData | 67 |
| Display Reserved | 0x9C000000 | 0x1800000 | 0x9D800000 | AddMem/MEM_RES/Reserv | 68 |
| FV Region | 0x9F800000 | 0x0200000 | 0x9FA00000 | AddMem/SYS_MEM/BsData | 69 |
| ABOOT FV | 0x9FA00000 | 0x0200000 | 0x9FC00000 | AddMem/SYS_MEM/Reserv | 70 |
| UEFI FD | 0x9FC00000 | 0x0300000 | 0x9FF00000 | AddMem/SYS_MEM/BsData | 71 |
| SEC Heap | 0x9FF00000 | 0x008C000 | 0x9FF8C000 | AddMem/SYS_MEM/BsData | 72 |
| CPU Vectors | 0x9FF8C000 | 0x0001000 | 0x9FF8D000 | AddMem/SYS_MEM/BsData | 73 |
| MMU PageTables | 0x9FF8D000 | 0x0003000 | 0x9FF90000 | AddMem/SYS_MEM/BsData | 74 |
| UEFI Stack | 0x9FF90000 | 0x0040000 | 0x9FFD0000 | AddMem/SYS_MEM/BsData | 75 |
| DBI Dump | 0x9FFD0000 | 0x0027000 | 0x9FFF7000 | AddMem/SYS_MEM/RtData | 76 |
| Log Buffer | 0x9FFF7000 | 0x0008000 | 0x9FFFF000 | AddMem/SYS_MEM/RtData | 77 |
| Info Blk | 0x9FFFF000 | 0x0001000 | 0xA0000000 | AddMem/SYS_MEM/RtData | 78 |
| Kernel High | 0xA0000000 | 0x1400000 | 0xA1400000 | AddMem/MEM_RES/Reserv | 30 |
| SEC DEBUG/LOG | 0xA1400000 | 0x0800000 | 0xA1C00000 | AddMem/MEM_RES/Reserv | 22 |
| Kernel Top | 0xA1C01000 | 0x0EFF000 | 0xA2B00000 | AddMem/MEM_RES/Reserv | 31 |
| DRAM Above Kernel | 0xA2B00000 | 0x4D500000 | 0xF0000000 | AddMem/SYS_MEM/Conv | 36 |
| Payload | 0xF0000000 | 0x4000000 | 0xF4000000 | AddMem/MEM_RES/Reserv | 42 |
| DRAM Above Payload | 0xF4000000 | 0x108B00000 | 0x1FCB00000 | AddMem/SYS_MEM/Conv | 43 |

## 5. Harness (`scripts/test-memmap-modem.py`, stdlib)

Temp stack under `tmp/phase-memmapmodem/harness-stack/`: copies stock
`MemoryMapLib.c`, applies msa → fwregions → modem via subprocess
`patch -p1` (windows-acpi verified not touching this file), parses all
`gMemoryDescriptor[]` rows, prints sorted table. Asserts (12): count 75;
DRAM entries sorted-traversal no-overlap; whole-table overlaps exactly
the 4 pre-existing stock MMIO pairs (see discrepancy note); **modem
fully Reserv-covered (hard gate)** + inside exact PIL Reserved;
loser also Reserv-covered; heap 5-segment partition intact; FD/display
descriptors unchanged + no modem overlap; PIL Reserved unchanged;
DRAM→heap gaps exact.

Results: main **PASS** exit 0 (12 asserts) — `logs/phase-memmapmodem-harness.log`.
Seed **FAIL** exit 1 (3 asserts) — `logs/phase-memmapmodem-seed.log`.

Seed adaptation (task wording vs negative finding): literal "shift modem
base +0x1000" has no target entry — absence of a modem entry is the
finding. Seed shifts the modem-containing segment (`PIL Reserved` base
`0x8AB00000→0x8AB01000`) in the tmp copy. Fails exact-descriptor,
exact-containing, and exact-gap asserts (gap widens to
`0x88F00000..0x8AB01000`, container end `0x97601000`). Modem coverage
alone still passes (modem sits `0x2500000` deep in the container) —
recorded honestly, not hidden.

### Discrepancies vs task assumptions (evidence over wording)

- "No overlaps in whole table" is false for stock: 4 pre-existing nested
  MMIO pairs (`GPU_CC×GPU_CPR 0x4000`, `MDSS×DISP_CC 0x20000`,
  `IMEM Base×Cookie 0x1000`, `QTIMER×APSS_WDT_TMR1 0x1000`), below DRAM
  base, untouched by all patches. Harness asserts overlap set equals
  exactly those; DRAM/modem/heap ranges overlap-free.
- File order is grouped (DDR then MMIO), not address-sorted. "Entries
  sorted" implemented as sorted-by-base traversal (tables §4).
- Seed target adaptation above.

## 6. Integration stack order (updated, 4 patches)

1. `patches/a71pkg-windows-acpi.patch` (current fd-build step).
2. `patches/a71pkg-memmap-msa.patch`.
3. `patches/a71pkg-memmap-fwregions.patch`.
4. `patches/a71pkg-memmap-modem.patch` — negative/comment-only; safe to
   apply or skip (no behavior change). Apply for documentation value.
5. `python3 scripts/test-memmap-modem.py` — expect PASS.
6. Rebuild Windows FD.

## 7. Variant risk / open items (preserved)

- Base-vs-r07 modem variant risk unchanged (PIL-AUDIT.md Unresolved #1):
  table Reserv-covers both, so allocator safety does not depend on the
  variant; PIL/TZ load correctness does. PGCM semantics
  (PIL-AUDIT.md Unresolved #3) likewise unaffected by this descriptor.
- `PIL Reserved` is UNCACHEABLE for the whole container (stock). Cache
  attribute suitability for modem firmware access is a PIL-lane/device
  question, not changed here (no invented attributes).
- Below-heap winner-map regions inside the same container (video
  `0x95C00000+0x500000`, CDSP below-heap portion, ADSP base variant)
  share the container's Reserv cover; no per-region descriptors exist
  or are needed for allocator safety.
- IPA/GPU Conv-tail regions (MEMMAP-FW-AUDIT.md §5) untouched, out of scope.
