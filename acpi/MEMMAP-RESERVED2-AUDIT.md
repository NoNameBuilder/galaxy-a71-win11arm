# gMemoryDescriptor vs remaining DT reserved-memory — reserved2 audit (lane AZ)

Host-only, no device. Deliverables: `patches/a71pkg-memmap-reserved2.patch`
(REAL split, stacked after `a71pkg-memmap-reserved.patch`),
`scripts/test-memmap-reserved2.py` (stdlib), logs
`logs/phase-memmapres2-*.log`. No FD script/DSL/other patch edited;
source `/home/signalss/a71/uefi` read-only (copies only under
`tmp/phase-memmapres2/`, cleaned at lane end). Context (read-only):
`acpi/MEMMAP-RESERVED-AUDIT.md` (lane AH: 31 DT nodes, patch1 carves
IPA FW/GSI/GPU 75→78, 6 SPLIT-NEEDED left), `acpi/MEMMAP-MODEM-AUDIT.md`
(75-entry baseline method), `patches/a71pkg-memmap-reserved.patch`
(stack base), `scripts/test-memmap-reserved.py` (AH harness pattern,
extended in the new file, AH file untouched).

**Verdict: REAL patch, 6 carves.** All 6 remaining SPLIT-NEEDED nodes
are carved Reserv out of conventional DRAM. Post-patch classification
of all 31 runtime DT reserved-memory nodes: 21 RESERV-OK, 9
NO-CONV-SAFE, **0 SPLIT-NEEDED**, 1 OUTSIDE-DRAM. Descriptor count
78 → 89 (≤128). No node skipped: every node is nonzero-size and fully
inside DRAM (inside `[0x80000000, 0x1FCB00000]`).

## 1. Integration stack order

1. `patches/a71pkg-windows-acpi.patch` — verified (harness STACK-NOTE
   + patch headers) to touch only `a71.dsc`/`a71.fdf`/`AcpiTables.inf`,
   0 hits for `MemoryMapLib.c`; not applied in the harness (file
   identity unaffected).
2. `patches/a71pkg-memmap-msa.patch`.
3. `patches/a71pkg-memmap-fwregions.patch`.
4. `patches/a71pkg-memmap-reserved.patch` (patch1, IPA/GPU).
5. `patches/a71pkg-memmap-reserved2.patch` (this patch).
6. `python3 scripts/test-memmap-reserved2.py` — expect PASS.

`a71pkg-memmap-modem.patch` is comment-only and neutral anywhere in
the stack (descriptor rows byte-identical with/without it); the
harness omits it per the reserved2 stack order above, and
`logs/phase-memmapres2-patch-apply.log` proves reserved2 applies and
reverses cleanly on both the with-modem canonical stack and the
without-modem stack. `scripts/fd-build-windows.sh` does not apply
steps 2–5 yet — integrator must add them (build scripts out of
scope here).

## 2. Re-verification of the 6 nodes (DT wins over AH audit)

Values re-read live from the DT sources AH cited. **No mismatch**
between `MEMMAP-RESERVED-AUDIT.md` §5 and the live DT for any of the
6 runtime values. One stock-base conflict preserved (cdsp_sec_mem).

| Node | Runtime base+size | Source (file:line) | Overlap vs after-patch1 table |
|---|---|---|---|
| cdsp_sec_mem | `0xA4000000+0xC00000` | overlay r07 frag@64 reg `sm7150-sec-a71-eur-overlay-r07.dts:4219` (`<0x0 0xa4000000 0x0 0xc00000>`), symbol `:8303`; mainline identical `sm7150.dtsi:366-367` | full in `DRAM Above Kernel` Conv |
| tima_region | `0xB0100000+0x100000` | overlay frag@50 node `:4095`, reg `:4098` | full in `DRAM Above Kernel` Conv |
| rkp_region | `0xB0200000+0x200000` | overlay frag@50 node `:4089`, reg `:4091` | full in `DRAM Above Kernel` Conv |
| modem_shared_mem_region | `0xBA000000+0x6000000` | overlay frag@50 node `:4102`, reg `:4105`; memshare client `<0x67>` frag@65 `:4255`, `qcom,allocate-boot-time` `:4259` | full in `DRAM Above Kernel` Conv |
| camera_mem_region | `0xC2000000+0x25800000` | overlay frag@97 node `:5621`, reg `:5622`; ION RBIN heap `memory-region=<0x7a>` frag@98 `:5638` | full in `DRAM Above Kernel` Conv |
| sec_debug_rdx_bootdev | `0x100000000+0x5900000` | overlay frag@50 node `:4077` (`no-ship` `:4078`), reg `:4079` (`<0x1 0x0 0x0 0x5900000>`) | full in `DRAM Above Payload` Conv |

Stock conflict (flagged, DT runtime wins, unchanged from AH):
cdsp_sec_mem stock base `sdmmagpie.dtsi:592-595` is
`0x9F800000+0x1E00000` (NO-CONV-SAFE over FV/FD descriptors under the
final table); runtime overlay (and mainline copy) govern, and the
carve uses the runtime value. The other 5 nodes exist only as
overlay additions (absent from `sm7150.dtsi`, `sm7150-samsung-a71.dts`
and `sdmmagpie.dtsi` — re-verified by grep, 0 hits each). No node is
zero-size or outside DRAM, so no skip applies.

Overlap expectation corrected: AH §6 expected splits of `DRAM Above
Kernel`/`DRAM Above Payload`; none of the 6 intersects `DXE Heap
Upper` (heap ends `0x9BC00000`, first node starts `0xA4000000`).

## 3. Patch (`patches/a71pkg-memmap-reserved2.patch`, real)

Stacked diff vs after-patch1 `MemoryMapLib.c`; touches only the
`DRAM Above Kernel` (stock `:36`) and `DRAM Above Payload` (stock
`:43`) lines, MEM_RES/Reserv style exactly as patch1/Payload.
Partition arithmetic exact, range ends unchanged:

`DRAM Above Kernel` `0xA2B00000+0x4D500000 ..0xF0000000`, 1→10 segs (+9):

| Segment | Range | Type |
|---|---|---|
| DRAM Above Kernel | `0xA2B00000+0x1500000` | Conv |
| CDSP SEC | `0xA4000000+0xC00000` | Reserv (cdsp_sec_mem) |
| DRAM Above Kernel | `0xA4C00000+0xB500000` | Conv |
| TIMA Region | `0xB0100000+0x100000` | Reserv (tima_region) |
| RKP Region | `0xB0200000+0x200000` | Reserv (rkp_region; contiguous with TIMA, no Conv gap) |
| DRAM Above Kernel | `0xB0400000+0x9C00000` | Conv |
| Modem Shared | `0xBA000000+0x6000000` | Reserv (modem_shared_mem_region) |
| DRAM Above Kernel | `0xC0000000+0x2000000` | Conv |
| Camera Mem | `0xC2000000+0x25800000` | Reserv (camera_mem_region) |
| DRAM Above Kernel | `0xE7800000+0x8800000` | Conv |

Sum `0x1500000+0xC00000+0xB500000+0x100000+0x200000+0x9C00000
+0x6000000+0x2000000+0x25800000+0x8800000 = 0x4D500000`.

`DRAM Above Payload` `0xF4000000+0x108B00000 ..0x1FCB00000`, 1→3 segs (+2):

| Segment | Range | Type |
|---|---|---|
| DRAM Above Payload | `0xF4000000+0xC000000` | Conv |
| SEC DEBUG RDX | `0x100000000+0x5900000` | Reserv (sec_debug_rdx_bootdev) |
| DRAM Above Payload | `0x105900000+0xF7200000` | Conv |

Sum `0xC000000+0x5900000+0xF7200000 = 0x108B00000`. `Payload`
`0xF0000000+0x4000000` between them untouched. Total carved out of
Conv: `0x32000000` bytes. Count 78 → 89 ≤ 128 (`MemoryMapLib.h:11`).
Stack apply + reverse dry-run + revert + re-apply:
`logs/phase-memmapres2-patch-apply.log`.

## 4. Classification before/after (31 runtime nodes, harness-parsed)

| Class | After patch1 (pre) | After reserved2 (post) |
|---|---|---|
| RESERV-OK | 15 | **21** |
| NO-CONV-SAFE | 9 | 9 |
| SPLIT-NEEDED | 6 | **0** |
| OUTSIDE-DRAM | 1 (cmd_db_mem) | 1 |

The 6 movers are exactly the §2 nodes: full-Conv pre
(`pre_conv == size`), full-Reserv post (`conv=0, reserv=size`).
All other 25 nodes unchanged (harness NODE lines,
`logs/phase-memmapres2-harness.log`). DESCRIPTOR-ONLY Reserv entries
unchanged: `Kernel Top`, `Payload` (the 6 new Reserv segments are
all DT-covered). Heap 8-segment partition intact (5 FW segments:
PIL CDSP Heap Tail/PIL ADSP/WLAN MSA/PIL NPU/DXE Heap Upper, plus
patch1 PIL IPA FW/PIL IPA GSI/PIL GPU carves).

## 5. Security-region boundary (rkp/tima/sec_debug, also cdsp_sec)

The Reserv carve for `rkp_region`, `tima_region`,
`sec_debug_rdx_bootdev` (and `cdsp_sec_mem`) is **allocator
protection only**: it stops the DXE Conventional allocator from
handing those bytes to Windows. It is not a TZ configuration change
— no SMC, no TZ memory-permission/`mprotect` programming, no
TrustZone carveout setup, no ownership claim by UEFI beyond the
descriptor `MEM_RES`/`Reserv`/`WRITE_BACK_XN` attributes copied
from the Payload pattern. Whether TZ actually owns/uses those
ranges at boot, and whether Windows drivers may ever map them, is
the TZ/subsystem lanes' question (AH §6 ranked them MEDIUM-LOW/LOW
for exactly this reason); this patch only removes the allocator
collision. Cache-attribute suitability likewise follows the
msa/fwregions/reserved precedent and is not re-litigated here.

## 6. Harness (`scripts/test-memmap-reserved2.py`, stdlib)

Rebuilds pre stack (msa→fwregions→reserved, 78) and post stack
(+reserved2, 89) under `tmp/phase-memmapres2/harness-stack-{pre,post}/`,
parses all descriptors + the same 4 DT sources (+3 included evidence
files) as the AH harness, prints the sorted 89-row table
(`logs/phase-memmapres2-descriptors.log`) and per-node classification.
17 asserts: counts (78→89, ≤128), known-MMIO-overlap set exact, DRAM
no-overlap, heap 8-seg partition (5 FW + patch1 carves), Above Kernel
10-seg + Above Payload 3-seg + Payload partitions exact, known-good
MSA/ADSP/CDSP/NPU/modem Reserv pre+post, patch1 IPA/GPU carves intact,
targeted2 six full-Conv→full-Reserv, boot-critical Conv offenders = 0,
**SPLIT-NEEDED post = 0 (all nodes)**, runtime node count 31, class
counts {21/9/0/1}, descriptor-only {Kernel Top, Payload} exact,
7 excluded pools, BC refs verified, fingerprint no-node.

Results: main **PASS** exit 0 (17 asserts) —
`logs/phase-memmapres2-harness.log`. Seed **FAIL** exit 1 (3 asserts:
targeted2, split-zero, class-counts) — `logs/phase-memmapres2-seed.log`.
Seed: modem_shared_mem_region runtime base +0x1000 in the DT parse
copy → SPLIT-NEEDED reappears (Conv 0x1000 tail spill into the
following `DRAM Above Kernel` Conv segment, Reserv 0x5FFF000).

## 7. Open items (preserved)

- Stock-base vs runtime conflicts (AH §9): if a boot path ever uses
  pre-overlay DTB values, classifications revert; acceptable only
  under the ABL-applies-overlay assumption. The cdsp_sec_mem stock
  variant (§2) is the one conflict touching this patch's range; its
  stock span stays over FV/FD BsData (Conv-free), unchanged.
- qseecom runtime span over FV/FD BsData (AH §5): Conv-free, flagged,
  unchanged by this patch.
- FD build integration (§1 steps 2–5) remains the integrator's task.
