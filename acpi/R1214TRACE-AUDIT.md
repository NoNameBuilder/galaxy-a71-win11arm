# R1214TRACE audit — HAKIOSDIFF R12 + R14 deep trace (FD2-passes suspects, after R09+R11)

Host-only static + binary. No device ops, no Mu edits, no git ops.
Scratch only `tmp/phase-r1214trace/` (deleted at end). Live tree
`/home/signalss/a71/uefi` read-only. Artifacts read-only:
`out/SILICIUM_UEFI-windows2.fd` (FD2), `out/Mu-a71-boot-bisect.img`
(FD2 embedded, §Binary), `out/SILICIUM_UEFI-windows5.fd` (FD5, R12
first isolate), `out/SILICIUM_UEFI-windows9.fd` (FD9, R14 first),
`out/SILICIUM_UEFI-windows10.fd` (FD10).
Premise: BISECT-PROTOCOL outcome B — FD2 passes DxeCore lines
(`DxeMain: MemoryBaseAddress=…`); per HAKIOSDIFF-AUDIT ranking the
next suspects after R09+R11 are R12 (rank 2) then R14 (rank 3).
Sibling snapshot at lane start: `acpi/R0911TRACE-AUDIT.md` +
`scripts/test-r0911trace.py` present and read (R09/R11 owned there,
not re-covered); no `acpi/R01TRACE*` audit present
(`tmp/phase-r01trace/` empty at snapshot) — R01 not covered here.
Logs: `logs/phase-r1214trace-*.log`.

## Identity (verbatim)

| Row | Pristine file:line / token | Our FD-era token (patch) | Class |
|---|---|---|---|
| **R12** `a71pkg-memmap-reserved2` (FD5) | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:36` `{"DRAM Above Kernel", 0xA2B00000, 0x04D500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` and `:43` `{"DRAM Above Payload", 0xF4000000, 0x0108B00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` (live tree verbatim; sha256 `3f4872e5…`) | Kernel range split into 5 Conv `DRAM Above Kernel` segments (`0xA2B00000+0x01500000`, `0xA4C00000+0x0B500000`, `0xB0400000+0x09C00000`, `0xC0000000+0x02000000`, `0xE7800000+0x08800000`) around 5 Reserv carves `CDSP SEC 0xA4000000+0x00C00000`, `TIMA Region 0xB0100000+0x00100000`, `RKP Region 0xB0200000+0x00200000`, `Modem Shared 0xBA000000+0x06000000`, `Camera Mem 0xC2000000+0x25800000`; Payload range split into 2 Conv `DRAM Above Payload` segments (`0xF4000000+0x0C000000`, `0x105900000+0xF7200000`) around `SEC DEBUG RDX 0x100000000+0x05900000` Reserv. Range ends unchanged (`0xA2B00000+0x04D500000` → top `0xF0000000`; `0xF4000000+0x0108B00000` → top `0x1FCB00000`), exact partition (78→89 desc) | descriptor split/range; named heap segment itself unchanged, +11 resource HOBs |
| **R14** `a71pkg-mu-sister-sync` (FD9) | `Platforms/Samsung/a71Pkg/a71.dsc:52` `gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut\|0` and `:63` `gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad\|FALSE` (live tree verbatim; sha256 `ed82f9d7…`) | both override lines removed (comment-only prose added) → inherited defaults `PcdPlatformBootTimeOut\|3` (live `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:89`) and `PcdImageLargeAddressLoad\|TRUE` (live `Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:1366` `\|TRUE\|BOOLEAN\|0x30001059`) | PCD change/removal; LargeAddressLoad = only MED DxeCore-placement change in stack (HAKIOSDIFF label; corrected timing below) |

## Timing — when it executes vs SEC heap line → GCD → AP dispatch

Ordered chain (Sec.c live tree; DxeMain/Gcd.c FD10 lines per
DXESEQ-AUDIT; AP order per DXEPOST-AUDIT): **SEC heap line**
(`Sec.c:117–118 → InitializeMemory:62–63`, PHIT/HOB build) →
**GCD calc** (`DxeMain:275`, FD10 `Gcd.c:2785–2791`) → priming
(`:297`) → `DxeMain: MemoryBaseAddress=…` (`:329–335`, outcome-B
proof) → MemProt register (`:475`) → dispatcher (`:550`) →
AP1 PcdDxe … AP6 ArmCpuDxe (MemProt `:529` fires inside) …
AP8 MetronomeDxe → BDS entry (`gBds->Entry` `:594`).

- **R12 — data consumed at the SEC heap line, outside the PHIT
  segment.** All 13 split descriptors become resource (+alloc, SYS_MEM)
  HOBs in `MemoryPeim` (`MemoryInitPei.c:93/98`) right after the SEC
  heap lookup, i.e. before GCD calc — so its only GCD-calc lever is
  HOB-list growth at the segment bottom: +11 descriptors ≈ sub-page
  (≈1 KiB order), against a modelled Length margin of `0x794000`
  over Minimal `0x1D2000` (GCD-AUDIT). Every R12 addr/len is outside
  the PHIT segment (`0x9BC00000` top): ranges start `0xA2B00000` /
  `0xF4000000`, so no R12 descriptor can be the GCD Length candidate
  itself. Real effect is later: GCD priming (`DxeMain:297`) adds the
  Conv tails as usable memory and the 6 carves as reserved — the
  intended DT-protection (cdsp_sec/tima/rkp/modem_shared/camera/
  sec_debug_rdx can no longer be handed out by DXE). A wrong carve
  would hang the consuming driver under its own module name after
  the `DxeMain: MemoryBaseAddress` line, never a DxeCore Length
  assert. Overlap gate (`MemoryInitPei.c:71` → `CpuDeadLoop :80`)
  is the one SEC-stage R12-specific risk; binary partition is exact
  contiguous (§Binary) → dead.
- **R14-BootTimeOut — BDS-stage only, timing-exonerated.** Consumed
  solely by BdsDxe (`BdsEntry.c:750` `PcdGet16`, `BdsWait :327`);
  `gBds->Entry` runs at `DxeMain:594`, after the dispatcher drains
  AP1–AP8. Cannot touch SEC heap line, GCD calc/priming, or AP1–8
  dispatch. Effect is a 3 s `[Volume Up] Boot Manager` wait before
  BootOrder[0] — visible delay, not a hang mechanism.
- **R14-LargeAddressLoad — driver-load stage only, timing-exonerated
  for GCD; placement claim narrower than HAKIOSDIFF label.** Single
  consumer: `CoreLoadImage` (`Image.c:724`, DxeMain.inf CONSUMES),
  called by the dispatcher per image (`Dispatcher.c:456`) — strictly
  after GCD calc/priming. DxeCore itself is *not* loaded that way:
  SEC `LoadDxeCoreFromFv` (`Sec.c:152`, PrePiLib) loads it before
  `DxeMain` exists, and Sec.inf does not consume this PCD (harness
  asserts both) — so TRUE cannot move DxeCore's own placement. For
  AP drivers (incl. AP6 CpuDxe) TRUE tries `AllocateAddress` at the
  PE preferred base (≥`0x100000`) then falls back to
  `AllocateAnyPages`+relocate on error — a failed preferred address
  is silent fallback, not a Length value. No path from image base
  choice to a GCD `:2791`/`:529` Length. FD9 (first TRUE build)
  hangs earlier at the SEC heap lookup (R09 pre-R18), so no FD9
  photo can corroborate or clear R14 at GCD stage; FD10 is the
  first build reaching GCD with TRUE.

Verdicts: **R12 sizing-only at GCD calc (sub-page vs `0x794000`
margin), protection-only at priming. R14 both halves post-GCD-calc;
neither can fire a Length assert. Both remain suspects only for a
post-`MemoryBaseAddress` hang under a different module's name.**

## Binary evidence — FD2 (windows2.fd / bisect-embedded) vs FD10

Scope: raw counts whole-FD + parsed outer-SEC descriptor array
(stride `0x48`, starts `SEC DEBUG/LOG` @`0xc070` all FDs).
Harness `scripts/test-r1214trace.py` asserts every row live.

| Token / descriptor | FD2 `windows2.fd` (`0c30ac8a…`, 71 desc) | FD10 `windows10.fd` (`11e99730…`, 89 desc) | Verdict |
|---|---|---|---|
| `DRAM Above Kernel` | 1 raw; parsed @`0xc148` `0xA2B00000+0x04D500000` Conv, top `0xF0000000` | 5 raw; parsed @`0xc148/0xc1d8/0xc2b0/0xc340/0xc3d0` Conv segments, tops chain to `0xF0000000` | diverged (R12 split) |
| `DRAM Above Payload` | 1 raw; parsed @`0xc1d8` `0xF4000000+0x0108B00000` Conv, top `0x1FCB00000` | 2 raw; parsed @`0xc460/0xc4f0` Conv, tops chain to `0x1FCB00000` | diverged (R12 split) |
| R12 carves `CDSP SEC`/`TIMA Region`/`RKP Region`/`Modem Shared`/`Camera Mem`/`SEC DEBUG RDX` | absent (all raw 0) | present 1 each, parsed Reserv @`0xc190/0xc220/0xc268/0xc2f8/0xc388/0xc4a8` with patch addr/len verbatim | present FD10 only |
| `Payload` (unchanged between windows) | @`0xc190` `0xF0000000+0x04000000` Reserv | @`0xc418` same addr/len/type (shifted +11 desc) | unchanged range |
| R12 windows page alignment / contiguity | n/a (single descriptors) | all 13 addr/len `% 0x1000 == 0`; both windows partition exactly (no gap/overlap), ends unchanged | modelled-unreachable for `:529`; overlap gate dead |
| `PcdImageLargeAddressLoad` / `PcdPlatformBootTimeOut` raw strings | 0 / 0 | 0 / 0 | absent both — FixedAtBuild values compiled in, never strings (presence table entry is negative; value proven only by FD9-REPORT part-(d) build harness + static patch/defaults below) |
| SEC descriptor array | 71 entries | 89 entries (+18: R09+R11+R12 net) | diverged |

Bisect-embedded FD2: `out/Mu-a71-boot-bisect.img` (`c4ff708b…`,
1517568 B) gzip member @`0x800` decompresses (EOF) to 3146192 B =
BootShim 464 B + FD; `[464:]` sha == `windows2.fd` sha (**byte-equal**,
harness-asserted) — so the flashed bisect image carries exactly the
FD2 descriptor table above (71 desc, R12/R14 absent).

Intermediate isolation (harness-asserted, same parse):

| FD | Above Kernel / Payload | R12 carves | R14 |
|---|---|---|---|
| FD5 (R12 first, pre-R14) | split 5/2, offsets `0xc148…0xc4f0` identical FD10 | present 1 each | absent (pristine `\|0`/`\|FALSE` still in DSC; PCD strings 0 as all FDs) |
| FD9 (R14 first) | split 5/2, same offsets | present 1 each | TRUE-era build (FD9-REPORT part (d): effective Boot=3/Large=TRUE) |

→ R12 alone creates all 13 split descriptors at FD5 with the exact
FD10 offsets/ranges; R14 changes no descriptor byte (FD9/FD10 R12
windows identical). Neither row touches the named `DXE Heap`
segment (FD10 `@0xc850` `0x9A917000+0x12E9000` = R09+R11+R18 state,
R0911TRACE §Binary).

## Predicted screen text if fired (+ predecessor)

| Row | Exact literal | Predecessor DEBUG / AP-driver line | Reachability in FD10 |
|---|---|---|---|
| **R12 overlap** (only SEC-stage literal) | `"%a" (0x%llx) and "%a" (0x%llx) Overlap!` (MemoryInitPei.c:71 ERROR, then `CpuDeadLoop`) | SEC banner only (`MMU In` WARN suppressed on FD10 mask); **no** GCD/`MemoryBaseAddress`/`Loading driver` line can precede | **Dead**: both windows partition exactly contiguous in parsed FD10 (§Binary) |
| **R12 via GCD calc** (joint candidate, no R12-specific text) | `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` | `CoreInitializeMemoryServices:` + `BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MIN>` (FD10 Gcd.c:2785–2786) immediately above; **no AP line precedes** | Modelled-unreachable: sub-page HOB growth vs `0x794000` margin, ranges outside PHIT segment; photographed LENGTH < `0x1D2000` would falsify the GCD model, not R12 alone |
| **R12 wrong-carve protection** | consuming driver's own ASSERT/hang under its own `[Module]` name (no DxeCore Length text) | `DxeMain: MemoryBaseAddress=…` above, then `Loading driver <GUID>` + `Loading driver at 0x… <name>.efi` for that driver | Live in principle post-priming; discriminated by last `Loading driver` line (BISECT outcome C/D-later), outside Length-hang scope |
| **R14 BootTimeOut** | `[Volume Up] Boot Manager` prompt / `[Bds]BdsWait …` INFO lines (BdsEntry.c:325/329) — a 3 s wait, no assert | all AP1–AP8 `Loading driver …` lines long past; BDS entry `DxeMain:594` | Cannot produce a Length hang at any point; photo would show boot proceeding after 3 s |
| **R14 LargeAddressLoad** | normal `Loading driver at 0x%11p EntryPoint=0x%11p <name>.efi` (Image.c:868–913, INFO\|LOAD) — preferred-base failure falls back silently (`LOADING MODULE FIXED ERROR` is DEBUG_LOAD, suppressed on FD10 `0x80000040` mask); no Length literal exists on this path | preceding `Loading driver <GUID>` (Dispatcher.c:455); for CpuDxe, `InstallProtocolInterface: <CpuArch GUID> …` (AP6) | GCD `:2791` unreachable (fires at `DxeMain:275`, before any `CoreLoadImage`); `:529` unreachable via this PCD (notify Length is a GCD region length, page-aligned modelled, GAP529: all three Length asserts modelled-dead) |

## Fix sketch (1-line spec each, no patch)

- **R12:** exclusion build = FD5 stack minus `a71pkg-memmap-reserved2`
  (single Conv `DRAM Above Kernel 0xA2B00000+0x04D500000` + single
  Conv `DRAM Above Payload 0xF4000000+0x0108B00000`) to test
  HOB-growth/priming effect; keep all 6 Reserv carves in production
  if exonerated (Windows DT PIL/CDSP/camera protection).
- **R14:** exclusion build = restore both pristine overrides in
  `a71Pkg/a71.dsc` (`PcdPlatformBootTimeOut|0` +
  `PcdImageLargeAddressLoad|FALSE`, i.e. drop `mu-sister-sync`) on
  the FD10 stack; same Length hang ⇒ R14 exonerated, changed hang ⇒
  placement-stage (post-GCD) mechanism, not a Length cause.

## Harness

`scripts/test-r1214trace.py` (stdlib): FD2/FD5/FD9/FD10 sha+size,
descriptor counts 71/89/89/89, FD2 single-range rows, R12 split
windows verbatim (13 descriptors: name/addr/len/Conv-vs-Reserv/off,
exact partition, ends unchanged, page alignment, all above PHIT top
`0x9BC00000`), bisect-img gzip-embedded FD2 byte-compare, raw PCD
string absence (all FDs), patch-body tokens, pristine
`MemoryMapLib.c:36/43` + `a71.dsc:52/63` verbatim, live defaults
(`SiliciumPkg.dsc.inc:89`, `MdeModulePkg.dec:1366`), consumers
(`Image.c:724`, `BdsEntry.c` BootTimeOut), Sec.inf non-consumption +
`Sec.c:152` load path. Seed: `--seed` copies windows10.fd to
`tmp/phase-r1214trace/seed-windows10.fd`, flips parsed `Camera Mem`
descriptor name byte @`0xc388` → `Camera Meq`, seeded verify must
FAIL rc1, production FD untouched, seed removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r1214trace.py` | PASS (rc0), 120 asserts, pre-cleanup | `logs/phase-r1214trace-harness.log` |
| `python3 scripts/test-r1214trace.py --seed` | FAIL as required (rc1) | `logs/phase-r1214trace-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r1214trace-harness-postclean.log` |

Evidence logs: `logs/phase-r1214trace-inventory.log` (shas + sibling
snapshot), `logs/phase-r1214trace-descriptor.log` (full descriptor
parse FD2/FD5/FD9/FD10 + bisect-embed probe),
`logs/phase-r1214trace-bisect-embed.log`, harness/seed/postclean +
`logs/phase-r1214trace-cleanup.log`.

## Cleanup

Scratch only `tmp/phase-r1214trace/`; deleted before finish,
verified empty/absent (`logs/phase-r1214trace-cleanup.log`), harness
re-run PASS post-cleanup. No other paths written besides this audit,
`scripts/test-r1214trace.py`, and `logs/phase-r1214trace-*.log`.
