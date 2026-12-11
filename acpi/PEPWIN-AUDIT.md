# PEPWIN audit — PEP0 platform-extension bind + AGR0 wake path + PRTC addendum (host-only static)

Lane PEPWIN. Sources (read-only): `acpi/merged8/a71-merged8.dsl`
(PEP0 device :43-68, PEP0 scopes :1788-2031 and :2416-2429, AGR0
:1316-1321, PRTC :212-269), `vendor/drivers/**.inf` (110 INFs,
UTF-16/UTF-8 decoded), `acpi/INBOX12-AUDIT.md`,
`acpi/DEVSWEEP-AUDIT.md`, `acpi/SUBSYS-AUDIT.md` §2 (plain-binds rule),
`acpi/RTCFLASH-AUDIT.md`. No device ops, no git ops. Scratch
`tmp/phase-pepwin/` only, removed at lane end. Harness
`scripts/test-pepwin.py` (stdlib); logs `logs/phase-pepwin-*.log`.

## Verdicts (answers first)

| Question | Verdict | Evidence |
|---|---|---|
| PEP0 bind | **bound-plain** (`ACPI\QCOM1419` ×2 base INFs) + extension `ACPI\VEN_QCOM&DEV_1419` ×1; not SUBSYS-gated, not external-only, not absent | §2 Models verbatim; DEVSWEEP §3 agrees |
| SEC gap / patch | **none proven → NEGATIVE, no patch** | no `&SUBSYS_<other>`-only form for 1419 anywhere; plain present in same INF (§2, §5) |
| AGR0 wake path | PPA chain in-DSDT: `PEP0.NPUR(Arg0)` → `AGR0._PUR[One] = Arg0` + `Notify(AGR0, 0x80)` → `AGR0._OST(Arg2)` → `PEP0.ROST = Arg2` | §3, DSL tokens only; caller of `NPUR` and of `_OST` absent from DSL |
| PRTC | vendor tokens **0**; Windows inbox RTC class **UNKNOWN** from repo only (unchanged from INBOX12) | §4 |

## 1. PEP0 merged8 blocks — verbatim tokens

Device block (:43-68):

- `Name (_HID, "QCOM1419")`, `Name (_CID, "PNP0D80")` — no `_UID`.
- `Method (_SUB, 0, NotSerialized) { Return (\_SB.PSUB) }` — a method,
  not an `Alias` (the only `Method(_SUB)` of the 58 `_SUB` scopes,
  DEVSWEEP §1); `\_SB.PSUB = "SEC07150"` (:35).
- `Method (_CRS, 0, NotSerialized)`: 8 `Interrupt (ResourceConsumer,
  ...)` entries in order `538, 540, 539, 541` (Level/ActiveHigh/
  ExclusiveAndWake ×4), then `37` (Level), `421` (Edge), `64`, `65`
  (Level, Exclusive).
- `Method (GEPT, 0, NotSerialized) { Return (One) }`,
  `Name (ROST, Zero)`.
- `_OSC`: **absent**. `_DSM`: **absent**. No `_STA`/`_UID`/`_DEP` in
  the device block itself.

Scope augmentation `Scope (\_SB.PEP0)` (:1788-2031):

- `Name (_DEP, Package (One) { \_SB.PMIC })`.
- Methods present, in order: `NPUR(1)`, `INTR(0)`, `STND(0)`,
  `CTPM(0)`, `PGDS(0)`, `PPPM(0)`, `PPRR(0)`, `FPMD(0)`, `DPRF(0)`,
  `DMRF(0)`, `MPRF(0)`, `MMRF(0)`, `THTZ(4)`.
- Names: `DCVS`, `PPPP` (Package 0x34), `PRRP` (Package 0x1B),
  `FPDP`, `S2ZN` (Package 0x07); method-local `CTPN`.
- `NPUR` body (:1791-1795), the only AGR0-facing producer:
  `Method (NPUR, 1, NotSerialized) { \_SB.AGR0._PUR [One] = Arg0`
  then `Notify (\_SB.AGR0, 0x80) }`. `NPUR` occurs **once** in the
  whole DSL (this definition; no in-DSL caller token).
- `_OSC` / `_DSM`: absent from this scope too (both slices checked).

Second augmentation `Scope (\_SB.PEP0)` (:2416-2429):
`Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)` with
`I2cSerialBusV2 (0x0001, ..., AddressingMode7Bit, "\\_SB.ABD", 0x00,
ResourceConsumer, , Exclusive)`, `AccessAs (BufferAcc,
AttribRawBytes (0x15))`, `FLD0, 168` — the episode field, distinct
from PRTC's `FLD0, 192` @0x0002/0x18 (:229-239).

PEP0 tokens AGR0 consumes/produces: consumes `\_SB.PEP0.ROST`
(write target of `AGR0._OST`, §3); produced into AGR0 by
`PEP0.NPUR` (`\_SB.AGR0._PUR [One]`, `Notify`). No other
`\_SB.AGR0` / `\_SB.PEP0.ROST` tokens exist in the DSL (×1 each).

## 2. Vendor INF census — pep tokens

Path census (`pep`/`platext`/`pepsubsys`/`platform extension` in INF
path or content, 110 INFs): exactly 3 INFs, all under
`PowerManagement` (Drivers or Extensions). `platext` **0**,
`pepsubsys` **0**, `platform extension`/`platformextension` **0**
in every INF and path.

| INF (path under `vendor/drivers/`) | Models verbatim (PEP0 line) | `Class=` | Service |
|---|---|---|---|
| `Drivers/SOC/PowerManagement/qcpep.wd7150.inf` | `%PepDevice.DeviceDesc% = Pep_Device, ACPI\QCOM1419` (×1) | `System` | `AddService = qcpep, ..., pep_Service_Inst`; `ServiceBinary = %13%\qcpep7150.sys`; CopyFiles `qcpep7150.sys` |
| `Drivers/SOC/PowerManagement/qcpep.wp7150.inf` | `%PepDevice.DeviceDesc% = Pep_Device, ACPI\QCOM1419` (×1) | `System` | same: `qcpep` / `%13%\qcpep7150.sys` |
| `Extensions/PowerManagement/qcpepextension7150.inf` | `%PEP.DeviceDesc% = DeviceExtension_Install, ACPI\VEN_QCOM&DEV_1419` (×1) | `Extension` | none (no `AddService`/`ServiceBinary`); `AddComponent = PPM_SoftwareComponent`; `ComponentIds = VID_QCOM&PID_1419&SID_0001` |

Global 1419 checks (110 INFs): `SUBSYS` **0** in all three files;
`VEN_QCOM&DEV_1419&SUBSYS` **0**; any `1419…SUBSYS` / `SUBSYS…1419`
token **0**; `PNP0D80` **0** (CID unused by vendor; plain HID is
the bind). The two base INFs carry the same `Pep_Device` install
section for all their Models lines (1419 plus TSENS/ADC/BCL ids,
incl. the TZ ids DEVSWEEP binds through them).

**PEP0 bound verdict: bound-plain.** `ACPI\QCOM1419` plain Models
line in both base INFs (Class `System`, service `qcpep` →
`qcpep7150.sys`). Per SUBSYS-AUDIT §2 / DEVSWEEP §3 definitions,
a plain line in the same INF binds an `_HID`+`_SUB SEC07150`
device; SUBSYS-gated-missing requires the HID to exist *only* as
`&SUBSYS_<other>` with no plain/VEN-SEC/CID/REV form — the exact
opposite of this census (plain ×2, VEN-plain extension ×1,
`&SUBSYS_` ×0). Whether the extension's PPM component ranks
differently under SEC07150 is unproven locally and is not a
proven SEC gap (§5).

## 3. AGR0 wake path (PEP0 `NPUR` → AGR0 `_PUR`/`_OST`, DSL tokens only)

`PEP0.NPUR(Arg0)` (:1791-1795) writes `\_SB.AGR0._PUR [One] = Arg0`
(index `One` of the `Package (0x02) { One, Zero }` at :1319, initial
value `Zero`) and issues `Notify (\_SB.AGR0, 0x80)`; AGR0 (:1316-1321:
`_HID "ACPI000C"`, `_PUR`, `_OST` only — no `_UID`/`_CID`/`_SUB`/
`_CRS`/`_STA`) then, when its `_OST(3)` is invoked, executes
`\_SB.PEP0.ROST = Arg2` (:1320) into the `Name (ROST, Zero)` (:67)
in the PEP0 device block; no caller of `NPUR` and no caller of
`AGR0._OST` appears anywhere in the DSL, so both invocation edges
are outside-DSL by token absence, not by named token.

## 4. PRTC addendum (bounded)

DSL block (:212-269, unchanged): `_HID "ACPI000E"`, `_DEP {\_SB.PMAP}`,
`_STA 0x0B`, `_GCP 0x04`, `Field (\_SB.ABD.ROP1, ...)` I2C
`0x0002`/`AttribRawBytes (0x18)`/`FLD0, 192`, `_GRT(0)` returning
`TME1`, `_SRT(1)` writing `BUFF = FLD0 = BUFF`; no `_UID`/`_CID`/
`_SUB`/`_CRS`/`PNP0B00` in the block.

Vendor INF tokens (110 INFs): `ACPI000E` **0**, `PRTC` **0**,
word `RTC` **0**, `PNP0B00` **0**, `Class = RTC` **0** (vendor
Class census: System×57, Extension×21, Camera, Net, HIDClass×2, …
— no RTC class). The 29 raw `REALTIME` hits are
`%KSCATEGORY_REALTIME%` audio interfaces in
`qcaudminiport_Base7150.inf` — not an RTC class, excluded.

Windows inbox RTC-class evidence **from repo only**: grep of the
repo audits/reports finds `ACPI000E` only in `DEVSWEEP-AUDIT.md`,
`INBOX12-AUDIT.md`, `RTCFLASH-AUDIT.md`; `Class = RTC` 0 hits in
audits and INFs; no local file names an inbox RTC driver/class.
`RTCFLASH-AUDIT.md`:130-133 states inbox binding of `ACPI000E`
"cannot be proven from BSP/sister evidence alone". Verdict:
**UNKNOWN** (inbox class unproven from repo; no vendor INF, no
`_SUB`, so no SEC question). This matches INBOX12 §2 exactly.

## 5. Patch decision — NEGATIVE

No `patches/pepwin-subsys-fix.patch` is created. Condition was:
an INF exists with a *proven* SEC gap (HID present only in
`&SUBSYS_<other>` form, no plain/VEN-SEC/CID/REV fallback — the
BSP SUBSYS-only pattern, cf. BT 1471). For DEV_1419 the census
shows the inverse: plain `ACPI\QCOM1419` in both base INFs and a
VEN-plain (no-`SUBSYS`) extension line, with zero `SUBSYS` tokens
of any value. Adding `&SUBSYS_SEC07150` lines would be
ranking-only speculation, not a proven gap fix. Report only.

## 6. Harness

`python3 scripts/test-pepwin.py` (stdlib): live DSL asserts —
PEP0 device `_HID QCOM1419`/`_CID PNP0D80`/`_SUB` method/`_CRS`
IRQ list `[538,540,539,541,37,421,64,65]` with ×4
ExclusiveAndWake/`GEPT`/`ROST`, methods list per slice, `_OSC`/
`_DSM` absent in both PEP0 slices, scope method list, `NPUR`
write+notify tokens (×1), second-scope `FLD0, 168` @0x0001/0x15,
AGR0 `_PUR`/`_OST` tokens + absences, PRTC tokens + absences.
Vendor live scan: 110 INFs; wd/wp plain ×1 each with
`Class = System`, `AddService = qcpep`, `%13%\qcpep7150.sys`;
extension VEN ×1 with `Class = Extension`,
`VID_QCOM&PID_1419&SID_0001`, no service binary; global 0-tokens
(`platext`, `pepsubsys`, `PNP0D80`, `DEV_1419&SUBSYS`, `ACPI000E`,
`ACPI000C`, `PRTC`, `PNP0B00`, word `RTC`, `Class = RTC`). Audit
token asserts on this file. Seed: tmp copies under
`tmp/phase-pepwin/seed/` (DSL + qcpep.wd INF) with
`QCOM1419`→`QCOM9999` must FAIL (normal run asserts this;
`--seed-only` exits 1, expected). Scratch self-removed. Logs:
`logs/phase-pepwin-census.log`, `phase-pepwin-harness.log`,
`phase-pepwin-seed.log`, `phase-pepwin-harness-postcleanup.log`,
`phase-pepwin-seed-postcleanup.log`, `phase-pepwin-final-check.log`.
