# SECPRINT1 audit — PrintFirmwareVersion→MicroSecondDelay→assert vs el3 CNTFRQ write order

Lane SECPRINT1. LIGHT: no builds, no device/flash, no QEMU.
Python stdlib grep/read only, `nice -n 10`, <=45 s. Scratch only
`tmp/phase-secprint1/` (seed copy there, deleted at end; see Cleanup).
Logs: `logs/phase-secprint1-*.log`. Read-only on all trees/FDs.
Inputs read first: `TIMERASSERT1-AUDIT.md` (caller chain, Sec.c:93/:110/:46,
FrameBuffer `MicroSecondDelay :108`, `FB_DELAY_US=10000`),
`CNTFRQ1-AUDIT.md` (FD16/FD17 patch=YES, set-if-zero 19200000, literal
FD off 0x73030; FD2 patch=NO assert=YES; orig neither),
`patches/el3-cnt-enable.patch`, `SECTE1-AUDIT.md` (SEC GUID/offsets,
FD2-only `ArmArchTimerLib.c`/`TimerFreq != 0`).

## Verdict

`SECPRINT-ORDER-NAMED` — write-before-delay = **YES** in FD16/FD17 SEC flow.
`PlatformAssemblyInitialize` (patch write site) is called from SEC entry
`_ModuleEntryPoint` before `SecEntry`→`SecMain`→`PrintFirmwareVersion`
→`MicroSecondDelay`→`NanoSecondDelay`→`GetPlatformTimerFreq`→
`ASSERT (TimerFreq != 0)` (Tasks 1-3). The write is set-if-zero
(`cbnz` skips it when incoming `CNTFRQ_EL0 != 0`), so a nonzero XBL
value is preserved either way. FD2/orig: patch absent
(CNTFRQ1-AUDIT.md matrix), so no write precedes the delay on those
builds. UNRESOLVED items: none for source call order; compiled-in
presence in FD16/FD17 rests on CNTFRQ1 binary literal + FD16BUILD/
FD17HAKIOS1 patch-applies evidence (this lane does not re-inspect
built scratch trees), and incoming XBL/EL3 `CNTFRQ_EL0` value remains
unproven (TIMERASSERT1-AUDIT.md:128).

## Task 1 — PrintFirmwareVersion source, DEBUG gate, delay site

a71 SEC source (Silicium Sec, GUID `9AFFB503-E643-4141-8B90-17E8588B1D35`
at `Sec.inf:12`, matching SECTE1 SEC FFS GUID — not the feed
ArmPlatformPkg `Sec.c` variant, a different module):
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`

```
21: #ifndef MDEPKG_NDEBUG
38: STATIC
39: VOID
40: PrintFirmwareVersion (VOID)
41: {
42:   // Clear Frame Buffer
43:   ClearFrameBuffer ();
45:   // Print UEFI Version Message
46:   DEBUG ((EFI_D_WARN, "\n"));
47:   DEBUG ((EFI_D_WARN, "Project Silicium for %a %a\n",            FixedPcdGetPtr (PcdSmbiosSystemManufacturer), FixedPcdGetPtr (PcdSmbiosSystemModel)));
48:   DEBUG ((EFI_D_WARN, "Firmware Version %s Build at %a on %a\n", PcdGetPtr (PcdFirmwareVersionString), __TIME__, __DATE__));
49:   DEBUG ((EFI_D_WARN, "\n"));
50: }
51: #endif
```

DEBUG macro/level condition: definition-only guard
`#ifndef MDEPKG_NDEBUG` (:21, closes :51) plus call-site guard in
`SecMain` (`Sec.c:102` `#ifndef MDEPKG_NDEBUG` … `:115` `#endif`,
Task 3). Level token `EFI_D_WARN` =
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdePkg/Include/Library/DebugLib.h:68`
`#define EFI_D_WARN      DEBUG_WARN`; macro (`:435-443`):
`#if !defined (MDEPKG_NDEBUG)` → real `DEBUG` gated on
`DebugPrintEnabled ()`, `#else` → `if (FALSE)` dead body. So the
newline exists iff DEBUG build (no `MDEPKG_NDEBUG`).

`MicroSecondDelay` call site (downstream of that DEBUG newline, per
TIMERASSERT1 chain): `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c`

```
100: VOID
101: AdvanceNewLine (
108:   MicroSecondDelay (FB_DELAY_US);
```

`FB_DELAY_US` = `FrameBuffer.h:10`
`#define FB_DELAY_US  FixedPcdGet32 (PcdFrameBufferDelay)` (=10000,
SILICIUM dsc.inc per TIMERASSERT1-AUDIT.md:107-108).
`MicroSecondDelay` count in that .c = 1 (:108). Chain glue in same
file: `WriteFrameBuffer` (:157) `Character == '\n'` (:182) →
`AdvanceNewLine` (:183); `SerialPortWrite` (:243) →
`WriteFrameBuffer` (:267). `TIMERASSERT1-AUDIT.md:109-111`:
`MicroSecondDelay` → `NanoSecondDelay` (`ArmArchTimerLib.c:154-155`)
→ `GetPlatformTimerFreq` (`:111`) → `ASSERT (TimerFreq != 0)` (`:34`),
token counts re-verified by harness (assert x1, getter x3).

## Task 2 — el3 CNTFRQ write site

Target (`patches/el3-cnt-enable.patch:1-2`):
`Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`,
function `PlatformAssemblyInitialize` (`:6` `ASM_FUNC (PlatformAssemblyInitialize)`).
Live unpatched stub at
`/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S:8-10`:
`ASM_FUNC (PlatformAssemblyInitialize)` / `// Nothing to do Here.` / `ret`.
Patch body quoted (`patches/el3-cnt-enable.patch:8-24`):

```
8:   // Enable EL1 physical-counter access at EL2 (CNTHCTL_EL2 EL1PCTEN|EL1PCEN,
12:   mrs   x0, CurrentEL
13:   cmp   x0, #0x8
14:   b.ne  1f
15:   mrs   x1, cnthctl_el2
16:   orr   x1, x1, #(BIT0 | BIT1)
17:   msr   cnthctl_el2, x1
18: +1:
19:   mrs   x0, cntfrq_el0
20:   cbnz  x0, 2f
21:   ldr   x0, =19200000
22:   msr   cntfrq_el0, x0
23: +2:
24:   ret
```

Set-if-zero logic: `mrs` (:19) / `cbnz x0, 2f` (:20) skips the
`ldr =19200000` (:21) + `msr cntfrq_el0, x0` (:22) iff register
already nonzero. Linkage proves this is the SEC-resolved definition:
`Sec.inf:39` `PlatformSecLib` (SEC `[LibraryClasses]`),
`PlatformSecLib.inf:17-18` `[Sources.AArch64]` → `AArch64/PlatformHelper.S`;
scoped grep MooreaPkg+SiliciumPkg: `PlatformAssemblyInitialize`
definition exactly 1 (Moorea PlatformHelper.S:8), declaration
`PlatformSecLib.h:13`, call `ModuleEntryPoint.S:23`. Patch tokens:
`cntfrq_el0` x2, `cnthctl_el2` x2, `19200000` x1 (harness-pinned).

## Task 3 — call order: write site vs PrintFirmwareVersion/delay

SEC entry: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S`

```
15: ASM_FUNC (_ModuleEntryPoint)
20:   mov   x19, x0
23:   bl    ASM_PFX (PlatformAssemblyInitialize)
33:   bl    ASM_PFX (ArmEnableVFP)
38:   b     ASM_PFX (MainEntryPoint)
42: ASM_PFX (MainEntryPoint):
63:   ldr   x1, =ASM_PFX (SecEntry)
70:   blr   x1
```

`Sec.c` continuation:

```
93: SecMain (
100:   PlatformInitialize ();
102: #ifndef MDEPKG_NDEBUG
104:   Status = SerialPortInitialize ();
110:   PrintFirmwareVersion ();
115: #endif
159: SecEntry (
183:   SecMain (EntryArg);
```

Full source order:

```
_ModuleEntryPoint (ModuleEntryPoint.S:15)
  -> bl PlatformAssemblyInitialize (:23)        [PATCH: cntfrq set-if-zero]
  -> MainEntryPoint (:42) -> blr SecEntry (:70)
       -> SecEntry (Sec.c:159) -> SecMain (:183 call; :93 def)
            -> PrintFirmwareVersion (); (:110, #ifndef MDEPKG_NDEBUG :102)
                 -> DEBUG ((EFI_D_WARN, "\n")) (:46)
                      -> ... MicroSecondDelay (FB_DELAY_US) (FB .c:108)
                           -> NanoSecondDelay -> ASSERT (TimerFreq != 0)
```

Write-before-delay = **YES**: the `:23` branch executes on every SEC
entry (outside any `MDEPKG_NDEBUG` guard), strictly before the
`:70` transfer to `SecEntry` and hence before `:110`/`:46`/`:108`.
No `PrePi`/`PlatformPei` step intervenes — `PlatformPeim ()` is
`SecMain:130`, after the print. Searched files for order:
`ModuleEntryPoint.S`, `Sec.c`, `Sec.inf`, `PlatformSecLib.inf`,
`PlatformHelper.S` (+ patch), `FrameBufferSerialPortLib.c`,
`FrameBuffer.h`, feed `DebugLib.h`, feed `ArmArchTimerLib.c`.
Not `UNKNOWN-ORDER`.

EL2 `cnthctl` enable order (separate, same patch/function):
STEP BEFORE the CNTFRQ write in program order —
`mrs CurrentEL`/`cmp #0x8`/`b.ne 1f` (:12-14) → `msr cnthctl_el2`
(:17) → merge label `1:` (:18) → CNTFRQ block (:19-22). Conditional:
executes only at EL2 (`CurrentEL == 0x8`); at EL1/EL3 it branches
straight to `1:` and the CNTFRQ write still runs. Both precede
`SecMain` per the `:23` call above.

Boot priority read: FD16/FD17 close the zero path by SEC itself
before first timer use (nonzero incoming value preserved verbatim).
FD2 keeps the assert with no writer (CNTFRQ1-AUDIT.md:149-153).

## Harness

`scripts/test-secprint1.py` (stdlib, <=30 s): live re-grep of actual
trees; asserts pinned counts — Sec.c `#ifndef MDEPKG_NDEBUG` x2
(:21,:102), `PrintFirmwareVersion (VOID)` x1, `PrintFirmwareVersion ();` x1,
`DEBUG ((EFI_D_WARN, "\n"));` x2 (:46,:49), `SecMain (` x2 (:93,:183),
`PlatformInitialize ();` x1 (:100, before :110),
ModuleEntryPoint.S `bl ASM_PFX (PlatformAssemblyInitialize)` line < `blr x1`
line < (Sec.c) `PrintFirmwareVersion ();` chain order (:93<:110<:183
defs/calls), FB `MicroSecondDelay (FB_DELAY_US);` x1, `FB_DELAY_US` define x1,
patch tokens (cntfrq x2, cnthctl x2, 19200000 x1, both msr x1, cnthctl-msr
index < cntfrq-msr index), live Moorea stub, Sec.inf/PlatformSecLib.inf
linkage, DebugLib.h `EFI_D_WARN` x1 + `DEBUG(Expression)` x2, assert token
x1/getter x3, prior-audit tokens, this audit's verdict token. `--seed`:
flips `PrintFirmwareVersion`→`PrintFirmwareVer9ion` in a tmp copy of
Sec.c under `tmp/phase-secprint1/` (harness deletes it), pinned-token
check on the seed copy must FAIL rc1. Logs:
`logs/phase-secprint1-harness.log` (PASS rc0),
`logs/phase-secprint1-seed.log` (FAIL rc1), cleanup +
post-cleanup reruns logged likewise.

## Cleanup

Scratch `tmp/phase-secprint1/` deleted after runs and verified absent
(`logs/phase-secprint1-cleanup.log`); harness re-run post-cleanup PASS,
seed post-cleanup FAIL rc1 (see postclean logs). Trees/FDs read-only
throughout. Deliverables ONLY: this audit, `scripts/test-secprint1.py`,
`logs/phase-secprint1-*.log`.
