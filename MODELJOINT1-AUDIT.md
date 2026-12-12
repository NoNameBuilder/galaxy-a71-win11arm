# MODELJOINT1-AUDIT — cumulative memmap joint-effect model (FD10/FD12 GCD/heap margins)

Lane MODELJOINT1. Host-only static model. NO EMULATION/QEMU ever, NO
builds/compiles. Python stdlib only (`nice -n 10`, ≤60s/run). Scratch
ONLY `tmp/phase-modeljoint1/` (removed at end, verified absent).
Original Mu tree `/home/signalss/a71/uefi` read-only (pristine
`MemoryMapLib.c` parsed live, never edited; a copy sat in scratch only
during modelling). Deliverables: this audit,
`scripts/test-modeljoint1.py`, `logs/phase-modeljoint1-*.log`.

**VERDICT: JOINT-CLEAR.** The joint effect of all memmap patches
(individually exonerated in the GCD/MMUALLOC/SECPHIT lanes) does not
break modelled GCD or heap margins at any stage FD2…FD12. Every
stage's modelled GCD candidate Length (PHIT free range, candidate 1b)
clears `MinimalMemorySizeNeeded = 0x1D2000` by ≥ `0x794000`. Worst
stage: FD10 and FD12 (identical descriptor lists), Length `0x966000`,
margin `0x794000`. No `JOINT-VIOLATION-FOUND` stage exists in the
model. No blocking DATA-GAP: every stage below has an exact stated
source (patch replay on the pristine file and/or audit-quoted
descriptor dumps, cross-checked against landed-build parse counts).

Residual context carried: `acpi/HANGSYNTH221-AUDIT.md` §4 ranked
"Joint memmap interaction outside modelled margins" residual #4
("no v156 row adds margin evidence"). This lane supplies the margin
evidence for the modelled side only; it does not close the
unmodelled-photo residual (see Limits).

## Anchors verified live this lane

| Anchor | Live value | Source |
|---|---|---|
| `MinimalMemorySizeNeeded` | `0x1D2000` exact (`0x10000` + RtData 300p×0x1000 + RtCode 150p×0x1000 = `0x10000+0x1C2000`) | `acpi/GCD-AUDIT.md` §Minimal; harness cross-check below |
| Pristine file | 71 descriptors parsed from live `a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`, sha256 `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` | `HAKIOSDIFF-AUDIT.md` pin; parsed == `scripts/test-secphit.py` PRISTINE == `scripts/test-mmualoc.py` EMBEDDED_PRISTINE |
| Pristine DXE Heap (`MemoryMapLib.c:48`) | `{"DXE Heap", 0x97700000, 0x04500000, …, Conv, …}` | `HAKIOSDIFF-AUDIT.md` R08/R18 |
| Descriptor cap | `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128` (`MemoryMapLib.h:11`) | live header read |
| FD10 GCD model | PHIT free / Length `0x966000`, margin `0x794000` | `acpi/GCD-AUDIT.md` + `scripts/test-gcd.py` live rerun this lane (PASS, `logs/phase-modeljoint1-gcdanchor.log`) |
| FD10 MMU tables | 47 pages top-down `0x2F000` + 47×48 B HOBs `0x8D0` = `0x2F8D0` total PHIT shrink, range `[0x9BBD1000,0x9BC00000)` | `acpi/MMUALLOC-AUDIT.md` §2–§3 |
| Pristine MMU tables | 41 pages, term `0x297B0` (`0x29000+0x7B0`), range `[0x9BBD7000,0x9BC00000)` | `acpi/MMUALLOC-AUDIT.md` §3 |

Two FD10 Length models exist in prior lanes and are not conflated
here. Primary (used for every stage): GCD SizeOfImage model —
FVMAIN dst `0x8AE000` + LZMA scratch `0x10000` + DxeCore SizeOfImage
`0x94000` + MMU pages×`0x1000` top-down; low-end `56 + (res+alloc)×48
+ 504 + mmu×48 + 3×48`. Cross-check (FD10/FD12 only): SECPHIT
file-pages model (FVMAIN `0x8AD000` + DxeCore `0x35000`) gives
excl-MMU PHIT free `0x9F59F0` (≈ anchor `0x9F5000`), incl-MUU
`0x9C6120`, margin `0x7E6120` vs superseded Minimal `0x1E0000` —
same PASS direction, larger margin. The GCD model is the
conservative one and is primary.

## Method and per-stage sources (exact)

Descriptor lists are reconstructed by descriptor-level replay of the
patch bodies in `patches/a71pkg-memmap-{msa,fwregions,modem,reserved,
reserved2}.patch` + `patches/memmap-heap-fix.patch` (+ comment-only
`memmap-heap2-fix.patch`) applied to the parsed pristine list, in FD
order. Replay equivalence is proven at two points: pristine replay
input == both embedded pristine tables, and canonical full-stack
replay == `scripts/test-secphit.py` FD10 embedded 89-list exactly
(7-field tuple equality). Re-anchored variant patches (R08
fwregions-minus-msa, R09 reserved-minus-fwregions, R11 heap-fix
rename-semantic) were scratch-only in their build lanes and deleted;
their descriptor lines are quoted verbatim in the audits cited below
and those quotes are the replay input — nothing is inferred beyond
the one partition-derived size noted for R08.

| Stage | Source (exact) | Cross-check token |
|---|---|---|
| pristine | live parse of pristine `MemoryMapLib.c` (sha above) | 71 descriptors; == secphit PRISTINE == mmualoc EMBEDDED_PRISTINE |
| FD2 | `FD2-REPORT.md` stack steps 1–8: windows-acpi + moorea-fixed patches and AML copies only; no memmap patch in stack (memmap MSA split listed as deferred lane X, line 120) | descriptor list == pristine (71) |
| memmaprev | `MEMMAPFD-AUDIT.md`: R08/R09/R11 omitted, `memmap-reserved2` kept (+11), heap-fix/heap2 literal rc1 (not applied) → pristine + reserved2 replay | audit FD parse 82, pristine heap `0x97700000+0x04500000`, WLAN 0 |
| r08rev | `R08FD2-AUDIT.md` depprobe: fwregions-minus-msa rc0 (71→74), reserved-minus-msa rc0 (→77), reserved2 rc0 (→88), heap-fix literal rc0; quoted `PIL ADSP 0x97F00000+0x02980000`, tail `DXE Heap 0x9A917000+0x012E9000` | audit counts 88/88 both methods; GAP-fill: PIL NPU size `0x80000` derived by exact partition (gap `0x9A880000..0x9A900000` between quoted ADSP end and reserved anchor), presence quoted in audit |
| r09rev | `R09FD4-AUDIT.md` + `R09SPEC-AUDIT.md` §1 quoted reanchored descriptors: `PIL IPA FW 0x9A880000+0x00010000`, `PIL IPA GSI 0x9A890000+0x00005000`, `PIL GPU 0x9A895000+0x00002000`, `DXE Heap Upper 0x9A897000+0x012F9000`; msa + reserved2 kept, modem no-op, heap-fix neutralized (head exact-name stays) | audit counts 87/87 both methods; head `DXE Heap 0x97700000+0x03000000` |
| r11rev | `R11FD2-AUDIT.md`: 206/207/209 literal (msa+fwregions+reserved2), heap-fix rename-semantic (tail `DXE Heap Upper 0x9A900000+0x01300000` → `DXE Heap`, same addr/len) | audit count 86; parsed `DXE Heap 0x9A900000+0x01300000`, WLAN present, IPA absent |
| FD10 | `FD10-REPORT.md` (count 89 unchanged, heap-fix step 9b rename) + canonical replay | replay == secphit FD10 89-list exactly; GCD anchor Length `0x966000` reproduced |
| FD12 | `FD12BUILD-AUDIT.md` (full stack incl. 207 fwregions APPLY, heap-fix literal, heap2 literal; descriptor count 89 both methods; parsed `DXE Heap 0x9A917000+0x012E9000` Conv) | same replay list as FD10 (89) |

MMU page counts per stage are not interpolated: `simulate()` from
`scripts/test-mmualoc.py` (faithful mirror of
`UpdateRegionMappingRecursive`, 40-bit PA, regions fed sorted by
address, tables allocated top-down from the stage's segment top) is
run on each reconstructed list. It reproduces the landed counts
exactly where independently measured (pristine 41, FD10/FD12 47).

Segment definition: the first exact-name `DXE Heap` descriptor
(SEC `LocateMemoryRegionByName("DXE Heap")` first match), whose top
is `EfiMemoryTop/EfiFreeMemoryTop`. GCD Length = candidate 1b
(`Gcd.c` PHIT free range): `align_down(seg_top − top_alloc) −
align_up(seg_base + low)`, page-aligned. Candidate 1a is 0 at every
stage (segment top == resource top by construction, GCD-AUDIT
logic proof carried).

## Stage table (modelled, GCD primary model)

| Stage | Count (cap128 margin) | res/alloc HOBs | DXE Heap segment (first exact) | MMU pages → term | low-end | top-down | GCD Length 1b | Margin vs `0x1D2000` |
|---|---|---|---|---|---|---|---|---|
| pristine | 71 (57) | 69/14 | `0x97700000+0x04500000` | 41 → `0x297B0` | `0x1A00` | `0x97B000` | `0x3B83000` | `0x39B1000` |
| FD2 | 71 (57) | 69/14 | `0x97700000+0x04500000` | 41 → `0x297B0` | `0x1A00` | `0x97B000` | `0x3B83000` | `0x39B1000` |
| memmaprev | 82 (46) | 80/19 | `0x97700000+0x04500000` | 44 → `0x2C840` | `0x1D90` | `0x97E000` | `0x3B80000` | `0x39AE000` |
| r08rev | 88 (40) | 86/19 | `0x9A917000+0x012E9000` | 46 → `0x2E8A0` | `0x1F10` | `0x980000` | `0x967000` | `0x795000` |
| r09rev | 87 (41) | 85/20 | `0x97700000+0x03000000` | 46 → `0x2E8A0` | `0x1F10` | `0x980000` | `0x267E000` | `0x24AC000` |
| r11rev | 86 (42) | 84/19 | `0x9A900000+0x01300000` | 47 → `0x2F8D0` | `0x1EE0` | `0x981000` | `0x97D000` | `0x7AB000` |
| FD10 | 89 (39) | 87/19 | `0x9A917000+0x012E9000` | 47 → `0x2F8D0` | `0x1F70` | `0x981000` | `0x966000` | `0x794000` |
| FD12 | 89 (39) | 87/19 | `0x9A917000+0x012E9000` | 47 → `0x2F8D0` | `0x1F70` | `0x981000` | `0x966000` | `0x794000` |

Conv heap segment(s) per stage (all `Conv` descriptors; segment =
first exact `DXE Heap` above):

- pristine/FD2 (6): `DRAM Above Kernel 0xA2B00000+0x04D500000`,
  `DRAM Above Payload 0xF4000000+0x0108B00000`,
  `DXE Heap 0x97700000+0x04500000`, `AOP_SS_MSG_RAM 0x0C300000+0x100000`,
  `IMEM Base 0x14680000+0x2B000`, `IMEM Cookie Base 0x146AA000+0x1000`.
- memmaprev/r08rev/r11rev/FD10/FD12 (11): the two DRAM ranges split
  by reserved2 into 5+2 Conv pieces at unchanged ends
  (`DRAM Above Kernel 0xA2B00000+0x01500000`, `…0xA4C00000+0x0B500000`,
  `…0xB0400000+0x09C00000`, `…0xC0000000+0x02000000`,
  `…0xE7800000+0x08800000`; `DRAM Above Payload 0xF4000000+0x0C000000`,
  `…0x105900000+0x0F7200000`), the DXE Heap segment, and the same 3
  low Conv descriptors. r09rev (12) additionally keeps
  `DXE Heap Upper 0x9A897000+0x012F9000` Conv beside head
  `DXE Heap 0x97700000+0x03000000`.

DXE Heap segment residual after the stage MMU term
(segment_len − (mmu_pages×`0x1000` + mmu_pages×48)):

| Stage | Segment len | MMU term | Residual |
|---|---|---|---|
| pristine / FD2 | `0x04500000` | `0x297B0` | `0x44D6850` |
| memmaprev | `0x04500000` | `0x2C840` | `0x44D37C0` |
| r08rev | `0x012E9000` | `0x2E8A0` | `0x12BA760` |
| r09rev | `0x03000000` | `0x2E8A0` | `0x2FD1760` |
| r11rev | `0x01300000` | `0x2F8D0` | `0x12D0730` |
| FD10 / FD12 | `0x012E9000` | `0x2F8D0` | `0x12B9730` |

Residual stays positive at every stage; the MMU term is ≈1% of
even the smallest segment (`0x2F8D0 / 0x12E9000`).

## Joint decomposition (pristine → FD10/FD12)

Length Δ = `0x966000 − 0x3B83000 = −0x321D000`, composed of:

- segment carve (intended reserves): `0x04500000 → 0x012E9000`,
  Δ `−0x3217000` (MSA `0x180000` + fwregions `0x800000+0x2800000+
  0x80000` + reserved IPA/GPU `0x17000`, all inside the pristine
  heap range at unchanged heap ends);
- MMU growth: 41→47 pages, top term Δ `+0x6000`, low-end HOB term
  Δ `+0x120` (6×48), total MMU term `0x297B0 → 0x2F8D0` (Δ `0x6120`);
- descriptor HOB low-end growth: (res+alloc) 83→106, Δ `+0x450`;
- page-alignment rounding: remainder `+0x570` (align_up/down).

Interaction (superadditive) component: MMU pages are a joint
function of the whole list (memmaprev reserved2-only already
41→44; msa+fwregions without reserved reach 47 at r11rev; reserved
then adds 0 net pages at FD10). Even attributing the entire MMU
growth (+6 pages, `0x6120` total) plus all HOB growth (`0x450`) to
interaction, the joint penalty beyond the intended segment carve
is `0x6570` — three orders of magnitude below the worst remaining
margin `0x794000`. Individual-exoneration failure would require an
interaction term > `0x794000` (≈ 2000 extra MMU pages or ≈ 170k
extra HOBs); the modelled interaction is `0x6570`.

Descriptor-count headroom vs cap 128: worst stage 89, margin 39
descriptors (cap `128`, `MemoryMapLib.h:11`). HOB-list growth is
already inside the low-end term above; no stage approaches a list
overflow against the segment.

## Overlap checks (all stages)

Descriptor-vs-descriptor (sorted-by-base pairwise, every stage):
the overlap set is **identical at all 8 stages** — exactly 4
pre-existing pristine pairs, none introduced or widened by any
memmap patch, all in low device (`AddDev`/`NoHob`) space, none in
DRAM heap/FD regions:

| Pair | Overlap bytes | Hob types |
|---|---|---|
| `GPU_CC` (0x5090000+0x10000) ∩ `GPU_CPR` (0x509A000) | `0x4000` | AddDev/AddDev |
| `MDSS` (0xAE00000+0x134000) ∩ `DISP_CC` (0xAF00000) | `0x20000` | AddDev/AddDev |
| `IMEM Base` (0x14680000+0x2B000) ∩ `IMEM Cookie Base` (0x146AA000) | `0x1000` | NoHob/AddDev |
| `QTIMER` (0x17C00000+0x110000) ∩ `APSS_WDT_TMR1` (0x17C10000) | `0x1000` | AddDev/AddDev |

Descriptor-vs-FD region `[0x9FC00000, 0x9FC00000+0x300000)`: at
every stage the sole intersecting descriptor is `UEFI FD`
(`0x9FC00000+0x300000`) itself — the intended self-descriptor.
Descriptor-vs-XBL/fixed regions (`FV Region 0x9F800000+0x200000`,
`ABOOT FV 0x9FA00000+0x200000`, `SEC Heap 0x9FF00000+0x8C000`,
`CPU Vectors`, `MMU PageTables 0x9FF8D000+0x3000`, `UEFI Stack`,
stock-XBL enumerated map per `INVENTORY.md`): no overlap with any
other descriptor at any stage; these descriptors are untouched by
every memmap patch (patch bodies touch only the DXE Heap range and
the two DRAM Above ranges). MMU runtime tables vs descriptors: at
every stage, no non-segment descriptor intersects the modelled
MMU table range (e.g. FD10 `[0x9BBD1000,0x9BC00000)`); the
`MMU PageTables` descriptor itself sits at `0x9FF8D000`, gap
`0x438D000` from the segment top (MMUALLOC §3 carried).

Alignment: every descriptor base/size at every stage is
page-aligned (`% 0x1000 == 0`), none zero/sub-page — no Length
alignment-assert input is created jointly (GCD §E carried).
Descriptor tops: max top `0x1FCB00000` at every stage
(`DRAM Above Payload` end, unchanged ends), above nominal DRAM
`0x80000000–0x13A000000` by design (stock map), unchanged jointly.

## Verdict

**JOINT-CLEAR.** Per hypothesis (joint memmap effect breaks
GCD/heap margins at FD10/FD12): no stage violates. Worst modelled
margin `0x794000` (FD10/FD12, Length `0x966000` vs Minimal
`0x1D2000`); worst segment residual after MMU term `0x12B9730`
(FD10/FD12); worst cap margin 39 descriptors. Joint interaction
penalty beyond intended carves modelled at `0x6570`. This closes
the modelled side of HANGSYNTH221 residual #4 ("Joint memmap
interaction outside modelled margins"); the unmodelled side
(photo text, EL3, corruption residuals ranked above it there) is
untouched by this lane and remains live.

## Limits / gaps (stated, none blocking)

1. GCD top-down constants `FVMAIN 0x8AE000` and DxeCore
   `SizeOfImage 0x94000` are measured on FD10 (GCD-AUDIT) and
   assumed stage-invariant here. All stage FDs are 3145728 B with
   the same layout; observed FVMAIN-used variation between builds
   is ≤ ~`0x5000` (FD2-REPORT v1/v2 Δ20864 B) — two orders below
   the worst margin. A per-stage FVMAIN/DxeCore measurement is a
   DATA-GAP only for exact Length to the page, not for the verdict.
2. Pool HOBs and conditional Guid HOBs are excluded (symbolic in
   MMUALLOC/GCD lanes); they shrink Length from the low end by an
   unmeasured small amount. Firing the size assert would need
   > `0x794000` of such growth at FD10 — not modelled-plausible.
3. MMU sim assumes 40-bit PA (MMUALLOC sensitivity: 47–48 FD10
   pages at 36–48 bit). +1 page at FD10 costs `0x1030` of margin.
4. r08rev PIL NPU size `0x80000` is partition-derived (quoted
   presence + quoted neighbours), not a verbatim quote. r08/r09
   reanchored patch files were deleted in their build lanes;
   replay uses audit-quoted descriptor lines. If either quote
   were wrong, that stage's count/Length would move by ≤ a few
   pages — r08rev margin `0x795000` and r09rev `0x24AC000` absorb
   this; FD10/FD12 (worst stages) use only landed patch files.
5. Model ≠ device: no photographed Length/BaseAddress exists
   (`acpi/GCD-AUDIT.md` checklist). A device Length < `0x1D2000`
   would falsify the model inputs (unmodelled SEC consumer),
   not this arithmetic.

## Harness

`scripts/test-modeljoint1.py` (stdlib only): parses live pristine
`MemoryMapLib.c` (sha pin `3f4872…`), replays all stage descriptor
lists from patch/audit-quoted lines, cross-checks canonical replay
== secphit FD10 list, runs the MMUALLOC `simulate()` mirror per
stage, recomputes GCD Length/margins/residuals/cap/overlaps from
the lists, and asserts this audit's verdict token `JOINT-CLEAR`
plus key numbers (`0x966000`, `0x794000`, `0x3B83000`, `0x39B1000`,
`0x1D2000`, `0x2F8D0`, `0x297B0`, counts 71/82/86/87/88/89).
Seed: `--seed` copies this audit to
`tmp/phase-modeljoint1/seed-audit.md`, flips `JOINT-CLEAR` →
`JOINT-UNCLEAR`, verifies the copy → FAIL rc1, production audit
untouched, seed copy self-cleans.
