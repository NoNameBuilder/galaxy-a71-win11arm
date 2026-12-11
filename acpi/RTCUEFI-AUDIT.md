# RTCUEFI audit — UEFI GetTime/SetTime runtime driver presence in FD11 (host-only static)

Lane RTCUEFI. Sources (read-only): `acpi/PRTC2-AUDIT.md` (PRTC
`ACPI000E` no Windows client; boot-critical **UNKNOWN**),
`acpi/PMICRTC-AUDIT.md` (time-read PRTC→ABD only, alarm dead
config-level), `acpi/SURYACLONE-AUDIT.md` (surya also 0 RTC INFs),
`acpi/RTCSURYA-AUDIT.md`; `acpi/DXEPOST-AUDIT.md` FD11 FV/APRIORI
tables (§1); live FV parse of `out/SILICIUM_UEFI-windows11.fd` (FD11)
and `out/SILICIUM_UEFI-windows10.fd` (FD10) this lane;
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(Basecore driver/lib names §2); `/home/signalss/a71/uefi`
QcomPkg/SiliciumPkg/a71Pkg INF/DSC tokens (§2). No device ops, no Mu
edits, no git ops. Scratch `tmp/phase-rtc513uefi/` only, removed at
lane end. Harness `scripts/test-rtc513uefi.py` (stdlib); logs
`logs/phase-rtc513uefi-*.log`.

## Verdicts (answers first)

| # | Question | Verdict | Evidence |
|---|---|---|---|
| a | UEFI time before Windows | **Present + dispatched, DEAD as wall-clock** — `RealTimeClock` DXE_RUNTIME_DRIVER in FD11 FV, but linked `RealTimeClockLib` is the Silicium **Null** lib: `GetTime` = dummy 2019-01 + uptime, `SetTime`/`SetWakeupTime` = `EFI_UNSUPPORTED`. Runtime success on device: UNKNOWN (no device test) | §1–§2 |
| b | Windows system-time source on A71 | **UNKNOWN** — no proven wall-clock source. Candidates only: EFI dummy above (survival into Windows unproven, §3), PRTC `_GRT`→ABD (no named Windows client, PRTC2), network fallback (LOW assertion, PRTC2 §4) | §3–§4 |
| c | Alarm wake | **Dead** — PMICRTC config+DSL confirmation restated §5, plus UEFI `LibSetWakeupTime` = `EFI_UNSUPPORTED` token §2 | §5 |

## 1. FV census — module PRESENT in FD11 (and FD10)

Live parse this lane (`logs/phase-rtc513uefi-census.log`; outer FV →
GUIDED LZMA `EE4E5898-3914-4259-9D6E-DC7BD79403CF` inner FVMAIN →
FFS walk; same method as DXEPOST):

| Item | FD11 (`SILICIUM_UEFI-windows11.fd`) | FD10 (bonus) |
|---|---|---|
| FD size / sha256 | 3,145,728 B / `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` | 3,145,728 B / `11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd` |
| Inner FV | 97 FFS, `FvLength` 9,232,384 | 95 FFS, `FvLength` 9,093,120 |
| Module UI name (verbatim) | `RealTimeClock` | `RealTimeClock` |
| FILE_GUID | `B336F62D-4135-4A55-AE4E-4971BBF0885D` | same |
| FFS idx / type / size | 16 / `0x07` DXE_DRIVER / 73,828 B | 16 / `0x07` / 73,828 B |
| Sections | DEPEX `0x13` 36 B, PE32 `0x10` 73,728 B, UI `0x15` 28 B | same sizes |
| DEPEX (FD bytes) | `PUSH(1E5668E2-8481-11D4-BCF1-0080C73C8881) PUSH(13A3F0F6-264A-3EF0-F2E0-DEC512342F34) AND END` = VariableArch + Pcd | same |
| APRIORI | AP39 of 73 GUIDs | AP39 of 71 GUIDs |

Prior-audit corroboration: `acpi/DXEPOST-AUDIT.md` first-20 DXE list
#15 "`RealTimeClock` (`B336F62D-4135-4A55-AE4E-4971BBF0885D`)" and
APRIORI table AP39 `RealTimeClock` (DXEPOST-era FD11 sha
`5989059b…50da1`; current FD11 rebuilt — same module, BDSWIN §header
pins `b6444567…`). `scripts/test-dxepost.py` `FIRST20_DXE` also lists
`RealTimeClock`. `acpi/FD10FV-AUDIT.md` carries **0** `RealTimeClock`
tokens (no module row) — live parse above supplies FD10/FD11 rows.

PE32 strings (live, §1 census): ASCII `InitializeRealTimeClock`,
`RealTimeClock`, **`RealTimeClockNull.c`**, and
`EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe/DEBUG/RealTimeClock.pdb`;
UTF-16 `RtcTimeSettings`. No other RTC-named UI module in either FV.

## 2. Driver type + hardware path — DXE runtime, Null lib, NO PMIC I2C

Module identity (Basecore feed
`mu_basecore-8f10084c/EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf`,
verbatim defines):

```ini
BASE_NAME                      = RealTimeClock
FILE_GUID                      = B336F62D-4135-4A55-AE4E-4971BBF0885D
MODULE_TYPE                    = DXE_RUNTIME_DRIVER
ENTRY_POINT                    = InitializeRealTimeClock
```

`RealTimeClock.c` tokens: `InitializeRealTimeClock` calls
`LibRtcInitialize`, then assigns
`SystemTable->RuntimeServices->GetTime = GetTime` (likewise `SetTime`,
`GetWakeupTime`, `SetWakeupTime`) and installs
`gEfiRealTimeClockArchProtocolGuid`; `GetTime`/`SetTime` wrap
`LibGetTime`/`LibSetTime`, timezone/daylight persisted in UEFI
variable `L"RtcTimeSettings"`; INF `[Depex] gEfiVariableArchProtocolGuid`
(FD DEPEX adds Pcd, §1). So: **yes, a DXE runtime driver producing
`EFI_TIME` runtime services — but `EFI_TIME` from the lib below, not
from PMIC hardware.**

Which `RealTimeClockLib` is linked (decides everything):

- `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:328`
  (in `/home/signalss/a71/uefi`):
  `RealTimeClockLib|SiliciumNullPkg/Library/RealTimeClockLibNull/RealTimeClockLibNull.inf`
- a71Pkg has **0** `RealTimeClockLib` override tokens (grep over
  `Platforms/Samsung/a71Pkg`); the component itself is listed at
  `SiliciumPkg.dsc.inc:419`
  `EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf`,
  `a71Pkg/Include/DXE.inc:18`, and `a71Pkg/Include/APRIORI.inc:55`
  (FDF includes at `a71.fdf:82-83`).
- Binary proof: FD PE32 contains `RealTimeClockNull.c` (§1) — the
  Null lib is what shipped, not a DSC-only intention.

Null lib body (`SiliciumNullPkg/Library/RealTimeClockLibNull/RealTimeClockNull.c`,
tokens verbatim): `LibGetTime` uses `ArmGenericTimerGetTimerFreq()` +
`GetPerformanceCounter() / Freq` elapsed seconds, then
`Time->Year = 2019; Time->Month = 1;`
`Time->Day = (ElapsedSeconds / SecondsPerDay);` (hence **Day 0 for
the first 24 h** — not a valid `EFI_TIME` day), hour/minute/second
from elapsed, `Nanosecond/TimeZone/Daylight = 0`, returns
`EFI_SUCCESS`. `LibSetTime` returns `EFI_UNSUPPORTED`;
`LibGetWakeupTime` returns `EFI_UNSUPPORTED`; `LibSetWakeupTime`
returns `EFI_UNSUPPORTED`; `LibRtcInitialize` returns `EFI_SUCCESS`.
(Wrapper consequence, source tokens: `SetTime` in `RealTimeClock.c`
returns the `LibSetTime` error before any variable write.)

Basecore alternatives (names only, none linked here):
`PcAtChipsetPkg/PcatRealTimeClockRuntimeDxe` (`BASE_NAME = PcRtc`,
`FILE_GUID = 378D7B65-8DA9-4773-B6E4-A47826A833E1`,
`MODULE_TYPE = DXE_RUNTIME_DRIVER` — x86 CMOS RTC, absent from FD11);
libs `PL031RealTimeClockLib`
(`LIBRARY_CLASS = RealTimeClockLib|DXE_RUNTIME_DRIVER`),
`TemplateRealTimeClockLib`, `VirtualRealTimeClockLib` — none is the
DSC-mapped lib (§ above). QcomPkg sweep: `RealTimeClock|GetTime|SetTime`
over `Silicon/Qualcomm/QcomPkg` `*.inf/*.dsc/*.inc/*.fdf` = **0 hits**.

**Hardware path verdict: none.** No PMIC I2C read, no PL031 MMIO, no
PcRtc CMOS in the shipped path — `GetTime` is architecturally-timer
uptime dressed as 2019-01, `SetTime`/wakeup unsupported. (PMICRTC's
ABD→PRTC token path is the *ACPI/Windows* side, never referenced by
this DXE driver.)

## 3. Windows inheritance — UNKNOWN stated plainly

Repo evidence only: `acpi/BDSWIN-AUDIT.md` traces
`BOOTAA64.EFI` → Windows Boot Manager → BCD → winload (§1.3/§4) and
notes the emulated variable store lives in a runtime pool within one
boot session (§3, "any OS runtime writes", "warm reset that keeps
runtime memory"). No BDSWIN token — and no BOOTMGR audit file exists
in-repo — states that EFI runtime services (`GetTime`/`SetTime`) are
called by, preserved for, or visible to the Windows loader/OS
(`ExitBootServices`/`RuntimeServices` GetTime survival: 0 repo
tokens). **Whether the EFI time service survives the OS loader into
Windows: UNKNOWN.** Marked Inference only: the §2 assignment tokens
prove pre-OS installation of RT pointers; OS-side use is not
token-proven anywhere in this repo. No external claim made.

## 4. Windows side recap (PRTC, from prior audits)

- PRTC2: `\_SB.PRTC` `ACPI000E` has **0 named Windows clients** (no
  audit names a driver/class/`.sys`; 0/110 vendor INFs bind it);
  boot-critical **UNKNOWN**.
- PMICRTC: sole Windows time-read token path is PRTC `_GRT` → ABD
  GenericSerialBus I2C slave `0x0002` `FLD0`/`TME1`; PMIC-apps shows
  no time-register read (token-negative, INF+DSL scope).
- SURYACLONE/RTCSURYA: surya pack also **0** RTC INFs (a52sxq clone
  0/23 likewise) — no sister package spec exists either.

## 5. Verdict table

| # | Verdict |
|---|---|
| (a) UEFI time before Windows | **Dead as wall-clock (present but dummy).** `RealTimeClock` `B336F62D-4135-4A55-AE4E-4971BBF0885D` dispatches at AP39 in FD11/FD10, yet `GetTime` = 2019-01-Day0+ + arch-timer uptime and `SetTime` = `EFI_UNSUPPORTED` (Null lib) — no PMIC/PL031/Cmos hardware read; on-device runtime success UNKNOWN (no device test) |
| (b) Windows system time source on A71 | **UNKNOWN.** No proven wall-clock source in-repo: EFI dummy survival unproven (§3), PRTC `_GRT` has no named client (PRTC2), network fallback is RTCFLASH's LOW assertion restated in PRTC2 §4 |
| (c) Alarm wake | **Dead** — PMICRTC: `RtcAlarmSupport`=0 + `_SRT` zeroes `ACT1`/`ACW1` every call (config+DSL confirmed, runtime UNKNOWN); UEFI side agrees: `LibSetWakeupTime` = `EFI_UNSUPPORTED` |

## 6. Harness

`python3 scripts/test-rtc513uefi.py` (stdlib, host-only): live FD11
FV parse (size, sha256 ∈ {current `b6444567…`, DXEPOST-era
`5989059b…`}, 97 FFS, `FvLength` 9232384, `RealTimeClock` row
idx16/GUID/type 0x07/size 73828/PE32 73728, DEPEX
VariableArch+Pcd, APRIORI AP39/73, PE32 strings
`RealTimeClockNull.c`/`InitializeRealTimeClock`/`RtcTimeSettings`);
live source asserts (Basecore INF defines + `RealTimeClock.c` RT
assignments; `SiliciumPkg.dsc.inc:328` Null mapping + `:419`
component; a71Pkg `DXE.inc:18`/`APRIORI.inc:55`; `RealTimeClockNull.c`
2019 dummy + three `EFI_UNSUPPORTED` bodies; QcomPkg 0-hit sweep);
audit-token asserts on this file (incl. GUID
`B336F62D-4135-4A55-AE4E-4971BBF0885D`). Seed: tmp FD copy under
`tmp/phase-rtc513uefi/` with the `RealTimeClock` UI module-name token
flipped (`RealTimeClock`→`RealXimeClock`) in the decompressed inner
FV, recompressed and spliced — the module-name check must FAIL
(normal run asserts this discriminator and self-cleans;
`--seed-only` exits 1, expected). Scratch self-removed; post-cleanup
rerun PASSes. Logs: `logs/phase-rtc513uefi-census.log`,
`phase-rtc513uefi-harness.log`, `phase-rtc513uefi-seed.log`,
`phase-rtc513uefi-harness-postcleanup.log`,
`phase-rtc513uefi-seed-postcleanup.log`, `phase-rtc513uefi-final-check.log`.
