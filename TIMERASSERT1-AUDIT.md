# TIMERASSERT1 audit — provenance of FD2-only SEC assert `TimerFreq != 0`

Lane TIMERASSERT1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`. Scratch only
`tmp/phase-timerassert1/` (seed copy there, deleted at end; see Cleanup).
Logs: `logs/phase-timerassert1-*.log`. Read-only on all trees/FDs.
Inputs read first: `SECTE1-AUDIT.md` (FD2-only strings `ArmArchTimerLib.c`
@TE 0xA920, `TimerFreq != 0` @TE 0xAAE8; SEC TE 79->111 sections),
`HAKIOSDIFF-AUDIT.md` R01 row (`a71.dsc:133` SerialPortLib override
removed; SiliciumPkg default applies), `patches/el3-cnt-enable.patch`
(timer context), `FD2BIN1-AUDIT.md` (SEC delta: R01 FrameBufferSerialPortLib
default pulls TimerLib+MemoryMapHelperLib into SEC).

## Verdict

`TIMERASSERT-RISK` — `TimerFreq` is a hardware-register read, not a PCD.
No nonzero static value feeds it in the a71 chain: the register is never
written by any SEC-path code in tree (write primitive has zero callers),
the only PCD fallback that exists in one tree variant defaults to 0 with
no a71 override, and `PcdArmArchTimerFreq` does not exist in the scoped
trees (0 hits). The assert fires statically iff `CNTFRQ_EL0` reads 0 at
first SEC timer use — a zero/unset path that is fully present in tree.
Whether XBL/EL3 programmed the register before SEC is not statically
provable from these trees (UNRESOLVED item below). The asserting function
IS reachable at FD2 SEC stage (Task 3 chain).

## Task 1 — ArmArchTimerLib.c: asserting function, TimerFreq source

Located (identical bytes, sha256 `0a5305fb...035`, 6228 B, all three):
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c`
(FD2 build feed: `config/a71.env` `MU_EDK2_DIR=...mu_basecore-8f10084c`;
SECTE1 FD2 SEC string path confirms feed include path),
`.../mu_basecore-89034cbb/...` same file, and
`/home/signalss/a71/uefi/Mu_Basecore/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c`.

Asserting function `GetPlatformTimerFreq` (STATIC), quoted:

```
26:GetPlatformTimerFreq (
30:  UINTN  TimerFreq;
32:  TimerFreq = ArmGenericTimerGetTimerFreq ();
34:  ASSERT (TimerFreq != 0);
36:  return TimerFreq;
```

Source kind: local variable fed by `ArmGenericTimerGetTimerFreq()` —
a library-class call, NOT a Pcd read, NOT a struct field. Internal
callers in same file (token count 3 lines = def + 2 calls):
`NanoSecondDelay` (`:111` `MulDivWithRounding (NanoSeconds, GetPlatformTimerFreq (), ...)`),
`GetTimeInNanoSecond` (`:247`). `GetPerformanceCounterProperties`
(`:222`) returns the same getter without the assert.

`ArmGenericTimerGetTimerFreq` implementation selected for a71 is the
**physical** counter lib (Task 2). Feed variant
(`mu_basecore-8f10084c/.../ArmGenericTimerPhyCounterLib.c:58-63`):

```
62:  return ArmReadCntFrq ();
```

`ArmReadCntFrq` (`Mu_Basecore/MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S:47-49`):
`mrs x0, cntfrq_el0` — direct `CNTFRQ_EL0` register read.

## Task 2 — value chain scoped to a71 platform

| link | evidence (quoted) | value |
|---|---|---|
| Counter-lib selection | `MooreaPkg.dsc.inc:15` `USE_PHYSICAL_TIMER = 1`; `SiliciumPkg.dsc.inc:139-143` `!if $(USE_PHYSICAL_TIMER) == 1` → `ArmGenericTimerPhyCounterLib.inf`, `!else` Virt | Phy lib |
| TimerLib mapping | `SiliciumPkg.dsc.inc:151` `TimerLib\|ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.inf`; same in `Sec.inf:47`, `FrameBufferSerialPortLib.inf:22` | ArmArchTimerLib |
| `PcdArmArchTimerFreq` | DEC/FDF/DSC/C/H/INF/S grep over a71Pkg+MooreaPkg+QcomPkg+SiliciumPkg+feed ArmPkg: **0 hits**. `ArmPkg.dec` timer tokens are interrupt numbers only (`:273-277` SecIntrNum/IntrNum/HypIntrNum/VirtIntrNum/HypVirtIntrNum) | **UNSET — token absent** |
| `PcdTimerFreqOverwrite` (actual named PCD) | `SiliciumPkg.dec:47` `gSiliciumPkgTokenSpaceGuid.PcdTimerFreqOverwrite\|0\|UINT64\|0x0000A100` (DEC default **0**). a71Pkg+MooreaPkg+QcomPkg+SiliciumPkg.dsc.inc overrides: **0**. Non-a71 overrides exist only off-chain: MT6735 `13000000`, Samsung S5E98xx/78xx/8895 `26000000` | **0 for a71** |
| PCD fallback in getter | uefi-tree variant only (`/home/signalss/a71/uefi/Mu_Basecore/ArmPkg/.../ArmGenericTimerPhyCounterLib.c:64-67`): `Freq = ArmReadCntFrq (); if (!Freq) { Freq = FixedPcdGet64 (PcdTimerFreqOverwrite); }`. Feed variant used by FD2 build (`8f10084c`, also `89034cbb`): plain `return ArmReadCntFrq ();`, INF has no PCD line (PcdTimerFreqOverwrite count in feed Phy .c = 0, uefi Phy .c = 1). Either variant: fallback value is 0 | reg value, else 0 |
| Register writers | `ArmGenericTimerSetTimerFreq` scoped occurrences = 3, all definition/declaration (`ArmGenericTimerCounterLib.h:32`, Virt .c:49, Phy .c:53 `ArmWriteCntFrq (FreqInHz);`). Zero callers in a71Pkg/Moorea/Qcom/Silicium/ArmPkg (CNTFIX1-AUDIT.md:11-14 same result). Live `PlatformHelper.S:8-10` is a stub (`// Nothing to do Here. / ret`); called first from `_ModuleEntryPoint` (`ModuleEntryPoint.S:23`) but writes nothing | **never written in SEC path** |
| 19200000-class tokens | Live scoped trees (a71Pkg+Moorea+Qcom+SiliciumPkg+feed ArmPkg): `19200000` count **0**. Only occurrence: our later patch `patches/el3-cnt-enable.patch:21` (`ldr x0, =19200000`, set-if-zero in `PlatformAssemblyInitialize`) — FD14-stack patch per CNTFIX1-AUDIT.md, absent from FD2 stack (FD2-REPORT.md mentions: 0; live stub unpatched). CNTFIX1 caveat: "19200000 has no source in the scanned trees" | patch-only, not in FD2 |

So in a71 FD builds as-built (FD2): `TimerFreq = CNTFRQ_EL0` as left by
the previous stage (XBL/EL3). Static chain provides no nonzero guarantee.

## Task 3 — SEC/PrePi callers, reachable at FD2 SEC stage?

Direct calls to the STATIC asserting function outside its file: 0 by
construction (STATIC). Public TimerLib reachers (`NanoSecondDelay` /
`MicroSecondDelay` / `GetTimeInNanoSecond` → `GetPlatformTimerFreq`)
in SEC-linked sources, scoped grep counts:

| site | count | quoted |
|---|---|---|
| `ArmArchTimerLib.c` internal `GetPlatformTimerFreq (` lines | 3 (def :26 + calls :111, :247) | above |
| `Sec/Sec.c` direct delay/perf calls | 0 (only `#include <Library/TimerLib.h>` :16; `Sec.inf:47` TimerLib) | — |
| `FrameBufferSerialPortLib.c` `MicroSecondDelay` | 1 | `:108` `MicroSecondDelay (FB_DELAY_US);` in `AdvanceNewLine` |
| `FrameBufferSerialPortLib.c` `NanoSecondDelay`/`GetTimeInNanoSecond` | 0 / 0 | — |
| `PrePiLib` (.c/.S delay calls) | 0 (INF TimerLib + `PrePi.h:23` include only) | — |
| `PlatformSecLib` delay calls | 0 | — |
| orig `SecLogSerialPortLib` TimerLib/delay | 0 (no TimerLib in .c/.inf) | explains FD2-only linkage |

Reachable chain at FD2 SEC stage (DEBUG build, R01 default
FrameBufferSerialPortLib linked into SEC per SECTE1/FD2BIN1):

```
SecMain (Sec.c:93)
  -> PrintFirmwareVersion (:110, #ifndef MDEPKG_NDEBUG)
       -> DEBUG ((EFI_D_WARN, "\n")) (:46)
            -> SerialPortWrite (FrameBufferSerialPortLib.c:243)
                 -> WriteFrameBuffer (:157) char=='\n' (:182-183)
                      -> AdvanceNewLine (:101)
                           -> MicroSecondDelay (FB_DELAY_US) (:108)
                                FB_DELAY_US = FixedPcdGet32 (PcdFrameBufferDelay)
                                = 10000 (SiliciumPkg.dsc.inc:97; DEC default 0 at SiliciumPkg.dec:42)
                             -> NanoSecondDelay (10000*1000) (ArmArchTimerLib.c:154-155)
                                  -> GetPlatformTimerFreq (:111)
                                       -> ASSERT (TimerFreq != 0) (:34)
```

Preconditions in-tree: DEBUG build (FD builds `-b DEBUG`); FB descriptor
found — `SerialPortWrite` (:252-255) returns 0 early only if
`GetFrameBufferMemory` fails; pristine descriptor present
(`MemoryMapLib.c:50` `{"Display Reserved", 0x9C000000, 0x01800000, ...}`).
`SerialPortInitialize` itself is a no-op return-success (:326-329), so
the first DEBUG newline is the first SEC-stage timer-delay reach.

## Verdict detail

- `TIMERASSERT-RISK`: zero path exists end-to-end (reg read, no writer,
  fallback PCD = 0/absent, asserted function SEC-reachable).
- Can it fire statically? Only conditionally: fires iff `CNTFRQ_EL0 == 0`
  when `PrintFirmwareVersion` runs. Static trees neither program it nor
  prove a nonzero incoming value.
- UNRESOLVED: (1) incoming `CNTFRQ_EL0` value left by XBL/EL3 on a71
  hardware — no in-tree token proves it nonzero before SEC (stock XBL not
  inspected this lane; `patches/el3-cnt-enable.patch` set-if-zero
  19200000 is the project's own later mitigation, FD14 stack, also
  unproven frequency per CNTFIX1 caveat). (2) Feed-vs-uefi PhyCounterLib
  variant in later FD builds — immaterial: both yield 0 on reg=0
  (feed: no fallback; uefi: fallback PCD default 0, no a71 override).

## Harness

`scripts/test-timerassert1.py` (stdlib, ≤30 s): live re-grep of the
actual trees; asserts pinned counts — assert token ×1 + getter call
lines ×3 in feed ArmArchTimerLib.c, Phy `return ArmReadCntFrq ();` ×1,
`mrs x0, cntfrq_el0` ×1, `PcdArmArchTimerFreq` ×0 scoped,
`PcdTimerFreqOverwrite` DEC-default-0 ×1 and a71-chain overrides ×0,
`USE_PHYSICAL_TIMER = 1` ×1, setter occurrences ×3 all def/decl with
0 callers, `19200000` ×0 live / ×1 in patch, SEC chain tokens
(`"\n"` DEBUG, `MicroSecondDelay (FB_DELAY_US)` ×1, `PcdFrameBufferDelay|10000`
×1, `Display Reserved` descriptor ×1, SecLog TimerLib ×0), SECTE1 audit
tokens, this audit's verdict token. `--seed`: flips
`TimerFreq != 0`→`TimerFreq != 9` in a tmp copy under
`tmp/phase-timerassert1/` (harness deletes it), check must FAIL rc1.
Logs: `logs/phase-timerassert1-harness.log` (PASS rc0),
`logs/phase-timerassert1-seed.log` (FAIL rc1), cleanup + post-cleanup
reruns logged likewise.

## Cleanup

Scratch `tmp/phase-timerassert1/` deleted after runs and verified absent
(`logs/phase-timerassert1-cleanup.log`); harness re-run post-cleanup PASS,
seed post-cleanup FAIL rc1 (see postclean logs). Trees/FDs read-only
throughout.
