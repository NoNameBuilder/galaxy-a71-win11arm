# gMemoryDescriptor vs DT reserved-memory — systematic audit (lane AH)

Host-only, no device. Deliverables: `patches/a71pkg-memmap-reserved.patch`
(REAL split, stacked after `a71pkg-memmap-modem.patch`, itself after
msa → fwregions), `scripts/test-memmap-reserved.py` (stdlib), logs
`logs/phase-memmapres-*.log`. No FD script/DSL/other patch edited;
source `/home/signalss/a71/uefi` read-only (copies only under
`tmp/phase-memmapres/`, cleaned at lane end). Context (read-only):
`acpi/MEMMAP-AUDIT.md` (mechanism, MSA split), `acpi/MEMMAP-FW-AUDIT.md`
(ADSP/CDSP/NPU splits; IPA/GPU left OPEN §5), `acpi/MEMMAP-MODEM-AUDIT.md`
(modem inside stock PIL Reserved, negative patch).

**Verdict: REAL patch, 3 boot-critical splits.** Of 31 runtime DT
reserved-memory nodes, post-patch classification is 15 RESERV-OK,
9 NO-CONV-SAFE (zero Conv bytes; remainder unlisted-gap or allocated
BsData/RtData, so the allocator cannot hand them out), 6 SPLIT-NEEDED
(all non-boot-critical, §4), 1 OUTSIDE-DRAM. Pre-patch there were 9
SPLIT-NEEDED; the patch removes exactly the 3 boot-critical ones
(IPA FW/GSI, GPU — full-Conv pre, full-Reserv post). 2 DESCRIPTOR-ONLY
Reserv entries (informational). Descriptor count 75 → 78 (≤128).

## 1. Final descriptor stack (task 1)

Stock `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
(`gMemoryDescriptor[]` :18, mechanism MEMMAP-AUDIT.md §1) with, in
order: `a71pkg-windows-acpi.patch` (verified: touches only
`a71.dsc`/`a71.fdf`/`AcpiTables.inf`, 0 hits for `MemoryMapLib.c` —
harness STACK-NOTE), `a71pkg-memmap-msa.patch`,
`a71pkg-memmap-fwregions.patch`, `a71pkg-memmap-modem.patch`
(comment-only), `a71pkg-memmap-reserved.patch`. Full sorted table
(78 rows): `logs/phase-memmapres-descriptors.log` (also in harness
log). DRAM-relevant rows post-patch:

| Segment | Range | Type |
|---|---|---|
| AOP CMD DB / SMEM / Removed Region (QTEE/TZApps) | 0x85F20000+0x20000 / 0x86000000+0x200000 / 0x86200000+0x2D00000 | Reserv/MEM_RES |
| PIL Reserved (stock container) | 0x8AB00000+0xCB00000 ..0x97600000 | Reserv/MEM_RES |
| PIL CDSP Heap Tail / PIL ADSP / WLAN MSA / PIL NPU | 0x97700000+0x800000 / 0x97F00000+0x2800000 / 0x9A700000+0x180000 / 0x9A880000+0x80000 | Reserv/MEM_RES |
| PIL IPA FW / PIL IPA GSI / PIL GPU (this patch) | 0x9A900000+0x10000 / 0x9A910000+0x5000 / 0x9A915000+0x2000 | Reserv/MEM_RES |
| DXE Heap Upper (reduced tail) | 0x9A917000+0x12E9000 ..0x9BC00000 | Conv/SYS_MEM |
| Sched Heap / Display Reserved / FV..Info Blk | 0x9BC00000..0xA0000000 | BsData/Reserv/RtData |
| Kernel High / SEC DEBUG/LOG / Kernel Top | 0xA0000000+0x1400000 / 0xA1400000+0x800000 / 0xA1C01000+0xEFF000 | Reserv/MEM_RES |
| DRAM Above Kernel / Payload / DRAM Above Payload | 0xA2B00000+0x4D500000 / 0xF0000000+0x4000000 / 0xF4000000+0x108B00000 | Conv / Reserv / Conv |

Unlisted = no HOB (stock comment `:8-15`): allocator can only hand
out AddMem **Conv** bytes. 4 pre-existing stock MMIO nested pairs
(GPU_CC×GPU_CPR, MDSS×DISP_CC, IMEM×Cookie, QTIMER×WDT) unchanged;
DRAM entries overlap-free (harness asserts both).

## 2. DT reserved-memory ground truth (task 2)

Sources parsed by the harness (hierarchy stock > mainline for base
values; runtime = stock base + ABL overlay, conflicts flagged):

- mainline `sm7150.dtsi` reserved block (21 nodes, `:254-380` as
  parsed; comment `:285-289` states values copy stock dtbo runtime
  fragments @52–@64).
- `sm7150-samsung-a71.dts` (SM-A715F): **0** reserved-memory nodes —
  inherits `sm7150.dtsi` (`#include` :22). Its
  `chosen/framebuffer@9c000000` (`:53-60`) duplicates the cont_splash
  reg; not a reserved-memory node, excluded as duplicate.
- stock `sdmmagpie.dtsi` reserved block (`:491-668`, 27 nodes).
- overlay r07 `sm7150-sec-a71-eur-overlay-r07.dts`: frag@50 (9
  additions) + frag@97 (1 addition) under the `reserved_memory`
  target (`__symbols__` :8289), frag@52–@64 reg overrides (13 nodes,
  symbols :8291-8303), frag@51 size-only override of the
  qseecom_ta pool.

Runtime merge rule (harness): overlay override > overlay addition >
stock base > mainline; nodes merged by shared label or cross-source
exact reg. **31 fixed-reg runtime nodes.** Excluded placeholders
(no `reg` = no fixed base; `shared-dma-pool` size/alloc-ranges only,
allocator-chosen — none is a fixed firmware load address): stock
`adsp_mem` pool (:598), `cdsp_mem` pool (:606), `qseecom_ta_mem`
pool (:614, frag@51 only resizes it), `sp_mem` (:622),
`secure_display_memory` (:630), `dump_mem` (:653), `linux,cma`
(:660) — 7 total. No zero-size `reg` nodes exist in the parse.

## 3. Boot-critical set (explicit, harness-verified)

A node is boot-critical iff one of its labels is the target of
`memory-region` / `qcom,wlan-msa-fixed-region` in a
remoteproc/pil/qseecom/wlan/gpu device in the DT parse (evidence
files: the 4 sources above + included stock `sdmmagpie-ion.dtsi`,
`sdmmagpie-camera.dtsi`, `sdmmagpie-gpu.dtsi`). Harness
`bc_ref_counts` machine-verifies every member:

| Node | Category | Reference evidence |
|---|---|---|
| pil_modem_mem | remoteproc | `sm7150.dtsi:2623`, `sdmmagpie.dtsi:2634` |
| pil_adsp_mem | remoteproc | `sm7150.dtsi:2370` (<&adsp_mem> alias), `sdmmagpie.dtsi:2457` |
| pil_cdsp_mem | remoteproc | `sm7150.dtsi:2516` (<&cdsp_mem>), `sdmmagpie.dtsi:2594` |
| pil_video_mem | remoteproc/venus | `sm7150.dtsi:927` (<&video_mem>), `sdmmagpie.dtsi:2699` |
| pil_camera_mem | pil | `sdmmagpie-camera.dtsi:385` (msm_cam_icp_fw) |
| pil_ipa_fw_mem | pil | `sdmmagpie.dtsi:3133` (qcom,ipa_fws, pil-tz-generic pas-id 15) |
| pil_ipa_gsi_mem | pil — **documented exception** | no direct reference in primary parse (harness asserts NONE); pil_-prefixed IPA GSI region grouped with pil_ipa_fw_mem in MEMMAP-FW-AUDIT.md §5 "carve before enabling IPA/GPU"; referenced as memory-region in sibling-SoC stock dtsi |
| pil_gpu_mem | gpu | `sm7150.dtsi:1413` (zap-shader <&gpu_mem> under GPU node) |
| wlan_msa_mem | wlan | `sm7150.dtsi:2347`, `sdmmagpie.dtsi:2733` (icnss) |
| npu_mem | pil | `sdmmagpie.dtsi:2709` (pil-tz-generic pas-id 23) |
| qseecom_mem | qseecom | `sdmmagpie.dtsi:2275`, `sdmmagpie-ion.dtsi:26` |

Fingerprint: **no dedicated reserved-memory node** in any parsed
source (overlay only sets `samsung,support-optical-fingerprint`,
:7421). Fingerprint TZ-app memory rides the qseecom/removed
regions, both Conv-free (§5). Note alias collision preserved:
stock pool label `adsp_mem`/`cdsp_mem` (excluded, no-reg) shares
names with the mainline aliases of the fixed pil_adsp/pil_cdsp
nodes; harness excludes no-reg pools before merging.

## 4. Patch (`patches/a71pkg-memmap-reserved.patch`, real)

Stacked on after-modem `MemoryMapLib.c`; touches only the
`DXE Heap Upper` line (post-modem :66 → post-reserved segments
:74-77), Payload/MEM_RES style exactly as msa/fwregions:

| Segment | Range | Traced node |
|---|---|---|
| PIL IPA FW | 0x9A900000+0x10000 Reserv | pil_ipa_fw_mem (overlay frag@60 reg :4187) |
| PIL IPA GSI | 0x9A910000+0x5000 Reserv | pil_ipa_gsi_mem (frag@61 :4195) |
| PIL GPU | 0x9A915000+0x2000 Reserv | pil_gpu_mem (frag@62 :4203) |
| DXE Heap Upper (tail) | 0x9A917000+0x12E9000 Conv | remainder |

Partition exact: `0x10000+0x5000+0x2000+0x12E9000 = 0x1300000`;
whole heap `0x97700000..0x9BC00000` now 8 segments summing
`0x4500000`. Count 75 → 78 ≤ 128 (`MemoryMapLib.h:11`).
Stack apply + reverse dry-run + pre/post diff:
`logs/phase-memmapres-patch-apply.log`.

Why these three: each is fully inside the pre-patch Conv tail
(`DXE Heap Upper 0x9A900000+0x1300000`), and each is loaded at boot
by its subsystem (IPA firmware via PIL-TZ pas-id 15, IPA GSI
buffers for the same IPA block, GPU zap-shader firmware). Yes —
the Windows/DXE allocator would hand this memory out: it is
EFI ConventionalMemory, and an ACPI window does not stop the
general allocator (MEMMAP-AUDIT.md §3). Exactly the
MEMMAP-FW-AUDIT.md §5 OPEN items, now closed. The stock-base
variants of all three (0x97700000/0x97710000/0x97715000, inside
PIL CDSP Heap Tail Reserv) stay Reserv-covered either way —
conflict preserved, runtime values govern (ABL applies overlay).

## 5. Classification table (task 3; runtime nodes vs FINAL table)

Classes: RESERV-OK = fully Reserv-covered; NO-CONV-SAFE = 0 Conv
bytes (rest unlisted-gap = no HOB, or allocated BsData/RtData —
allocator cannot hand it out); SPLIT-NEEDED = intersects AddMem
Conv (bytes in §6 for post-patch six; pre-patch also the 3 targets
at full size); OUTSIDE-DRAM = outside the DRAM descriptor window
[0x80000000, 0x1FCB00000]. Source = node header line for
stock/mainline, reg line for overlay overrides/additions.
"Conflict" = stock-base variant differing from runtime (mainline
copies runtime for overridden nodes; no mainline conflicts).

| Node | Base+size (runtime) | Class | Descriptor segment(s) | Source |
|---|---|---|---|---|
| cmd_db_mem | 0x0C3F000C+0x8 | OUTSIDE-DRAM | below DRAM base (inside NoHob MMIO span, not allocator memory) | sm7150.dtsi:279 |
| kaslr_region | 0x80001000+0x1000 | NO-CONV-SAFE | gap 0x1000 (unlisted) | overlay:4083 |
| hyp_region | 0x85700000+0x600000 | NO-CONV-SAFE | gap 0x600000 | sdmmagpie.dtsi:496 |
| xbl_aop_mem | 0x85D00000+0x2FF000 | NO-CONV-SAFE | gap 0x2DF000 + AOP CMD DB Reserv 0x20000 | sdmmagpie.dtsi:502 |
| sec_apps_mem | 0x85FFF000+0x1000 | NO-CONV-SAFE | gap 0x1000 | sdmmagpie.dtsi:508 |
| smem_region | 0x86000000+0x200000 | RESERV-OK | SMEM exact | sdmmagpie.dtsi:514 |
| removed_region | 0x86200000+0x5600000 | NO-CONV-SAFE | Removed Reserv 0x2D00000 + gap 0x1C00000 + PIL Reserved 0xD00000 (conflict: stock 0x86200000+0x2D00000 RESERV-OK :520) | overlay:4123 |
| pil_camera_mem | 0x8CB00000+0x500000 | RESERV-OK | PIL Reserved (conflict: stock 0x8AB00000+0x500000 :526) | overlay:4131 |
| pil_modem_mem | 0x8D000000+0x8C00000 | RESERV-OK | PIL Reserved (conflict: stock 0x8B000000+0x8400000 :532) | overlay:4139 |
| pil_video_mem | 0x95C00000+0x500000 | RESERV-OK | PIL Reserved (conflict: stock 0x93400000+0x500000 :538) | overlay:4147 |
| pil_cdsp_mem | 0x96100000+0x1E00000 | NO-CONV-SAFE | PIL Reserved 0x1500000 + gap 0x100000 (0x97600000..0x97700000) + PIL CDSP Heap Tail 0x800000 (conflict: stock 0x93900000+0x1E00000 RESERV-OK :544) | overlay:4155 |
| pil_adsp_mem | 0x97F00000+0x2800000 | RESERV-OK | PIL ADSP exact (conflict: stock 0x95700000+0x1E00000 :550) | overlay:4163 |
| wlan_msa_mem | 0x9A700000+0x180000 | RESERV-OK | WLAN MSA exact (conflict: stock 0x97500000+0x180000 NO-CONV-SAFE :556) | overlay:4171 |
| npu_mem | 0x9A880000+0x80000 | RESERV-OK | PIL NPU exact (conflict: stock 0x97680000+0x80000 NO-CONV-SAFE :562) | overlay:4179 |
| pil_ipa_fw_mem | 0x9A900000+0x10000 | RESERV-OK (targeted; pre SPLIT full) | PIL IPA FW exact (conflict: stock 0x97700000+0x10000 :568) | overlay:4187 |
| pil_ipa_gsi_mem | 0x9A910000+0x5000 | RESERV-OK (targeted; pre SPLIT full) | PIL IPA GSI exact (conflict: stock 0x97710000+0x5000 :574) | overlay:4195 |
| pil_gpu_mem | 0x9A915000+0x2000 | RESERV-OK (targeted; pre SPLIT full) | PIL GPU exact (conflict: stock 0x97715000+0x2000 :580) | overlay:4203 |
| cont_splash_memory | 0x9C000000+0x1700000 | RESERV-OK | Display Reserved subset | sdmmagpie.dtsi:638 |
| disp_rdump_memory | 0x9C000000+0x1800000 | RESERV-OK | Display Reserved exact | sdmmagpie.dtsi:643 |
| dfps_data_memory | 0x9E300000+0x100000 | NO-CONV-SAFE | gap 0x100000 (node named @9d700000; reg governs, mismatch preserved) | sdmmagpie.dtsi:648 |
| qseecom_mem | 0x9E400000+0x2400000 | NO-CONV-SAFE (boot-critical) | gap 0x1400000 + ABOOT FV Reserv 0x200000 + allocated BsData (FV Region/FD/SEC Heap…) + Kernel High Reserv 0x800000; Conv 0 (conflict: stock 0x9E400000+0x1400000 ends at FV start :586) | overlay:4211 |
| ss_plog | 0xA1100000+0x200000 | RESERV-OK | Kernel High | overlay:4048 |
| ramoops | 0xA1300000+0x100000 | RESERV-OK | Kernel High tail | overlay:4054 |
| sec_debug_region | 0xA1400000+0x800000 | RESERV-OK | SEC DEBUG/LOG exact | overlay:4063 |
| sec_debug_autocomment | 0xA1C00000+0x1000 | NO-CONV-SAFE | gap 0x1000 (Kernel Top starts 0xA1C01000) | overlay:4070 |
| cdsp_sec_mem | 0xA4000000+0xC00000 | SPLIT-NEEDED (§6) | DRAM Above Kernel Conv full (conflict: stock 0x9F800000+0x1E00000 NO-CONV-SAFE over FV/FD descriptors :592) | overlay:4219 |
| tima_region | 0xB0100000+0x100000 | SPLIT-NEEDED (§6) | DRAM Above Kernel Conv full | overlay:4095 |
| rkp_region | 0xB0200000+0x200000 | SPLIT-NEEDED (§6) | DRAM Above Kernel Conv full | overlay:4089 |
| modem_shared_mem_region | 0xBA000000+0x6000000 | SPLIT-NEEDED (§6) | DRAM Above Kernel Conv full | overlay:4102 |
| camera_mem_region | 0xC2000000+0x25800000 | SPLIT-NEEDED (§6) | DRAM Above Kernel Conv full | overlay:5621 |
| sec_debug_rdx_bootdev | 0x100000000+0x5900000 | SPLIT-NEEDED (§6) | DRAM Above Payload Conv full (reg <1 0 0 0x5900000> :4079) | overlay:4077 |

Machine output (per-node conv/reserv/gap bytes, segments,
conflicts): `logs/phase-memmapres-harness.log` (NODE lines).

DESCRIPTOR-ONLY (DRAM Reserv descriptors, zero overlap with any
runtime DT node; informational, both kept intentionally):
`Kernel Top` 0xA1C01000+0xEFF000 and `Payload` 0xF0000000+0x4000000.
Every other DRAM Reserv descriptor is DT-covered (AOP CMD DB by
xbl_aop_mem tail, ABOOT FV by qseecom_mem runtime span, etc.).

Discrepancy preserved (not patched): runtime qseecom_mem spans
the FV/FD BsData descriptors. BsData is allocated, not Conv, so
the allocator cannot hand it out — hence NO-CONV-SAFE, not SPLIT.
Whether TZ writing the runtime qseecom region over the FD range
is intended stock layout is a boot-path question outside the
descriptor allocator scope; the stock variant ends exactly at
the FV start. Flagged, unchanged.

## 6. SPLIT-NEEDED post-patch, ranked (all non-boot-critical)

None of these is referenced by a remoteproc/pil/qseecom/wlan/gpu
device in the parse (§3 definition), so this patch does not carve
them. Ranked by severity (would the allocator hand it out at
boot, and does a subsystem load there):

1. **modem_shared_mem_region** 0xBA000000+0x6000000 (Conv overlap
   full 0x6000000, DRAM Above Kernel). Referenced by the overlay
   `qcom,memshare` modem client (phandle 0x67, frag@65 :4255,
   `qcom,allocate-boot-time` :4259) — modem shared buffers are
   claimed at boot; DXE/Windows allocating over this 96 MiB
   breaks modem memshare. HIGH. Non-boot-critical only by the
   strict §3 category list (memshare driver, not a
   remoteproc/pil memory-region). **Recommend carving before
   enabling Windows modem memshare** — follow-up lane.
2. **cdsp_sec_mem** 0xA4000000+0xC00000 (Conv full 0xC00000).
   CDSP secure carveout heap (`sdmmagpie-ion.dtsi:52`
   SECURE_CARVEOUT cdsp subnode, included evidence). Allocator
   reuse corrupts CDSP secure buffers. HIGH if the CDSP secure
   heap is enabled. Recommend carve with the CDSP lane.
3. **camera_mem_region** 0xC2000000+0x25800000 (Conv full).
   ION RBIN heap fixed region (frag@98 :5638). Camera ION
   allocations assume it; allocator reuse conflicts once camera
   is enabled. MEDIUM (enablement gate, not boot firmware load).
4. **rkp_region** 0xB0200000+0x200000 / **tima_region**
   0xB0100000+0x100000 (Conv full each). TZ security-monitor
   regions, no DT driver reference. TZ-internal state may be
   touched during boot before Windows starts; general allocator
   reuse during DXE/OS boot is the risk. MEDIUM-LOW (small;
   no Windows driver claims them intentionally).
5. **sec_debug_rdx_bootdev** 0x100000000+0x5900000 (Conv full,
   DRAM Above Payload). Marked `no-ship` (:4078), no driver
   reference; crash-dump target only. LOW — normal-boot reuse
   likely harmless, dump path would lose its buffer.

Pre-patch boot-critical SPLIT-NEEDED (now carved, §4):
pil_ipa_fw_mem 0x10000, pil_ipa_gsi_mem 0x5000, pil_gpu_mem
0x2000 — all full-size in `DXE Heap Upper`, all firmware-load
regions. Post-patch boot-critical SPLIT-NEEDED count = 0
(harness assert).

## 7. Harness (`scripts/test-memmap-reserved.py`, stdlib)

Rebuilds pre stack (msa→fwregions→modem) and post stack
(+reserved) under `tmp/phase-memmapres/harness-stack-{pre,post}/`,
parses all descriptors + the 4 DT sources (+3 included evidence
files for driver refs), prints the sorted descriptor table and
per-node classification. 13 asserts: counts (75→78, ≤128),
known-MMIO-overlap set exact, DRAM no-overlap, 8-segment heap
partition exact, known-good MSA/ADSP/CDSP/NPU/modem Reserv bytes
unchanged pre+post, targeted three full-Conv→full-Reserv,
boot-critical Conv offenders post = 0, runtime node count 31,
class counts {RESERV-OK 15, NO-CONV-SAFE 9, SPLIT-NEEDED 6,
OUTSIDE-DRAM 1}, descriptor-only {Kernel Top, Payload} exact,
7 excluded pools, BC refs verified (+ ipa_gsi NONE exception),
fingerprint no-node.

Results: main **PASS** exit 0 (13 asserts) —
`logs/phase-memmapres-harness.log`. Seed **FAIL** exit 1
(3 asserts) — `logs/phase-memmapres-seed.log`. Seed: pil_gpu_mem
runtime base +0x1000 in the DT parse copy → gpu SPLIT-NEEDED
(Conv 0x1000 in DXE Heap Upper tail), targeted + boot-critical +
class-count asserts fail. Stack apply/reverse:
`logs/phase-memmapres-patch-apply.log`; descriptor table:
`logs/phase-memmapres-descriptors.log`.

Note: mainline `sm7150.dtsi` line numbers drifted during this
lane (concurrent tree edits); harness re-parses live sources
every run and still PASSes — values, not lines, are asserted.

## 8. Integration stack order (updated, 5 patches)

1. `patches/a71pkg-windows-acpi.patch` (current fd-build step).
2. `patches/a71pkg-memmap-msa.patch`.
3. `patches/a71pkg-memmap-fwregions.patch`.
4. `patches/a71pkg-memmap-modem.patch` (comment-only, negative).
5. `patches/a71pkg-memmap-reserved.patch` — REAL; carves IPA
   FW/GSI + GPU from the Conv tail.
6. `python3 scripts/test-memmap-reserved.py` — expect PASS.
7. Rebuild Windows FD.

`scripts/fd-build-windows.sh` does not apply steps 2–5 yet —
integrator must add them (build scripts out of scope here; do
not enable IPA/GPU subsystems on an FD built without steps 2–5).

## 9. Open items (preserved)

- §6 six non-boot-critical SPLIT-NEEDED regions: carve before
  enabling their subsystems (modem memshare and CDSP-secure
  first). Boundaries are traced in §5/§6; carving any of them is
  a further Payload-pattern split of `DRAM Above Kernel` /
  `DRAM Above Payload`.
- Stock-base vs runtime conflicts (§5 conflict column): if a
  boot path ever uses pre-overlay DTB values, ADSP/CDSP/NPU/MSA/
  IPA/GPU classifications revert below the heap and the Reserv
  segments would reserve the wrong (runtime) ranges — acceptable
  only under the ABL-applies-overlay assumption
  (MEMMAP-FW-AUDIT.md §5, QWLN-AUDIT.md:40-51).
- qseecom runtime span over FV/FD BsData descriptors (§5 note):
  Conv-free, flagged, unchanged.
- `PIL Reserved` UNCACHEABLE container semantics and per-region
  cache attributes for the newly carved IPA/GPU segments follow
  the msa/fwregions precedent (SYS_MEM_CAP/WRITE_BACK_XN);
  device/cfg suitability is the PIL-lane's question.
