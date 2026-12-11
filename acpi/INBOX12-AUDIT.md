# INBOX12 audit — verdict for 12 unbound-vendor merged8 devices (host-only static)

Lane INBOX12. Sources (read-only): `acpi/merged8/a71-merged8.dsl`,
`vendor/drivers/**.inf` (110 INFs, decoded UTF-16/UTF-8), `acpi/DEVSWEEP-AUDIT.md`
(95 scopes / 89 HID / 72 distinct / 58 `_SUB`; bound 74; unbound-vendor 12),
`acpi/PWRBTN-AUDIT.md`, `acpi/RTCFLASH-AUDIT.md`, `acpi/SDSLOT-AUDIT.md`.
No device ops, no git ops, no patches. Scratch `tmp/phase-inbox12/` only,
removed at lane end. Harness `scripts/test-inbox12.py`; logs
`logs/phase-inbox12-*.log`.

External trio (not in the 12, for contrast, per DEVSWEEP §2): TSC1
`STFT556A` on-disk (110th INF `fingertips556a/FingerTipS556A.inf`), SPK1
`TAS256X` absent from vendor, UFS0 `QCOM24A5` absent from vendor.

## Verdicts (answers first)

| Group (scopes) | Verbatim `_HID`/`_CID`/`_SUB` (merged8) | Vendor INF token (110 INFs) | Verdict | Evidence level |
|---|---|---|---|---|
| CPU `CPU0`-`CPU7` (8) | `_HID "ACPI0007"` ×8, no `_CID`, no `_SUB` (:1372-1387) | `ACPI0007` **0** | **inbox-expected (inferred)** | LOW: DEVSWEEP:208 assertion only ("standard ACPI processor ID; inbox class"); no local INF/`Class=` token names a Windows processor driver |
| RTC `PRTC` (1) | `_HID "ACPI000E"`, no `_CID`, no `_SUB` (:212-269) | `ACPI000E`/`PRTC` **0** | **unknown** | NONE locally: RTCFLASH:130-133 explicitly "cannot be proven" from BSP/sister evidence |
| Aggregator `AGR0` (1) | `_HID "ACPI000C"`, no `_CID`, no `_SUB` (:1316-1321) | `ACPI000C`/`AGR0`/`ACPI0006` **0** | **unknown** (no external-driver gap proven) | NONE named locally; in-DSDT consumer `PEP0.NPUR` found in merged8 (:1791-1795) |
| Buttons `BTNS` (1) | `_HID "ACPI0011"`, no `_CID`, `_SUB` alias SEC07150 (:1336-1368) | `ACPI0011`/`BTNS` **0** | **inbox-expected** | MEDIUM: named in-box `HidInterrupt.sys` (PWRBTN:48) consuming `ACPI\ACPI0011` via PM01/QCOM1430 |
| microSD `SDC2` (1) | `_HID "QCOM2466"`, `_CID "PNP0D40"`, `_SUB` alias (:460-484, :1738-1741) | `QCOM2466`/`PNP0D40` **0** | **inbox-expected** | HIGH for bind contract, MEDIUM for runtime: Microsoft Learn SDA contract + sample `sdhc.inx` model `ACPI\PNP0D40` (DSL:1724-1735, SDSLOT:109-111); `sdbus` class name **not** named in any local audit searched (0 hits) — local names are SDA/`sdhc.sys` |

Counts: **inbox-expected 10 scopes (CPU×8 inferred-low, BTNS, SDC2),
unknown 2 scopes (PRTC, AGR0), needs-external-driver 0 proven.**
No vendor INF exists for any group, so no SEC gap exists and no patch
is stated this lane (report only).

## 1. CPU0-CPU7 — `ACPI0007` ×8 (:1372-1387)

Verbatim shape (all eight identical except `_UID`):
`Device (CPU<n>) { Name (_HID, "ACPI0007") Name (_UID, <0..7>) Method (_STA, 0, NotSerialized) { Return (0x0F) } }`
— `_UID` Zero/One/0x02/0x03/0x04/0x05/0x06/0x07; no `_CID`, no `_SUB`,
no `_CRS`, no `_LPI`/`_MAT` (comment :1370-1371: presence only, MADT
from Moorea common APIC table).

Vendor search: `ACPI0007` 0/110 INFs. `Processor` word hits are
registry parameters only (`EnableProcessorManagement` in qcpep,
`SecureProcessor`/`spss`, `ProcessorID` in qcipcrouter) — no Models
token. Vendor `Class=` census has no `Processor` class (System×57,
Extension×21, Camera, Net, HIDClass×2, …). Local evidence for an
inbox processor binding is therefore DEVSWEEP:208 only. Honest
statement: `ACPI0007` is the standard ACPI processor-object ID, so
an inbox processor-class bind is the expected path, but **no local
file proves the class/driver name** — inference, evidence LOW.

## 2. PRTC — full DSL block (:212-269)

What device: a Time and Alarm RTC whose transport is a GenericSerialBus
field, not MMIO. Named objects/registers in scope:

- `Name (_HID, "ACPI000E" /* Time and Alarm Device */)` (:214); no
  `_UID`, `_CID`, `_SUB`, `_CRS`, `PNP0B00` anywhere in the block.
- `Name (_DEP, Package (0x01) { \_SB.PMAP })` (:215-218).
- `Method (_STA, 0) { Return (0x0B) }` (:219-222).
- `Method (_GCP, 0) { Return (0x04) }` (:224-227) — capabilities.
- `Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)` (:229-239) with
  `Connection (I2cSerialBusV2 (0x0002, ControllerInitiated, 0x00000000,
  AddressingMode7Bit, "\\_SB.ABD", 0x00, ResourceConsumer, , Exclusive))`,
  `AccessAs (BufferAcc, AttribRawBytes (0x18))`, `FLD0, 192` (24 bytes).
  Host region is `\_SB.ABD.ROP1` (`OperationRegion (ROP1,
  GenericSerialBus, Zero, 0x0100)` :79, `_REG` space 0x09 :81-87).
- `Method (_GRT, 0)` (:241-249): `BUFF` 0x1A bytes, `TME1` at bit
  0x10 len 0x80, `ACT1` at 0x90 len 0x20, `ACW1` at 0xB0 len 0x20;
  `BUFF = FLD0`, returns `TME1`.
- `Method (_SRT, 1)` (:251-268): `BUFF` 0x32 bytes, `STAT` byte 0,
  same TME1/ACT1/ACW1 fields; `ACT1 = Zero`, `TME1 = Arg0`,
  `ACW1 = Zero`, `BUFF = FLD0 = BUFF`; returns One iff `STAT != Zero`.

Vendor token search PRTC/`ACPI000E`: **0/110**. RTCFLASH:73 confirms
0/109 BSP; RTCFLASH:130-133: whether Windows binds `ACPI000E` via an
inbox driver "cannot be proven from BSP/sister evidence alone" —
sisters ship PRTC identically with no BSP INF. Verdict **unknown**:
no local named inbox class, and no proof an external driver is
needed. No `_SUB`, so no SEC question arises.

## 3. AGR0 + BTNS — DSL blocks (:1315-1368)

### AGR0 `ACPI000C` (:1316-1321)

`Device (AGR0) { Name (_HID, "ACPI000C") Name (_PUR, Package (0x02)
{ One, Zero }) Method (_OST, 3, NotSerialized) { \_SB.PEP0.ROST = Arg2 } }`
— comment: "Processor aggregator (sister pattern; `_OST` feeds
`PEP0.ROST`)". No `_UID`/`_CID`/`_SUB`/`_CRS`/`_STA`; not a fixed-power
device and no `ACPI0006` token anywhere (vendor 0, DSL block 0).
In-DSDT consumer: `PEP0.NPUR` (:1791-1795) writes
`\_SB.AGR0._PUR [One] = Arg0` then `Notify (\_SB.AGR0, 0x80)` — AGR0
is fed by PEP0 inside the DSDT, so no external INF consumer is
evidenced. Vendor: `ACPI000C`/`AGR0` 0/110. No local audit names an
inbox driver for `ACPI000C`. Verdict **unknown** (pseudo-device;
nothing proves a missing driver).

### BTNS `ACPI0011` (:1336-1368)

`Name (_HID, "ACPI0011")`, `Alias (\_SB.PSUB, _SUB)` (SEC07150, inert:
no vendor Models in any form), `Name (_UID, Zero)`, `_CRS` with three
`GpioInt` on `\_SB.PM01` in order pin `0x0000` Edge/ActiveBoth/
ExclusiveAndWake/PullDown (power), pin `0x0002` Edge/ActiveLow/
ExclusiveAndWake/PullUp (vol+), pin `0x0001` Edge/ActiveBoth/
Exclusive/PullDown (vol−); `_DSD` UUID `fa6bd625-9ce8-470d-a2c7-b3ca36c4282e`
with controls `{Zero,One,Zero,One,0x0D}`, `{One,Zero,One,One,0x81}`
(power), `{One,One,One,0x0C,0xE9}` (vol+), `{One,0x02,One,0x0C,0xEA}` (vol−).
No `_AEI`/`_Lxx`, no `PNP0C0C/D/E` fixed-power/sleep/lid devices.
Not fixed-power: PWRBTN §3 — FACP fixed-button path is vestigial
(flags/GAS zeroed, HardwareReduced), operative path is BTNS GpioInts
→ `qcpmicgpio7150` (binds PM01 `ACPI\QCOM1430`, confirmed live in
vendor) → in-box `HidInterrupt.sys` for `ACPI\ACPI0011` (PWRBTN:48-49).
Vendor `ACPI0011`/`BTNS` 0/110 — expected under that named inbox
claim. Verdict **inbox-expected**, evidence MEDIUM (named class in
local audit; no Windows binary inspected locally).

## 4. SDC2 microSD — `QCOM2466` / CID `PNP0D40` (:460-484, :1696-1741)

Main block (:460-484): `Name (_DEP, Package (0x02) { \_SB.PEP0,
\_SB.GIO0 })`, `Name (_HID, "QCOM2466")`, `Name (_UID, One)`,
`Name (_CCA, Zero)`, `Alias (\_SB.PSUB, _SUB)`; `_CRS`:
`Memory32Fixed (ReadWrite, 0x08804000, 0x00001000)`, `Interrupt …
{ 236 }`, `Interrupt … { 254 }` (both Level/ActiveHigh/Exclusive),
`GpioInt (Edge, ActiveHigh, Exclusive, PullDefault, 0x0000,
"\\_SB.GIO0", 0x00, ResourceConsumer, ,) { 88 }` (card-detect).
No `_CID` in the main block — it arrives by augmentation:
`Scope (\_SB.SDC2) { Name (_CID, "PNP0D40") }` (:1738-1741, verbatim),
plus `_PRS`/`_SRS` stub scope (:1696-1706).

Vendor INF tokens `PNP0D40` and `QCOM2466`: **0/110** — expected, not
a gap. Evidence (DSL:1724-1735 verbatim summary): no Moorea INF binds
`QCOM2466`; Microsoft Learn "Other ACPI Namespace Objects" (SD host
controllers) documents the inbox SDA-standard contract (vendor `_HID`
+ `_UID` + `_CID PNP0D40` + `_CRS`); sample `sdhc.inx:33` models
`ACPI\PNP0D40`; SDSLOT:127 names inbox `sdhc.sys`. Local audits never
name an `sdbus` class (0 hits) — do not claim it locally.
Runtime caveat (DSL:1733-1735, SDSLOT:126-128): whether the generic
inbox driver tolerates MSM SDCC register/clock behaviour needs a
device test. Verdict **inbox-expected**: bind contract HIGH, runtime
MEDIUM.

## 5. Needs-external-driver count

**0 proven.** Unknown-residual: PRTC (1) + AGR0 (1) = 2 scopes lack
any local named inbox class; absence of a vendor INF alone proves
nothing external is required (all 12 groups are 0-token, including
the two named-inbox groups). No patches this lane: no vendor INF
exists for any group, hence no SEC/`_SUB` gap to patch (BTNS/SDC2
`_SUB` aliases are inert without a Models line).

## 6. Harness

`python3 scripts/test-inbox12.py` (stdlib): live merged8 asserts —
CPU `ACPI0007`×8 with `_UID` 0-7 and `_STA 0x0F`×8; PRTC block tokens
and absences (no `_CRS`/`_UID`/`_CID`/`_SUB`); AGR0 `_PUR`/`_OST`
(+PEP0 `NPUR`) and absences; BTNS `_HID`/`_SUB`/`_UID`, 3 GpioInt pins
[0,2,1], `_DSD` UUID; SDC2 `_HID`/`_UID`/`_CCA`/`_SUB`, `_CRS`
0x08804000/0x1000 + IRQ 236/254 + GpioInt 88, `_PRS`/`_SRS` stub,
`Scope (\_SB.SDC2)` `_CID "PNP0D40"` verbatim ×1. Vendor live scan:
110 INFs, 0 tokens for `ACPI0007`/`ACPI000E`/`ACPI000C`/`ACPI0011`/
`ACPI0006`/`PNP0D40`/`QCOM2466`/`PRTC`/`AGR0`/`BTNS`, no
`Class=Processor`, `QCOM1430` present (BTNS parent), external trio
tokens (`STFT556A` present, `TAS256X`/`QCOM24A5` absent). Audit-token
asserts on this file. Seed: tmp DSL copy under `tmp/phase-inbox12/seed/`
with `ACPI0007`→`ACBPI0007` and `PNP0D40`→`PNP0D41` must FAIL the
checks (normal run asserts this; `--seed-only` exits 1, expected).
Scratch self-removed. Logs: `logs/phase-inbox12-harness.log`,
`phase-inbox12-seed.log`, `phase-inbox12-harness-postcleanup.log`,
`phase-inbox12-seed-postcleanup.log`, `phase-inbox12-census.log`,
`phase-inbox12-final-check.log`.
