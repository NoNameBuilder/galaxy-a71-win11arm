# EL3CNT1-AUDIT — EL3 CNTVCR/CNTCR freeze residual (HANGSYNTH221 rank 2)

## Verdict: FREEZE-DEAD

Scoped verdict: the class-C freeze form (a `CNTPCT_EL0`-delta wait between the
DXE Heap print and the `DxeMain` `MemoryBaseAddress` print) is dead in the
bound FD10/FD12 build path — no counter-polling wait site executes in that
window. Two residual DATA-GAPs remain (XBL-side `CNTCR.EN`/`CNTNSAR`
programming, unscanned `MsCorePkg` tree); neither can produce the observed
pre-print hang, but a frozen counter would bite the first later
`MicroSecondDelay` caller (e.g. GIC DXE drivers).

## Q1 — Who programs CNTCR / CNTVCR / CNTFRQ_EL0 in SEC/PEI/DXE?

Nobody in the EDK2 path used by this build. Literal scan of the feed
`ArmPkg` (176 files, 78 hits), `ArmPlatformPkg` (76 files, 0 hits),
`MdePkg/Library/ArmLib`, `EmbeddedPkg/Include` (43 files, 0 hits), plus
`a71Pkg` (23 files, 0 hits), `MooreaPkg` (7, 0), `QcomPkg` (82, 0),
`SiliciumPkg` (100, 2 hits — DSC lib-select only): zero occurrences of
`CNTCR`, `CNTVCR`, `CNTNSAR`, `CNTACR`, `CNTHCTL` in any scanned file.
`CNTCR`/`CNTVCR` are EL3-only registers; EDK2 runs at EL1 here and cannot
program them.

`CNTFRQ_EL0`: a write primitive exists but has no caller in path.

| Claim | file:line (verbatim) |
|---|---|
| Physical counter lib selected | `/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:15`: `USE_PHYSICAL_TIMER                         = 1` |
| Selection consumed | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:140`: `ArmGenericTimerCounterLib\|ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.inf` |
| Freq write wrapper (uncalled) | `.../mu_basecore-8f10084c/ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c:53`: `ArmWriteCntFrq (FreqInHz);` |
| Freq write asm | `.../mu_basecore-8f10084c/MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S:54`: `msr   cntfrq_el0, x0           // Write to CNTFRQ` |
| Freq read-back (the path actually used) | `.../ArmGenericTimerPhyCounterLib.c:62`: `return ArmReadCntFrq ();` |
| TimerDxe only reads freq, never sets | `.../mu_basecore-8f10084c/ArmPkg/Drivers/TimerDxe/TimerDxe.c:148`: `TimerTicks = TimerPeriod * ArmGenericTimerGetTimerFreq () / 10000000U;` |

Caller search: `ArmGenericTimerSetTimerFreq` occurs only at its definition
(Phy `...PhyCounterLib.c:49`, Virt `...VirtCounterLib.c:49`) and header
decl (`ArmGenericTimerCounterLib.h:32`) across all scanned trees — zero
call sites. SEC entry (`SiliciumPkg/Sec/Sec.c:16` includes `TimerLib.h`;
`SecMain` window lines 100–156, `ModuleEntryPoint.S`) programs no counter
register and calls no delay. So `CNTFRQ_EL0` in this build is whatever
XBL/EL3 left behind, read back via `ArmReadCntFrq`. If it were 0,
`ArmArchTimerLib.c:34` (`ASSERT (TimerFreq != 0);`) would fire on first
TimerLib use — a different failure shape than a silent freeze.

## Q2 — Stock XBL partitioning / EL1 trap?

DATA-GAP. No XBL source or partition image exists in the allowed trees
(`/home/signalss/a71/uefi`, `/home/signalss/a71/UniXNU` feed). Nothing in
EDK2 touches `CNTNSAR`/`CNTACR` (zero hits, above), and EDK2 binds the
physical counter (`CNTPCT_EL0` reads, `CNTP_CTL`), so EL1 counter access
in this build is untrapped in practice — reads succeed or the build would
not reach DXE at all. Whether XBL left `CNTCR.EN=0` is host-unprovable
from these trees; it is also moot for the pre-print window (Q3).

## Q3 — CNTPCT-delta wait before the MemoryBaseAddress print?

No wait site executes in that window in the bound build.

The only counter-polling wait primitive in path is `NanoSecondDelay`:

| Claim | file:line (verbatim) |
|---|---|
| Poll loop on system count | `.../mu_basecore-8f10084c/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c:117`: `while (TimerTicks64 > 0) {` with `:118`: `SystemCounterVal = ArmGenericTimerGetSystemCount ();` |
| Count = CNTPCT_EL0 | `.../ArmGenericTimerPhyCounterLib.c:89`: `return ArmReadCntPct ();`; `.../AArch64ArchTimerSupport.S:59`: `mrs   x0, cntpct_el0           // Read CNTPCT (Physical counter register)` |
| TimerLib binding | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:151`: `TimerLib\|ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.inf` |

If `CNTPCT_EL0` were frozen, this loop never exits (delta stays 0). But
call-site search across SEC (`SiliciumPkg/Sec`, 7 files, 0 hits),
`EmbeddedPkg/Library/PrePiLib` (4 files, 0 delay hits), platform packages,
and `MdeModulePkg/Core/Dxe` (46 files) finds exactly ONE
`MicroSecondDelay`/`NanoSecondDelay` call site:

- `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c:108`: `MicroSecondDelay (FB_DELAY_US);` (per-newline, in `AdvanceNewLine`)

That lib is NOT the bound serial port in this build:

| Claim | file:line (verbatim) |
|---|---|
| FrameBuffer binds only DEBUG in Silicium inc | `.../SiliciumPkg.dsc.inc:162`: `SerialPortLib\|SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf` (under `!if $(TARGET) == DEBUG`, line 161) |
| a71 platform overrides (common, later) | `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc:133`: `SerialPortLib\|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf` (after `!include MooreaPkg/MooreaPkg.dsc.inc` at line 35) |
| Bound lib has no delay call | `SecLogSerialPortLib.c`: zero matches for `MicroSecondDelay\|NanoSecondDelay\|Stall(\|GetPerformanceCounter\|ArmGenericTimer` |

DxeMain window itself (`MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c`): entry
`:258` `InitializeCpuExceptionHandlers`, `:275`
`CoreInitializeMemoryServices`, `:297` `CoreInitializeGcdServices`,
`:320` `ProcessLibraryConstructorList`, print at `:331`
`"%a: MemoryBaseAddress=0x%Lx MemoryLength=0x%Lx\n"`. Scan of all 46
`Core/Dxe` files: no `MicroSecondDelay`/`NanoSecondDelay` call;
`Misc/Stall.c` waits via the Metronome protocol (`gMetronome->WaitForTick`,
installed by a DXE driver loaded after this print), not a direct counter
poll. `PerformanceLib` is the Null instance
(`SiliciumPkg.dsc.inc:153`) with property mask 0 (`:67`), so
`PERF_CROSSMODULE_*` at `DxeMain.c:321-322` performs no counter reads.

## Limits

- DATA-GAP 1: XBL/EL3 firmware programming of `CNTCR.EN`, `CNTVCR`,
  `CNTNSAR`/`CNTACR` — no such source in allowed trees; unnamed, unquoted,
  therefore not claimed either way.
- DATA-GAP 2: `MsCorePkg`/`MsWheaPkg` (referenced at
  `SiliciumPkg.dsc.inc:179,342`) absent from feed snapshot
  `mu_basecore-8f10084c` — not scanned for a stray `SetTimerFreq` caller.
  Mu libraries linked into DxeCore here (`MuTelemetryHelperLib`, SEC/PEI
  ranges) showed no delay/counter calls in the DSC-bound instances
  available; a constructor in the absent tree calling
  `ArmGenericTimerSetTimerFreq` would only strengthen Q1 (programmed,
  not frozen).
- DSC precedence: verdict relies on EDK2 last-definition-wins for the
  duplicated common `SerialPortLib` entry (`a71.dsc:133` after the
  Moorea/Silicium include at `:35`). Under the opposite binding
  (FrameBuffer in DEBUG), the first DEBUG newline would hang on a frozen
  counter — contradicted by FD12 logs passing the DXE Heap print, which
  is itself DEBUG output. Either binding kills or contradicts the
  pre-print freeze form.
- Scans: Python stdlib, ≤10 MB/file, extensions
  `.c/.h/.inc/.dec/.dsc/.fdf/.inf/.asm/.s/.S/.py`; no builds, no emulation.
  Logs: `logs/phase-el3cnt1-*.log`.
