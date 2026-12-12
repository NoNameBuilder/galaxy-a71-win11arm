# CNTFIX1-AUDIT — SEC physical-counter enable patch

## Case chosen: ENABLE (steps missing) → `patches/el3-cnt-enable.patch`

Both doable steps are missing in the SEC/PEI path of the FD12/FD13 stack:

1. EL1 physical-counter access is never enabled at EL2: no file in the
   scanned trees writes `CNTHCTL_EL2` (only the macro defines exist,
   `MdePkg/Include/AArch64/AArch64.h:107-108`:
   `#define CNTHCTL_EL2_EL1PCTEN  BIT0` / `#define CNTHCTL_EL2_EL1PCEN   BIT1`).
2. `CNTFRQ_EL0` is never written: the write primitive exists but has zero
   callers — `ArmGenericTimerPhyCounterLib.c:53` `ArmWriteCntFrq (FreqInHz);`
   (definition only; caller search over ArmPkg/platform/SEC/DXE trees found
   `ArmGenericTimerSetTimerFreq` only at its definition and header decl).
   TimerDxe only reads it back (`TimerDxe.c:148`
   `ArmGenericTimerGetTimerFreq ()`), and the count it polls is
   `CNTPCT_EL0` (`ArmArchTimerLib.c:118`, `AArch64ArchTimerSupport.S:59`
   `mrs   x0, cntpct_el0`).

`CNTCR.EN=1` itself is EL3-only and cannot be set from SEC at EL1/EL2; it
remains XBL-owned (DATA-GAP from EL3CNT1, unchanged). The patch does
everything SEC-side code can do: EL2 branch sets `CNTHCTL_EL2`
EL1PCTEN|EL1PCEN; both ELs set `CNTFRQ_EL0` iff XBL left it zero.

## Patch site and style

Target: `/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`
— `PlatformAssemblyInitialize` is a stub (`:8-10` `ASM_FUNC` / `// Nothing to do Here.` / `ret`),
called first from `_ModuleEntryPoint` (`SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S:23`
`bl    ASM_PFX (PlatformAssemblyInitialize)`) before cache/vector setup and
`SecMain`. SEC is EL1-or-EL2 agnostic (`EL1_OR_EL2` macro,
`ModuleEntryPoint.S:36-40`), hence the `CurrentEL` check. Style matches the
file pair: `ASM_FUNC` from `AsmMacroLib.h` (already included, line 6),
numeric local labels and `mrs/msr ..._el0` lowercase register style as in
`ModuleEntryPoint.S:27-29`; `BIT0|BIT1` macros per `AArch64.h:107-108`.

## Hunks

One hunk, one file (`@@ -6,5 +6,20 @@`): stub body replaced by
EL2-only `cnthctl_el2 |= BIT0|BIT1`, then `cntfrq_el0` read-back,
set-if-zero to 19200000, `ret`. No other files touched.

Caveat: 19200000 has no source in the scanned trees (grep of
`Silicon/Qualcomm` for `19200000|PcdArmArchTimerFreq`: no matches). It is
only written when the register reads zero, so an XBL-programmed frequency
is preserved; if XBL left zero and 19.2 MHz is wrong for SM7150, delays
scale wrong but still terminate (counter running permitting).

## Apply test

`scripts/test-cntfix1.py` rebuilds a scratch tree from the untouched
original, applies the patch with `patch -p1`: PASS (clean apply, anchors
`cnthctl_el2`/`cntfrq_el0`/`CurrentEL` present, exactly 1 `.S` file, no
`.rej`). Seed (anchor flipped in tmp patch copy): FAIL rc1 as required.
Originals under `/home/signalss/a71/uefi` never edited; scratch deleted.
Logs: `logs/phase-cntfix1-*.log`.

## Stack position for FD14

Apply on top of the FD12 stack in the uefi tree copy used by the FD build.
File-disjoint from the FD12 stack (`FD12BUILD-AUDIT.md` contains no
`PlatformHelper`/`PlatformSecLib` patch — grep verified), so patch order
vs existing stack is irrelevant; it must simply be present before the
FD14 build compiles `PlatformSecLib`.

## Limits

- No build run (FD13 lane owns the build slot); asm not assembled here —
  syntax mirrors in-tree `ModuleEntryPoint.S` constructs only.
- `CNTCR.EN` frozen-at-EL3 remains possible; this patch cannot fix it.
  If FD14 still hangs pre-`MemoryBaseAddress`, the trace variant
  (next lane) or EL3-side evidence is the remaining lever.
