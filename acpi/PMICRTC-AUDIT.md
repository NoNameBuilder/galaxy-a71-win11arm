# PMICRTC audit — PMAP + QcPmicApps7150 RTC-alarm config chain (host-only static)

Lane PMICRTC. Sources (read-only): `acpi/PRTC2-AUDIT.md` (PRTC `_DEP`
PMAP; QcPmicApps7150.inf PMAP `RtcAlarmSupport`=0 sole RTC-adjacent
token; ABD I2C 0x2 FLD0-192), `acpi/DEVSWEEP-AUDIT.md` §3 PMAP snapshot
row (bound-plain), `acpi/merged8/a71-merged8.dsl` PMAP block
:193-210 / PRTC :212-269 / ABD :70-88 / PEP0 ABD field :2416-2429,
`vendor/drivers/Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf` full
(UTF-16, 108 lines), `vendor/drivers/Drivers/SOC/ACPI/qcabd.inf`
(ABD binder, token check only). No device ops, no git ops, no patches.
Scratch `tmp/phase-pmicrtc/` only, removed at lane end. Harness
`scripts/test-pmicrtc.py` (stdlib); logs `logs/phase-pmicrtc-*.log`.

## Verdicts (answers first)

| # | Question | Verdict | Evidence |
|---|---|---|---|
| 1 | PMAP bound? | **YES — bound-plain.** INF Models exact HID match merged8 PMAP `_HID`; DEVSWEEP snapshot row confirmed live | §1 |
| 2 | `RtcAlarmSupport`=0 context + reader | `[Pmic_HW_Reg_Base]` HW AddReg key, value 0 as shipped; 10 lines verbatim §2. Reader by INF-only Inference: `qcpmicapps7150.sys` (service `qcpmicapps`) reading its own PMAP device param — marked Inference, binary not inspected | §2 |
| 3 | ABD I2C 0x2 ownership if alarm disabled + no PRTC client | **Transport: ABD/qcabd. Accessor: PRTC methods only. PMIC-apps/PMAP: dependency (`_DEP`) only, no slave claim.** No PMAP `_CRS` vs ABD/PRTC address conflict | §3 |
| 4 | RTC time path / alarm dead / boot | Time-read token path = PRTC `_GRT` via ABD only; PMIC-apps time-read **token-NEGATIVE** (INF/DSL scope). Alarm dead at ACPI+INF-config level (**confirmed** there); end-to-end Windows wake **UNKNOWN**. Boot impact **UNKNOWN** (LOW sister-parity only) | §4 |

## 1. PMAP bind verdict — confirm (exact HID match, SEC07150, Class/service)

DSL PMAP block (:193-210), sibling of PRTC (PRTC `_DEP {\_SB.PMAP}`
:215-218):

```asl
        Device (PMAP)
        {
            Name (_HID, "QCOM142F")
            Alias (\_SB.PSUB, _SUB)
            Name (_DEP, Package (0x03) { \_SB.PMIC, \_SB.ABD, \_SB.SCM0 })
            Method (_STA, 0, NotSerialized) { Return (0x0B) }
            Method (GEPT, 0, NotSerialized)
            {
                Return (0x02) /* \_SB_.PMAP.GEPT.DATA */
            }
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (RBUF, Buffer (0x02)
                {
                     0x79, 0x00                                       // y.
                })
                Return (RBUF) /* \_SB_.PMAP._CRS.RBUF */
            }        }
```

- `_HID "QCOM142F"` ×1 whole-DSL; `_SUB` is `Alias (\_SB.PSUB, _SUB)`
  resolving to `Name (PSUB, "SEC07150")` (:35) — no literal
  `SEC07150` inside PMAP slice (count 0 there).
- PMAP slice token counts: `I2cSerialBus` 0, `GenericSerialBus` 0,
  `OperationRegion` 0, `Field` 0, `SSBI` 0, `SerialBus` 0, `RTC` 0,
  `Alarm` 0. `_CRS` shape is `Buffer (0x02)` = `{0x79, 0x00}`, returned
  as RBUF — **not** a `ResourceTemplate`, no I2C/MMIO descriptor,
  no slave address, no controller path (contrast PRTC §3).

INF `QcPmicApps7150.inf` Models/Class/service, verbatim lines:

```ini
Class       = System
ClassGuid   = {4d36e97d-e325-11ce-bfc1-08002be10318}
[Qualcomm.NTARM64.10.0...16299]
%DeviceDesc% = PMIC_Inst, ACPI\QCOM142F
%DeviceDesc% = PMIC_Inst, ACPI\VEN_QCOM&DEV_142F
[PMIC_Inst.NT.Services]
AddService = qcpmicapps, %SPSVCINST_ASSOCSERVICE%, PMIC_Service_Inst
ServiceBinary = %13%\qcpmicapps7150.sys
PMICApps.SvcDesc = "Qualcomm(R) Power Management PMIC Apps Device"
DeviceDesc       = "Qualcomm(R) Power Management"
```

(Line nos. in file: Class :14, Models :42/:43, AddService :82,
ServiceBinary :89, Strings :94/:95.)

- **Exact HID match YES:** `ACPI\QCOM142F` (:42) is the plain form of
  DSL `_HID "QCOM142F"`. Second Models line `ACPI\VEN_QCOM&DEV_142F`
  (:43) carries **no** `&SUBSYS_` token.
- **`SEC07150` present in INF? NO — 0 occurrences** in
  `QcPmicApps7150.inf` (case-sensitive; tree-wide SEC07150 lives in
  12 other files per DEVSWEEP §2). Per DEVSWEEP §3 rule / SUBSYS
  plain-binds rule (DEVSWEEP §3 subtype notes: "_SUB only
  ranks/gates SUBSYS-only families; plain binds _SUB devices"),
  plain + VEN-plain bind **despite** DSL `_SUB`=SEC07150 alias —
  verdict **bound-plain**, matching DEVSWEEP §3 snapshot row
  `\_SB.PMAP | QCOM142F | - | yes | bound-plain |
  QcPmicApps7150.inf`. Live re-check this lane agrees; no flip.
- **Sole binder:** case-sensitive `ACPI\QCOM142F` appears in exactly
  1/110 vendor INFs (this file). The only other case-insensitive
  `142f` hits are hex-substring false positives inside a hash string
  in `mcfg_subsys_ext7150.inf` (:875-876), not Models.
- **Class/service:** `Class = System`
  (`{4d36e97d-e325-11ce-bfc1-08002be10318}`); install section
  `PMIC_Inst`; service `qcpmicapps` → `%13%\qcpmicapps7150.sys`,
  DisplayName `%PMICApps.SvcDesc%` = "Qualcomm(R) Power Management
  PMIC Apps Device". INF absences: `ACPI000E` 0, `PRTC` 0,
  `SEC07150` 0, `ABD`/`ROP1`/`GenericSerialBus`/`SSBI`/`_GRT`/`_SRT` 0.
  This INF binds **PMAP only, never PRTC**.

## 2. RtcAlarmSupport=0 context — section, surrounding keys, reader

Installed via HW AddReg: `[PMIC_Inst.NT.HW]` (:50-51)
`Addreg = PMICAPPACL, Pmic_HW_Reg_Base`. The key lives in section
`[Pmic_HW_Reg_Base]` (:57). 10 lines verbatim (:57-66):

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
```

- Shape: `HKR, RtcAlarm, "RtcAlarmSupport", %REG_DWORD%, 0` — a
  DWORD value named `RtcAlarmSupport` under subkey `RtcAlarm` of
  the PMAP device hardware key, value **0** as shipped. Neighbours
  are unrelated PMAP subfunction tunables (`WledFault`,
  `IbbLabFault`, `FlashCurrentPrediction` ×7) — pattern matches
  RTCFLASH/PRTC2: "PMAP-driver subfunction settings, not separate
  RTC/flash ACPI devices".
- Token census in INF: `"RtcAlarmSupport"` ×1; substring `RtcAlarm`
  ×2 (subkey name + value name, same line); case-insensitive `RTC`
  ×2 (same line only). Sole RTC-adjacent token in the file, and (per
  PRTC2 §3 vendor scan) the sole RTC-adjacent token in any of the
  110 vendor INFs.
- **What reads it — INF strings/service only, Inference marked:**
  the only driver component named anywhere in this INF is service
  `qcpmicapps` / binary `qcpmicapps7150.sys`
  (`ServiceBinary = %13%\qcpmicapps7150.sys`, Strings
  `PMICApps.SvcDesc`). **Inference (not token-proven, `.sys` not
  inspected this lane):** `qcpmicapps7150.sys`, as the PMIC_Inst
  driver for the PMAP device node, opens its own device parameters
  subkey `RtcAlarm\RtcAlarmSupport` at start and gates its RTC-alarm
  subfunction off when 0. No other component, service, or section
  in the INF names this key; that negative is token-level HIGH, the
  reader identity is Inference MEDIUM.

## 3. Interaction — PRTC `_SRT` vs disabled alarm; ABD I2C 0x2 ownership; _CRS overlap

PRTC side (PRTC2 §1, re-verified live): `_GRT` reads
`BUFF = FLD0`, returns `TME1` (CreateField bit `0x10` len `0x80`);
`ACT1` bit `0x90` len `0x20` / `ACW1` bit `0xB0` len `0x20` created
but unconsumed there. `_SRT` on every set-time does
`ACT1 = Zero`, `TME1 = Arg0`, `ACW1 = Zero`, `BUFF = FLD0 = BUFF`
(write-back), success iff `STAT != Zero`. No distinct alarm-arm
method exists in the block.

Transport (ABD host :70-88 + PRTC field :229-239):

```asl
            Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)
            {
                Connection (
                    I2cSerialBusV2 (0x0002, ControllerInitiated, 0x00000000,
                        AddressingMode7Bit, "\\_SB.ABD",
                        0x00, ResourceConsumer, , Exclusive,
                        )
                ),
                AccessAs (BufferAcc, AttribRawBytes (0x18)),
                FLD0,   192
```

ABD host: `_HID "QCOM1427"` (:76), `OperationRegion (ROP1,
GenericSerialBus, Zero, 0x0100)` (:79), `_REG` space `0x09` gates
`AVBL` (:81-87), `_DEP {\_SB.PEP0}`. ABD binder `qcabd.inf`:
`Class = System` (:16), `%ABD.DeviceDesc% = ABD_Device,
ACPI\QCOM1427` (:38, bound-plain per DEVSWEEP §3),
`AddService = qcABD` (:63) → `ServiceBinary = %13%\qcabd.sys`
(:71), desc "Qualcomm(R) ACPI Bridge Device" (:82).

Ownership, layered (who owns ABD I2C 0x2 RTC block on Windows if
PMIC-apps alarm support is disabled AND no PRTC client driver):

1. **Wire/transport owner (token): ABD device + qcabd.** PRTC's
   `Connection` names controller `\\_SB.ABD` (slave `0x0002`,
   7-bit, Exclusive) and the region lives on `\_SB.ABD.ROP1`.
   `\_SB.ABD` is a bound-plain vendor device (`qcabd.sys`).
   *Inference:* Windows routes the GenericSerialBus region access
   through that ABD device/driver — the tokens prove binding +
   connection path, not runtime arbitration (no live test here).
2. **ACPI accessor (token): PRTC methods.** Only `_GRT`/`_SRT`
   touch `FLD0` (192 bits) at slave 0x02. With no PRTC client
   driver calling them (PRTC2 §2: no named inbox route, 0/110
   vendor INFs bind `ACPI000E`), the field is **declared but never
   accessed from Windows** — declared ≠ owned-in-use.
3. **PMIC-apps/PMAP (token-negative for the slave): dependency
   only.** PMAP `_DEP { \_SB.PMIC, \_SB.ABD, \_SB.SCM0 }` orders
   PMAP after ABD; PRTC `_DEP {\_SB.PMAP}` orders PRTC after PMAP.
   PMAP declares no `Field`, no `OperationRegion`, no SerialBus
   connection, no RTC/register token (§1 counts). So on INF+DSL
   evidence PMIC-apps does **not** claim or drive slave 0x02; it
   sits in the dependency chain above the transport.

**_CRS overlap check (PMAP `_CRS` vs ABD path ranges): NO conflict
tokens.** PMAP `_CRS` returns raw `Buffer (0x02)` `{0x79, 0x00}` —
no address, no range, no slave, no controller path — so there is
no declared PMAP range to overlap PRTC's slave-0x02 / ABD path.
The only other ABD-region consumer is PEP0's second field
(:2416-2429, `Scope (\_SB.PEP0)`): same `\_SB.ABD.ROP1` host,
`I2cSerialBusV2 (0x0001, ControllerInitiated, ... "\\_SB.ABD" ...
Exclusive)`, `AttribRawBytes (0x15)`, `FLD0,   168`. Slave 0x01 ≠
0x02, field scopes differ (`PRTC.FLD0` vs `PEP0.FLD0`) — shared
ROP1 host by design, **no slave-address conflict**. Whole-DSL
counts backing this: `I2cSerialBusV2 (0x0002` ×1,
`I2cSerialBusV2 (0x0001` ×1, `FLD0,   192` ×1, `FLD0,   168` ×1,
`AttribRawBytes (0x18)` ×1, `AttribRawBytes (0x15)` ×1.

Interaction summary: `_SRT` zeroes `ACT1`/`ACW1` on every call
regardless of the INF flag (DSL has no read of `RtcAlarmSupport` —
ACPI cannot see registry values), and the INF flag 0 disables the
PMAP-side alarm subfunction by Inference (§2). Both switches point
the same way; neither creates an alarm path. If instead a client
did call `_SRT` expecting an armed alarm, the DSL itself clears it.

## 4. Verdict — RTC time read path, alarm dead?, boot impact (evidence-levelled)

| Claim | Level | Basis |
|---|---|---|
| Windows RTC **time-read** token path is PRTC `_GRT` → ABD slave 0x02 `FLD0`/`TME1` | **HIGH (DSL tokens)** | §3 field + `_GRT` body; sole `I2cSerialBusV2 (0x0002` in DSL |
| "PMIC apps reads RTC time regs itself" | **Token-NEGATIVE / unproven** | PMAP slice: `RTC`/`Alarm`/`Field`/`OperationRegion`/SerialBus all 0; INF sole RTC-adjacent token is the alarm-support *flag*, no time-register/offset token. NEGATIVE is scoped to INF+DSL tokens — a private `.sys` read would leave no token here and was not inspected |
| PMIC-apps alarm subfunction disabled as shipped | **HIGH config / MEDIUM effect** | Value 0 verbatim §2 (HIGH); runtime gating by `qcpmicapps7150.sys` is Inference (§2) |
| PRTC alarm dead-on-set | **HIGH (DSL construction)** | `_SRT`: `ACT1 = Zero` + `ACW1 = Zero` every call, no arm method in block |
| Alarm dead confirmed (end-to-end Windows wake)? | **Confirmed at ACPI+INF-config level; UNKNOWN at runtime** | Both switches off (§3 interaction). Runtime wake additionally needs an `ACPI000E` client invoking `_SRT`/`_GRT` — PRTC2 verdict **unknown** (no named inbox class, 0/110 vendor bind). Unbound ⇒ methods never invoked ⇒ alarm never armed; bound-but-flag-off ⇒ PMIC-apps side still off. Either branch: no armed alarm path shown |
| Boot impact of dead alarm / unbound PRTC | **UNKNOWN** | No token ties UEFI/XBL/SEC firmware time reads to PRTC or to `RtcAlarmSupport` (PRTC2 §4: 0 tokens; sole local support RTCFLASH "Not boot-blocking" is LOW sister-parity assertion, no device test). No boot claim made beyond that |

One-line verdict: **PMAP is bound-plain by QcPmicApps7150;
`RtcAlarmSupport`=0 switches the PMAP alarm subfunction off
(reader = qcpmicapps by marked Inference); the ABD/qcabd transport
owns slave 0x02 on paper while PRTC `_GRT`/`_SRT` are its only
token accessor — so Windows time-read rides ABD→PRTC if any client
binds `ACPI000E`, PMIC-apps shows no time-register read path, alarm
is dead at config+DSL level, and boot impact stays UNKNOWN.**

## 5. Harness

`python3 scripts/test-pmicrtc.py` (stdlib): live merged8 asserts —
PMAP slice tokens (`QCOM142F`, PSUB alias, `_DEP {PMIC,ABD,SCM0}`,
`_STA 0x0B`, `GEPT 0x02`, `_CRS Buffer (0x02)` `{0x79, 0x00}`) and
slice absences (SerialBus/GenericSerialBus/OperationRegion/Field/
SSBI/RTC/Alarm/literal SEC07150); PSUB=`SEC07150` whole-DSL; PRTC
tokens (ACPI000E, `_DEP PMAP`, ABD field `I2cSerialBusV2 (0x0002` /
`AttribRawBytes (0x18)` / `FLD0,   192`, `_GRT`/`_SRT` bodies incl.
`ACT1 = Zero`/`ACW1 = Zero`); ABD host (`QCOM1427`, ROP1
GenericSerialBus, `_REG 0x09`); PEP0 second field (`0x0001` /
`AttribRawBytes (0x15)` / `FLD0,   168`) + whole-DSL ×1 counts.
Live INF asserts (UTF-16 decode): `QcPmicApps7150.inf` Class System,
Models `ACPI\QCOM142F` ×1 + `ACPI\VEN_QCOM&DEV_142F` ×1 with no
SUBSYS/SEC07150 (×0), `[PMIC_Inst.NT.HW]` AddReg →
`[Pmic_HW_Reg_Base]` `RtcAlarmSupport` `%REG_DWORD%, 0` + neighbour
keys, service `qcpmicapps` → `qcpmicapps7150.sys` + Strings;
`qcabd.inf` `QCOM1427` + `qcABD`/`qcabd.sys`; vendor sole-binder
scan (`ACPI\QCOM142F` in exactly 1 INF). Audit-token asserts on this
file. Seed: tmp INF copy under `tmp/phase-pmicrtc/seed/` with
`RtcAlarmSupport` value flipped `0`→`%REG_DWORD%, 1` must FAIL the
INF checks (normal run asserts this; `--seed-only` exits 1,
expected). Scratch self-removed. Logs:
`logs/phase-pmicrtc-census.log`, `phase-pmicrtc-harness.log`,
`phase-pmicrtc-seed.log`, `phase-pmicrtc-harness-postcleanup.log`,
`phase-pmicrtc-seed-postcleanup.log`, `phase-pmicrtc-final-check.log`.
