# PRTC2 audit — PRTC ACPI000E driver-evidence residue grep (host-only static)

Lane PRTC2. Sources (read-only): `acpi/merged8/a71-merged8.dsl`
(PRTC :212-269, ABD :70-88), `acpi/INBOX12-AUDIT.md` (§2 PRTC unknown),
`acpi/PEPWIN-AUDIT.md` **present/landed** (§4 PRTC addendum, bounded;
this lane owns the deeper grep either way), `acpi/RTCFLASH-AUDIT.md`,
repo-wide `*.md`/`*.dsl`/`*.py` grep, `vendor/drivers/**.inf`
(110 INFs, UTF-16/UTF-8 decoded; the Mooréa BSP angle in-repo).
No device ops, no git ops, no patches. Scratch `tmp/phase-prtc2/` only,
removed at lane end. Harness `scripts/test-prtc2.py` (stdlib); logs
`logs/phase-prtc2-*.log`.

Census snapshot below taken **before** this audit and
`scripts/test-prtc2.py` existed; re-grepping after they land adds their
own hits. Repo grep scope: 450 `*.md`/`*.dsl`/`*.py` files, excluding
`tmp/`, `.git/`, `vendor/` (vendor INFs counted separately, §3).

## Verdicts (answers first)

| Question | Verdict | Evidence |
|---|---|---|
| DSL device | `\_SB.PRTC`, `_HID "ACPI000E"` Time and Alarm, `_STA 0x0B`, `_DEP {\_SB.PMAP}`; **no** `_CID`/`_SUB`/`_UID`/`_CRS`; transport = ABD GenericSerialBus I2C field, not MMIO/`_CRS` | §1 |
| Windows RTC driver / inbox route named locally | **NONE — 0 named routes.** No audit names a driver, class, or `.sys` for `ACPI000E` | §2 quotes |
| Vendor (Mooréa BSP in-repo) binds PRTC | **0/110 INFs** for `ACPI000E`/`PRTC`/`_GRT`/`_SRT`/`PNP0B00`/`Class = RTC` | §2, §3 |
| RTC-adjacent vendor INF | 1 only: `QcPmicApps7150.inf` (Class `System`, binds **PMAP** `QCOM142F`) carries reg key `RtcAlarmSupport` = 0 — a PMAP subfunction setting, not a PRTC bind. RTC in INF filenames/Models (word): **0** | §3 |
| Boot-critical? | **UNKNOWN** — 0 repo tokens tie UEFI/XBL/SEC time reads to a path bypassing PRTC; sole local support is RTCFLASH's LOW "Not boot-blocking" assertion | §4 |
| Overall driver verdict | **unknown** (unchanged from INBOX12 §2 / PEPWIN §4): no vendor INF, no named inbox class, no `_SUB` → no SEC question, no patch | §2, §4 |

## 1. DSL block full — PRTC (:212-269) + ABD host (:70-88)

Scope: `Device (PRTC)` is `\_SB.PRTC`, PMAP's sibling (PMAP closes
first, RTCFLASH:40-44). Verbatim tokens:

- `Name (_HID, "ACPI000E" /* Time and Alarm Device */)` (:214) — the
  only `_HID`; **no `_CID`, no `_SUB`, no `_UID`, no `_CRS` anywhere in
  the block** (so no SEC/`_SUB` question arises, and no resource
  descriptor — transport is the field below). `PNP0B00` (CMOS RTC)
  **0** in block and in merged8 whole. `RTCFLASH` token **0** in
  merged8 (literal appears only in `extra-rtcflash.dsl` comments).
- `Name (_DEP, Package (0x01) { \_SB.PMAP })` (:215-218).
- `Method (_STA, 0) { Return (0x0B) }` (:219-222).
- `Method (_GCP, 0) { Return (0x04) }` (:224-227) — capabilities;
  bit meanings not decoded in DSL, not claimed here.

ABD I2C device path / field units (:229-239, host :70-88):

- Host region: `\_SB.ABD` `_HID "QCOM1427"` (:76), `OperationRegion
  (ROP1, GenericSerialBus, Zero, 0x0100)` (:79), `_REG` space `0x09`
  gates `AVBL` (:81-87). ABD itself `_DEP {\_SB.PEP0}` (:72-75).
- `Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)` (:229) with
  `Connection (I2cSerialBusV2 (0x0002, ControllerInitiated,
  0x00000000, AddressingMode7Bit, "\\_SB.ABD", 0x00, ResourceConsumer,
  , Exclusive))` (:231-236) — PRTC `_CRS` equivalent is this
  connection descriptor, there is no `_CRS` method/name.
- `AccessAs (BufferAcc, AttribRawBytes (0x18))` (:237); field unit
  `FLD0, 192` (:238) = 192 bits = 24 bytes, matching `0x18`.

`_GRT`/`_SRT` bodies (registers/fields consumed):

| Method | Locals created | Consumes / writes | Returns |
|---|---|---|---|
| `_GRT(0)` (:241-249) | `BUFF` Buffer `0x1A`; `TME1` bit `0x10` len `0x80`, `ACT1` bit `0x90` len `0x20`, `ACW1` bit `0xB0` len `0x20` | `BUFF = FLD0` (read 192-bit field); `ACT1`/`ACW1` created but **unconsumed** | `TME1` only |
| `_SRT(1)` (:251-268) | `BUFF` Buffer `0x32`; `STAT` byte at Zero; same `TME1`/`ACT1`/`ACW1` fields | `ACT1 = Zero`; `TME1 = Arg0`; `ACW1 = Zero`; `BUFF = FLD0 = BUFF` (write back); success iff `STAT != Zero` | `One` on success, else `Zero` |

Notes as written (no semantics invented): `_SRT` zeroes both alarm
fields on every set-time — no distinct alarm-arm method exists in the
block; `_GRT` reads alarm fields into its buffer but returns only
`TME1`. Token counts in merged8 whole: `ACPI000E` **1**, `Device
(PRTC)` **1**, `_GRT` **3** (method def :241, `// _GRT:` comment,
`PRTC._GRT.TME1` return comment :248), `_SRT` **3** (def :251,
comment, `PRTC._SRT.BUFF` comment :261).

## 2. Repo-wide token grep (`*.md`/`*.dsl`/`*.py`, pre-audit snapshot)

Occurrences / files (450 files scanned):

| Token | Occurrences | Files |
|---|---|---|
| `ACPI000E` | 35 | 11 |
| `PRTC` | 82 | 12 |
| `RTCFLASH` | 15 | 5 |
| `_GRT` | 16 | 9 |
| `_SRT` | 16 | 9 |

File lists (occurrences per file):

- `ACPI000E` (11): `acpi/DEVSWEEP-AUDIT.md` 2, `acpi/INBOX12-AUDIT.md` 6,
  `acpi/PEPWIN-AUDIT.md` 5, `acpi/RTCFLASH-AUDIT.md` 5,
  `acpi/extra-rtcflash.dsl` 4, `acpi/merged6/a71-merged6.dsl` 1,
  `acpi/merged7/a71-merged7.dsl` 1, `acpi/merged8/a71-merged8.dsl` 1,
  `scripts/test-inbox12.py` 3, `scripts/test-pepwin.py` 3,
  `scripts/test-rtcflash.py` 4.
- `PRTC` (12): above 11 plus `MERGE2-REPORT.md` 1;
  `acpi/DEVSWEEP-AUDIT.md` 3, `acpi/INBOX12-AUDIT.md` 9,
  `acpi/PEPWIN-AUDIT.md` 8, `acpi/RTCFLASH-AUDIT.md` 19,
  `acpi/extra-rtcflash.dsl` 6, merged6/7/8 DSL 4 each,
  `scripts/test-inbox12.py` 4, `scripts/test-pepwin.py` 5,
  `scripts/test-rtcflash.py` 15.
- `RTCFLASH` (5): `acpi/INBOX12-AUDIT.md` 4, `acpi/PEPWIN-AUDIT.md` 3,
  `acpi/RTCFLASH-AUDIT.md` 2, `acpi/extra-rtcflash.dsl` 2,
  `scripts/test-rtcflash.py` 4.
- `_GRT` / `_SRT` (9 each, identical file set): `acpi/INBOX12-AUDIT.md` 1,
  `acpi/PEPWIN-AUDIT.md` 1, `acpi/RTCFLASH-AUDIT.md` 2,
  `acpi/extra-rtcflash.dsl` 1, merged6/7/8 DSL 3 each,
  `scripts/test-inbox12.py` 1, `scripts/test-pepwin.py` 1.

Vendor INFs (110, decoded): `ACPI000E`/`PRTC`/`RTCFLASH`/`_GRT`/`_SRT`
**0 occurrences, 0 files each**; `PNP0B00` 0; `Class = RTC` 0;
word `\bRTC\b` 0 (see §3 for the one substring false positive).

Any audit naming a Windows RTC driver/inbox route? **None.** The
closest local statements, quoted verbatim:

- `acpi/RTCFLASH-AUDIT.md`:130-133: "Whether Windows binds `ACPI000E`
  via an inbox driver cannot be proven from BSP/sister evidence
  alone; the claim made here is only that both sisters and merged6
  ship PRTC identically with no BSP INF, i.e. no BSP-side RTC device
  remains to add."
- `acpi/PEPWIN-AUDIT.md`:123-130 (§4, landed): "`Class = RTC` 0 hits
  in audits and INFs; no local file names an inbox RTC driver/class."
  … verdict "**UNKNOWN** (inbox class unproven from repo; no vendor
  INF, no `_SUB`, so no SEC question)."
- `acpi/INBOX12-AUDIT.md` §2: verdict **unknown** — "no local named
  inbox class, and no proof an external driver is needed."

Corroborating grep: `RTC.sys` / `w32time` / time-service driver
patterns over `*.md`/`*.dsl`/`*.py` → **0 true hits** (only unrelated
`EfiRuntimeServices*` enum tokens). Driver evidence therefore stays
**NONE named** at every level searched this lane.

## 3. Mooréa/BSP source angle — vendor INFs, Class=System, RTC-adjacent

- INF **filenames** containing `RTC`: **0/110**.
- INF **Models lines** containing word `RTC`: **0**. Substring-only
  false positives (not Models RTC binds): `WDMPORTCLS.CopyFilesOnly`
  (`qcadcm7150.inf`:101) and `CatalogFile = qcaudminiportCLS_Extension7150.cat`
  (audio extension INF:17); remaining case-insensitive `RTC`
  substrings are `PortCls`/`UartClass`/`PortConnection` identifiers
  plus the one true adjacent hit, `RtcAlarm` below. The 29 `REALTIME` hits are
  `%KSCATEGORY_REALTIME%` audio interfaces in
  `qcaudminiport_Base7150.inf` — excluded, not an RTC class
  (PEPWIN §4 agrees).
- `Class = System` census: **57/110** case-insensitive
  (`System`×35 + `SYSTEM`×22); no `RTC` class anywhere.

RTC-adjacent Class=System INFs (exhaustive hit list):

1. `vendor/drivers/Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf` —
   `Class = System` (:14); binds **PMAP**, not PRTC:
   `ACPI\QCOM142F` ×1 (:42) + `ACPI\VEN_QCOM&DEV_142F` ×1 (:43);
   sole RTC-adjacent token in any vendor INF:
   `HKR, RtcAlarm, "RtcAlarmSupport", %REG_DWORD%, 0` (:58).
   Per RTCFLASH:74-77 these are "PMAP-driver subfunction settings,
   not separate RTC/flash ACPI devices" — value `0` as shipped;
   no `ACPI000E`/`PRTC` token in the file.
2. Transport parent (not RTC): `vendor/drivers/Drivers/SOC/ACPI/qcabd.inf` —
   `Class = System` (:16), binds `ACPI\QCOM1427` (:38, the ABD device
   hosting PRTC's `ROP1` field), service `qcABD` →
   `%13%\qcabd.sys` (:63, :71). No RTC token; it proves the field's
   host bus has a vendor driver, not that PRTC itself binds.

Mooréa/BSP verdict: **0-hit record for any RTC Models bind**,
with the single `RtcAlarmSupport` PMAP subkey above as the only
RTC-named residue.

## 4. Impact verdict (honest evidence level)

- **Boot-critical: UNKNOWN.** Repo `*.md` grep finds **0 tokens**
  linking UEFI/XBL/SEC firmware time reads to a path that bypasses
  `\_SB.PRTC` (patterns `UEFI…RTC/time`, `XBL…RTC`, `RTCUEFI/XBL/SEC`
  → no true hits), so the "UEFI reads via XBL/SEC, not this device"
  route is **unproven locally — UNKNOWN, not asserted**. The only
  local support is RTCFLASH:89's assertion "Not boot-blocking
  (sisters ship the same device)" — LOW evidence (sister parity, no
  device test); PRTC presence in merged8 is therefore kept, and no
  boot claim is made beyond that.
- **Windows time-keeping:** if no inbox driver binds `ACPI000E`
  (unproven either way, §2), `_GRT`/`_SRT` are never invoked from
  Windows and PRTC wall-clock get/set is dead; RTCFLASH:89 asserts
  "Windows Time falls back to network sync only" in that failure
  mode — LOW–MEDIUM (assertion, no live Windows test in repo).
- **Alarm wake:** unproven/dead if unbound — `_SRT` zeroes
  `ACT1`/`ACW1` on every call and no alarm-arm method exists in the
  block; RTCFLASH:89 asserts "RTC alarm wake dead" when the
  ABD/PEP0 region fails. Evidence LOW; no wake-path token anywhere
  in merged8 names a consumer of `ACT1`/`ACW1`.

## 5. Harness

`python3 scripts/test-prtc2.py` (stdlib): live merged8 asserts —
PRTC slice tokens (`ACPI000E`, `_DEP PMAP`, `_STA 0x0B`, `_GCP 0x04`,
ABD `ROP1` field `I2cSerialBusV2 0x0002`/`AttribRawBytes (0x18)`/
`FLD0,   192`, `_GRT`/`_SRT` field offsets and bodies) and absences
(no `_CRS`/`_UID`/`_CID`/`_SUB`/`PNP0B00`/`RTCFLASH` in block;
`ACPI000E`×1, `_GRT`×3, `_SRT`×3 whole-DSL); ABD host region/
`_REG 0x09`. Vendor live scan: 110 INFs, 0 tokens above, word-RTC
and RTC-filename/Models 0, `Class = System` 57, `QcPmicApps7150.inf`
`QCOM142F` binds + `RtcAlarmSupport`, `qcabd.inf` `QCOM1427` +
`qcabd.sys`. Audit-token asserts on this file (incl. `ACBPI000E`,
the seed token). Seed: tmp DSL copy under `tmp/phase-prtc2/seed/`
with `ACPI000E`→`ACBPI000E` must FAIL the PRTC checks (normal run
asserts this; `--seed-only` exits 1, expected). Scratch
self-removed. Logs: `logs/phase-prtc2-census.log`,
`phase-prtc2-harness.log`, `phase-prtc2-seed.log`,
`phase-prtc2-harness-postcleanup.log`,
`phase-prtc2-seed-postcleanup.log`, `phase-prtc2-final-check.log`.
