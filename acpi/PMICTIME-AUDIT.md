# PMICTIME audit — qcpmicapps7150 + vendor PMIC INF time/alarm key census (host-only static)

Lane PMICTIME. Sources (read-only): `acpi/RTCUEFI-AUDIT.md` (`RealTimeClock`
Null lib, `GetTime` dummy 2019-01-Day0+uptime, `SetTime`/`SetWakeupTime`
`EFI_UNSUPPORTED`), `acpi/PMICRTC-AUDIT.md` (`RtcAlarmSupport`=0 via
AddReg `[Pmic_HW_Reg_Base]`/`[PMIC_Inst.NT.HW]`; time-read PRTC→ABD only
per DSL), `acpi/PRTC2-AUDIT.md` (ABD I2C 0x2 `FLD0`-192, `_GRT`→`TME1`);
live census this lane over `vendor/drivers/**/*.inf` (110 INFs, UTF-16/UTF-8
decoded), `qcpmicapps7150.sys` strings + PE header (stdlib `struct`),
`acpi/merged8/a71-merged8.dsl` ABD-field scopes only. No device ops, no git
ops, no patches. Scratch `tmp/phase-pmictime/` only, removed at lane end.
Harness `scripts/test-pmictime.py` (stdlib); logs `logs/phase-pmictime-*.log`.

## Verdicts (answers first)

| # | Question | Verdict | Evidence |
|---|---|---|---|
| a | PMIC-apps internal RTC read? | **Alarm-support key: YES token. Wall-clock time read: NO token.** INF sole time/alarm key is `RtcAlarmSupport`=0; `.sys` UTF-16 (`strings -e l`) carries `RtcAlarm`/`RTCInfo`/`RtcAlarmSupport`, ASCII `time` hits are cert timestamps only, INF `Time`/`TimeSync`/`TimeDate`/`Daylight` = 0 files | §1–§2 |
| b | Inbox timebroker without client? | **UNKNOWN — no local evidence.** `timebroker` 0 hits repo md/py/dsl/inf; `w32time` only the PRTC2 negative statement. No named inbox route for `ACPI000E` (PRTC2, unchanged) | §4 |
| c | Network only? | **LOW assertion only** (RTCFLASH via PRTC2 §4: "Windows Time falls back to network sync only"); no live Windows test in repo. Sole proven token path remains PRTC `_GRT`→ABD, unbound-by-named-client | §4 |
| alarm | Alarm wake | **Dead confirmed at config+DSL+UEFI level; runtime UNKNOWN** — `RtcAlarmSupport`=0 + `_SRT` zeroes `ACT1`/`ACW1` every call + UEFI `LibSetWakeupTime` = `EFI_UNSUPPORTED` | §4 |

## 1. INF census — 110 vendor INFs, case-insensitive tokens

Live census `logs/phase-pmictime-census.log` (decoded UTF-16/UTF-8):

| Token | Files | Occurrences | Files (verbatim lines in census log) |
|---|---|---|---|
| `RtcAlarm` | 1 | 2 | `vendor/drivers/Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf` |
| `TimeSync` | 0 | 0 | — |
| `RealTime` | 1 | 29 | `vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf` — all 29 are `%KSCATEGORY_REALTIME%` audio `AddInterface` lines (+ `KSCATEGORY_REALTIME = "{EB115FFC-10C8-4964-831D-6DCB02E6F23F}"`), 28 interface lines + 1 GUID def; excluded, not an RTC class |
| `RTC` | 4 | 12 | `QcPmicApps7150.inf` ×2 (true hit, below); `qcadcm7150.inf` ×2 (`PortCls`, `WDMPORTCLS.CopyFilesOnly` — substring false positives); `qcuart7150.inf` ×2 (`"UartClass"`); `qcaudminiport_Extension7150.inf` ×6 (`qcaudminiportCLS_Extension7150.cat`, `PortConnection` ×5) |
| `Alarm` | 1 | 2 | `QcPmicApps7150.inf` (same line as `RtcAlarm`) |
| `TimeDate` | 0 | 0 | — |
| `Daylight` | 0 | 0 | — |

Verbatim true-hit line (only `RtcAlarm`/`Alarm`/true-`RTC` line in tree):

```ini
HKR, RtcAlarm,               "RtcAlarmSupport",       %REG_DWORD%, 0
```

### 1.1 QcPmicApps7150.inf full key block — every `*_support`/`Time` key

Installed via `[PMIC_Inst.NT.HW]` (:50-51) `Addreg = PMICAPPACL,
Pmic_HW_Reg_Base`. Full `[Pmic_HW_Reg_Base]` block verbatim (:57-72;
PMICRTC quoted :57-66, this lane extends to block end):

```ini
[Pmic_HW_Reg_Base]
HKR, RtcAlarm,               "RtcAlarmSupport",       %REG_DWORD%, 0
HKR, WledFault,              "MaxIrqRetries",         %REG_DWORD%, 5
HKR, WledFault,              "RetryFreq",             %REG_DWORD%, 500
HKR, IbbLabFault,            "MaxIrqRetries",         %REG_DWORD%, 5
HKR, IbbLabFault,            "RetryFreq",             %REG_DWORD%, 500
HKR, FlashCurrentPrediction, "bFCPEnabled",           %REG_DWORD%, 0
HKR, FlashCurrentPrediction, "VoltTolerance",         %REG_DWORD%, 50
HKR, FlashCurrentPrediction, "TraceResistance",       %REG_DWORD%, 50
HKR, FlashCurrentPrediction, "BobEfficiency",         %REG_DWORD%, 90
HKR, FlashCurrentPrediction, "MaxBattCurrent",        %REG_DWORD%, 4500
HKR, FlashCurrentPrediction, "MaxLedVoltage",         %REG_DWORD%, 3500
HKR, FlashCurrentPrediction, "MinBobVoltage",         %REG_DWORD%, 3300
HKR, FlashCurrentPrediction, "DefaultSysResistance",  %REG_DWORD%, 20
HKR, FlashCurrentPrediction, "ChgrMitigationMaxTemp", %REG_DWORD%, 80
HKR, FlashCurrentPrediction, "DbgBoardFlashCurrent",  %REG_DWORD%, 2000
```

- Every `*support*` key in file: **1** — `"RtcAlarmSupport"` (:58) only.
- Every `Time` key (case-insensitive `time` substring): **0 lines**.
  No `TimeSync`, `TimeDate`, `Daylight`, no time-register/offset key.
  Neighbours are unrelated PMAP subfunction tunables (`WledFault` ×2,
  `IbbLabFault` ×2, `FlashCurrentPrediction` ×10).
- Bind context (PMICRTC §1, restated): `Class = System` (:14),
  `%DeviceDesc% = PMIC_Inst, ACPI\QCOM142F` (:42) +\ `ACPI\VEN_QCOM&DEV_142F`
  (:43), service `qcpmicapps` → `ServiceBinary = %13%\qcpmicapps7150.sys`
  (:82/:89), `SEC07150` 0 in INF. Binds PMAP only, never PRTC.

## 2. qcpmicapps7150.sys strings + PE header (read-only)

Present: `vendor/drivers/Drivers/SOC/PMIC/Apps/QcPmicApps7150.sys`,
62,720 B. PE header (stdlib `struct`, record only): `MZ`, `e_lfanew` =
`0xe8`, signature `PE\0\0`, `machine` = `0xaa64` (ARM64), 8 sections,
optional-header magic `0x20b` (PE32+), `chars` = `0x0022`.

`strings -a` / `strings -a -e l` (GNU strings, read-only; cap 40 lines —
all hits listed, 19 total):

| Encoding | `rtc` lines | `time` lines | `alarm` lines |
|---|---|---|---|
| ASCII (`strings -a`) | 0 | 16 | 0 |
| UTF-16LE (`strings -a -e l`) | 3 | 0 | 2 |

UTF-16LE hits (verbatim, complete):

```
RtcAlarm
RTCInfo
RtcAlarmSupport
```

ASCII hits (verbatim list, complete): 16 lines, **all** authenticode cert
chain — `DigiCert Trusted G4 RSA4096 SHA256 TimeStamping CA`,
`DigiCert Timestamp 2024`, `http://crl3.digicert.com/...TimeStampingCA.crl`,
`http://cacerts.digicert.com/...TimeStampingCA.crt`,
`Microsoft Time-Stamp Service` / `Microsoft Time-Stamp PCA 2010` (+ CRL/cert
URLs). No ASCII `RtcAlarm` (registry names stored wide), no driver
time/alarm string. Full list in census log.

- **Reader upgrade:** PMICRTC §2 reader was Inference (binary not inspected).
  Binary now token-proven to reference the key names `RtcAlarm` /
  `RtcAlarmSupport` (UTF-16) — consistent with `qcpmicapps7150.sys` opening
  its own PMAP device parameters and gating the alarm subfunction at value
  0 — but runtime gating/effect remains **Inference/UNKNOWN** (strings prove
  name reference, not execution). `RTCInfo` is a further RTC-named wide
  string; shape/semantics not decoded here, no time-read claim made from it.
- **Time read:** UTF-16 `time` = 0 lines; ASCII `time` = cert only. No
  wall-clock register/offset token in binary strings. (Negative is scoped
  to strings+INF+DSL tokens; a private numeric-register read would leave
  no string token.)

## 3. DSL side — ABD slave 0x02 fields outside PRTC (new angle only)

Merged8 ABD/PRTC/PMAP blocks already proven (PMICRTC §§1–3); only new
angle checked: any other scope referencing ABD slave 0x02 `FLD*` fields.

Live counts (`acpi/merged8/a71-merged8.dsl`, 3,679 lines):

| Item | Count / lines |
|---|---|
| `Field (\_SB.ABD.ROP1, ...)` declarations | **2** — PRTC `:229`, PEP0 `:2418` |
| `I2cSerialBusV2 (0x0002` (slave 0x02) | **1** — PRTC `:232` only |
| `I2cSerialBusV2 (0x0001` (slave 0x01) | 1 — PEP0 `:2421` |
| `FLD*` field-unit declarations | 2 — `FLD0,   192` (PRTC `:238`), `FLD0,   168` (PEP0 `:2427`) |
| `FLD0` code uses outside PRTC block (:212-269) | **0** — outside hits are PEP0 declaration `:2427` + comments `:2390`/`:2391`/`:2411`/`:2487` only |

**Other scopes referencing ABD slave 0x02: NONE.** Sole non-PRTC ABD-field
scope is `Scope (\_SB.PEP0)` (`:2416-2429`): same `\_SB.ABD.ROP1` host,
slave `0x0001` ≠ `0x02`, `AttribRawBytes (0x15)`, `FLD0,   168` — shared ROP1
host by design, distinct field scope (`PEP0.FLD0` vs `PRTC.FLD0`), **no
slave-0x02 consumer outside PRTC**, and `PEP0.FLD0` itself has 0 code
consumers in DSL (declaration only, inert per `:2411` comment). ABD host
region itself: `Device (ABD)` (`:70-88`), `QCOM1427`, `ROP1`
GenericSerialBus — binder `qcabd.inf` (PMICRTC §3, unchanged).

## 4. Verdict table — Windows time path candidates + alarm

| Candidate | Verdict | Evidence level |
|---|---|---|
| (a) PMIC-apps internal RTC read | **Split: alarm-support read YES (token); wall-clock time read NO (token-negative).** INF: sole `*_support`/`Time` hit is `RtcAlarmSupport`=0, `Time` 0 lines (§1.1). Binary: wide `RtcAlarm`/`RTCInfo`/`RtcAlarmSupport` present, wide `time` 0, ASCII `time` cert-only (§2). No time-register read token at INF, strings, or DSL scope (PMAP slice `RTC`/`Alarm`/`Field`/`OperationRegion`/SerialBus all 0, PMICRTC §1) | YES-token (alarm key ref) / NO-token (time read, scoped negative) |
| (b) Inbox timebroker without client | **UNKNOWN — 0 local evidence.** `timebroker` substring 0 hits over repo `*.md`/`*.py`/`*.dsl`/`*.inf`; `w32time` sole hit is PRTC2's negative corroborating grep. No audit names an inbox driver/class/`.sys` for `ACPI000E`; 0/110 vendor INFs bind it (PRTC2 §§2–3, unchanged) | NONE named / UNKNOWN |
| (c) Network only | **LOW assertion only.** RTCFLASH "Windows Time falls back to network sync only" via PRTC2 §4 — sister-parity assertion, no live Windows test in repo. Not proven; stated as fallback hypothesis only | LOW |
| Alarm | **Dead confirmed at config+DSL+UEFI level; end-to-end runtime UNKNOWN.** INF `RtcAlarmSupport`=0 (HIGH config; runtime gating Inference §2); DSL `_SRT` zeroes `ACT1`/`ACW1` every call, no arm method (HIGH construction); UEFI Null lib `LibSetWakeupTime` = `EFI_UNSUPPORTED` (RTCUEFI §2). Runtime wake additionally needs an `ACPI000E` client — none named (§4b) | Confirmed (config+DSL+UEFI) / UNKNOWN (runtime) |

UEFI context (restated, RTCUEFI): `RealTimeClock` DXE_RUNTIME_DRIVER is
present+dispatched but linked Null lib makes `GetTime` = dummy
2019-01-Day0+uptime, `SetTime`/`SetWakeupTime` = `EFI_UNSUPPORTED` — dead
as wall-clock on both sides of the boot boundary. Sole DSL token path to
PMIC RTC time remains PRTC `_GRT`→ABD slave 0x02 `FLD0`/`TME1` (HIGH DSL
tokens, no named Windows client); §3 adds: no other scope touches slave
0x02, and PMIC-apps shows no internal time-read token to fill the gap.

One-line verdict: **Vendor-wide the only time/alarm token is PMAP's
`RtcAlarmSupport`=0 (binary-referenced by qcpmicapps7150.sys, runtime
effect Inference) — no PMIC-apps wall-clock read token exists; with no
named `ACPI000E` client (timebroker/w32time 0 local hits) Windows time
rides the unproven PRTC→ABD path or the LOW network-fallback assertion,
and alarm is dead at config+DSL+UEFI level.**

## 5. Harness

`python3 scripts/test-pmictime.py` (stdlib, host-only): live vendor INF
census asserts (110 INFs; per-token file/occurrence counts for
`RtcAlarm`/`TimeSync`/`RealTime`/`RTC`/`Alarm`/`TimeDate`/`Daylight`;
`QcPmicApps7150.inf` full `[Pmic_HW_Reg_Base]` block verbatim incl.
`FlashCurrentPrediction` ×10 neighbours, sole `*support*` hit, `Time`
0-line assert, PMAP bind/service tokens); live `.sys` asserts (PE
`machine`=`0xaa64`/PE32+/`e_lfanew`=`0xe8` via `struct`; stdlib wide-string
extraction: `RtcAlarm`/`RTCInfo`/`RtcAlarmSupport` present, wide `time`
count 0, ASCII `rtc`/`alarm` count 0, ASCII `time` lines all cert-chain);
live merged8 ABD asserts (2× `Field (\_SB.ABD.ROP1`, 1× slave `0x0002`
PRTC-only, `FLD0,   192`/`FLD0,   168`, PEP0 `Scope` slave `0x0001`, 0
slave-0x02 scopes outside PRTC, 0 `FLD0` code uses outside PRTC+PEP0-decl);
audit-token asserts on this file. Seed: tmp INF copy under
`tmp/phase-pmictime/seed/` with `RtcAlarmSupport` value flipped
`%REG_DWORD%, 0`→`%REG_DWORD%, 1` must FAIL the INF checks (normal run
asserts this discriminator; `--seed-only` exits 1, expected). Scratch
self-removed; post-cleanup rerun PASSes. Logs:
`logs/phase-pmictime-census.log`, `phase-pmictime-harness.log`,
`phase-pmictime-seed.log`, `phase-pmictime-harness-postcleanup.log`,
`phase-pmictime-seed-postcleanup.log`, `phase-pmictime-final-check.log`.
