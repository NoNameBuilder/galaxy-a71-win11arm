# Audio _DEP completeness audit — merged8 incl. SPK1 (phase-audiostk)

Lane AUDIOSTK (host-only, no device ops, no git ops, no merged9).
Scratch `tmp/phase-audiostk/` only (merged8 snapshot copied in at lane
start, removed at lane end; harness live+embedded modes cover reruns).
Deliverables: this audit, `acpi/extra-spkdep.dsl` (NEGATIVE zero-scope),
`scripts/test-audiostk.py`, `logs/phase-audiostk-*.log`.

Pins: `acpi/merged8/a71-merged8.dsl` sha256
`4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4`,
3679 lines (matches MERGE8-REPORT.md).

> **Discrepancy flagged:** the lane brief parenthetical "SPK1 emits no
> _DEP" is **false for merged8**. `merged8:911-915` emits
> `Name (_DEP, Package (0x02) { \_SB.GIO0, \_SB.I2C1 })` inside
> `Device (SPK1)` (merged8:906), verbatim from `acpi/extra-taswin.dsl:80-84`.
> TASWIN-AUDIT.md:120 likewise: "`\_SB.SPK1`, _DEP {GIO0, I2C1} (surya
> form minus IC10)". Evidence below follows the files, not the brief.

**Verdict: _DEP sufficient for every present audio-scope device; no
proven missing _DEP breaks binding. Fragment NEGATIVE (zero-scope).**
AUDS has no _DEP and AUDD/AFT1 have no ACPI device — both
harmless-absent (sister form / driver PDOs), detailed per device below.

## 1. Inventory — merged8 audio-scope devices

Live parse of merged8 (comments stripped; `logs/phase-audiostk-inventory.log`):

| Path | _HID | _DEP targets (exact) | _CRS summary | Lines |
|---|---|---|---|---|
| `\_SB.AUDS` | `QCOM14D2` | **ABSENT** | none (header-only + `_UID Zero`) | 2704-2708 |
| `\_SB.ADSP.ADCM.AUDD` | — | — | **no ACPI device present** (also no `ADCM`, no `SLM1`) | absent |
| `\_SB.ARPD` | `QCOM148A` | `{\_SB.ADSP, \_SB.ARPC}` | none | 2655-2664 |
| `\_SB.SPK1` | `TAS256X` | `{\_SB.GIO0, \_SB.I2C1}` | `I2cSerialBusV2 0x004C @0x000186A0 "\\_SB.I2C1"` + `GpioInt` pin `0x0059` (TLMM89) on `\_SB.GIO0` + `GpioIo Shared` pin `0x0008` (TLMM8) on `\_SB.GIO0` | 906-945 (DEP 911-915) |

Upstream context (load-bearing _DEP parents of the endpoint chain):

| Path | _HID | _DEP targets (exact) | _CRS summary | Lines |
|---|---|---|---|---|
| `\_SB.ARPC` | `QCOM1460` | `{\_SB.MMU0, \_SB.GLNK, \_SB.SCM0}` | none | 2566-2571 |
| `\_SB.ADSP` | `QCOM141D` | `{\_SB.PEP0, \_SB.PILC, \_SB.GLNK, \_SB.IPC0, \_SB.RPEN, \_SB.SSDD, \_SB.ARPC}` | `Interrupt Edge/ActiveHigh {0xC2}` (194) | 2576-2591 |
| `\_SB.AFT1` | — | — | **absent** (no AFLT0001 companion; see §2) | absent |

`\_SB.QSM` (`QCOM1420`, _DEP `{GLNK,IPC0,PILC,RPEN}`, Memory32Fixed
0x97F00000/0x600000, merged8:2716-2732) sits in the same AUDS block and
is ADSP service-manager context, not TAS/audio-endpoint scope; its
targets also resolve (not separately verdicted).

## 2. Dependency truth — what must start before endpoints enumerate

**ACPI side (must be present and started): AUDS/ARPC/ADSP/ARPD + SPK1
bus producers.** The endpoint cascade below ADSP is driver-created
PDOs, not ACPI (AUDIO-AUDIT.md:52-57):

> "Sister ACPI containers mirror this tree's enumerators … but carry no
> `_HID`: Windows binds the driver-created PDOs above, not the ACPI
> shells. That is the DEVICE-GAP-AUDIT DEFERRED-BY-DESIGN rationale,
> confirmed here against the Moorea 7150 INFs."

Chain (AUDIO-AUDIT.md:83-96, re-verified against the local Moorea clone
`tmp/phase-drivers2/moorea-pristine/` — bounded walk of
`/home/signalss/a71/tmp*` found no Audio INF clone; this project-local
clone was read-only evidence, `logs/phase-audiostk-moorea-inf.log`):

```
\_SB.ADSP QCOM141D (qcsubsys7150.inf:46,64)
  -> qcsubsys registry PDOs Desktop\0/1 QCOM1410, Desktop\2 QCOM1424
     "Audio Device" (qcsubsys7150.inf:310-335 region; Desktop\2 HKR at
     :328-335 in this clone)
  -> ADSP\QCOM1424 -> qcadcm7150.inf:40 ADCM driver
  -> ADCM PDO -> qcauddev7150.inf:42 ADCM\QCOM1425 (AUDD function)
  -> AUDD PDOs qcauddev7150.inf:43 AUDD\QCOM1437 (MBHC),
     qcaudminiport_Base7150.inf:43,46 AUDD\QCOM142C (MEDIA endpoints)
```

> "endpoints are miniport topologies … bound to the `AUDD\QCOM142C`
> PDO the AUDD driver creates" (AUDIO-AUDIT.md:91-93).

So before Windows audio endpoints enumerate, what must be present is:
the **ADSP ACPI device + qcsubsys child-PDO creation** (gated upstream
by ADSP's own _DEP set), then the ADCM/AUDD **driver** PDOs. An ACPI
`\_SB.ADSP.ADCM.AUDD` container is *not* in that path — no INF binds
ACPI for it (only `AUDD\QCOM142C` PDO binds miniport). ARPD/ARPC are
the ADSP RPC transport/daemon (`qcadsprpcd7150.inf:46,49` plain
`ACPI\QCOM148A`); AUDS is the header-only service device
(`AudioService7150.inf:36` plain `ACPI\QCOM14D2`). SPK1's *stream*
still needs the AUDD endpoint + Q6AFE SECONDARY MI2S data path
(TASWIN-AUDIT.md:198-200), but that is runtime audio routing inside
ADSP firmware, not an ACPI _DEP gating SPK1 binding.

**SPK1 parent question — standalone SPB, no AUDD/ARPD parent (TASWIN-
AUDIT driver description, quoted):**

- Binding/parse: "`OnPrepareHardware` (Device.c:852-987): iterates
  translated resources, takes 1st/2nd `CmResourceTypeConnection`
  serial-I2C as SpbContextA/B and 1st/2nd `CmResourceTypeInterrupt`
  likewise; fails if no I2C or no IRQ." (TASWIN-AUDIT.md:75-79)
- Power: "`OnD0Entry` → `tas256x_load_config` … then `POWER_ACTIVE`.
  No GPIO handling anywhere" (TASWIN-AUDIT.md:82-87), and "the tas
  driver does not need AudFilter to power the amp (D0Entry path
  above) — AudFilter adds stream-synced power cycling only."
  (TASWIN-AUDIT.md:124-128)
- Placement chosen: "`\_SB.SPK1`, _DEP {GIO0, I2C1} (surya form minus
  IC10). miatoll's AFT1 dep impossible — AFT1 omitted"
  (TASWIN-AUDIT.md:120). AFT1 itself "`_DEP`s the AUDD container that
  A71 merged7 deliberately lacks" (TASWIN-AUDIT.md:122-124).

Conclusion: tas256X_win requires only its _CRS producers started —
exactly `\_SB.GIO0` (IRQ/reset GPIOs) and `\_SB.I2C1` (SE0 bus) — both
already in SPK1 _DEP, and both are also the literal controller strings
inside SPK1 _CRS (`"\\_SB.I2C1"`, `"\\_SB.GIO0"`). No sister form deps
SPK1 on AUDD/ARPD: surya `{\_SB.GIO0, \_SB.IC10}`, miatoll adds only
AFT1 (TASWIN-AUDIT.md:106-109). Adding an unsatisfiable AUDD/AFT1 dep
(ACPI targets absent) would *break* enumeration, not fix it.

## 3. Per-device verdicts (incl. _DEP resolution in merged8)

Harness (`scripts/test-audiostk.py`) parses merged8 namespaces and
asserts every audited _DEP target resolves to **exactly one** Device
definition. Live result: all targets below occur once (`\_SB.ADSP`
2576, `\_SB.ARPC` 2566, `\_SB.GIO0` 276, `\_SB.I2C1` 739, `\_SB.PEP0`
43, `\_SB.PILC` 1617, `\_SB.GLNK` 1576, `\_SB.IPC0` 1604, `\_SB.RPEN`
1566, `\_SB.SSDD` 1643, `\_SB.MMU0` 299, `\_SB.SCM0` 121).

| Device | Verdict | Evidence |
|---|---|---|
| `\_SB.AUDS` | **harmless-absent** (no _DEP) | Header-only sister form (AUDIO-AUDIT.md:63 context, merged8:2697-2703); `AudioService7150.inf:36` plain `ACPI\QCOM14D2` NO_DRV service — nothing to gate, no _CRS producers. Adding a _DEP would only risk deferral. |
| `\_SB.ARPD` | **_DEP sufficient** | `_DEP {\_SB.ADSP, \_SB.ARPC}` both resolve once; surya form (AUDIO-AUDIT.md:43,63); binds plain `ACPI\QCOM148A` (`qcadsprpcd7150.inf:46,49`). RPC daemon correctly waits for ADSP/ARPC start. |
| `\_SB.SPK1` | **_DEP sufficient** | `_DEP {\_SB.GIO0, \_SB.I2C1}` == _CRS producers, both resolve once; standalone SPB driver per §2 quotes. Missing AUDD/ARPD/AFT1 deps are harmless-absent extras, not gaps: no sister deps SPK1 on AUDD/ARPD, and AUDD/AFT1 ACPI targets do not exist. |
| `\_SB.ADSP.ADCM.AUDD` (ACPI) | **harmless-absent** | No ACPI device (0 definitions). Null-HID sister containers fail INF match; binding is via qcsubsys→ADCM→AUDD driver PDOs `ADSP\QCOM1424`/`ADCM\QCOM1425`/`AUDD\QCOM142C` (§2). Endpoint enumeration gates on ADSP driver start, not on an ACPI AUDD container. |
| `\_SB.AFT1` (ACPI, AFLT0001) | **harmless-absent** | Omitted by design: miatoll AFT1 _DEPs the absent AUDD container; tas driver powers amp at D0 without AudFilter callback (TASWIN-AUDIT.md:122-128). Follow-on only if stream-synced power wanted *and* AUDD container decision changes. |
| `\_SB.ADSP`, `\_SB.ARPC` (upstream) | **_DEP sufficient** | All 7 + 3 targets resolve exactly once (harness). This is the load-bearing chain for endpoint PDO creation (§2); it is complete in merged8. |

No device earns *missing-target-breaks-enumeration*: every present
_DEP target exists exactly once, and every absent target is absent by
sister/driver design with the binding path documented above.

Notes on sources asked for: `acpi/DEP-AUDIT*.md` does not exist in the
tree and `INVENTORY.md` contains no audio _DEP row (grep `_DEP` = 0);
the merged6-era 89-device chain claim could not be re-verified from a
DEP audit file — verdicts rest on the live merged8 parse plus
AUDIO-AUDIT.md / TASWIN-AUDIT.md / Moorea INFs instead. Speaker
silence risk remains a *driver-build/install* blocker (tas256X_win
source-only, needs adaptation+signing, TASWIN-AUDIT.md:194-205), not
an ACPI _DEP gap.

## 4. Fragment

NEGATIVE (zero-scope): `acpi/extra-spkdep.dsl` defines no device/scope.
Proven-missing-_DEP bar not met — SPK1 already deps its two _CRS
producers, and the only candidate extra targets (AUDD/AFT1) are absent
ACPI objects whose addition would make _DEP unsatisfiable. No iasl
replacement scope needed; harness still compiles live merged8 under
scratch with `iasl -vw 6035` (TAS256X-only suppression) → 0 errors
(`logs/phase-audiostk-iasl.log`).

## Evidence index

- Inventory/parse: `logs/phase-audiostk-inventory.log` (device counts,
  HID/_DEP/_CRS per audited device, target definition lines).
- Moorea INFs: `logs/phase-audiostk-moorea-inf.log` (UTF-16 decoded;
  AudioService7150:36, qcadsprpcd7150:46/49, qcsubsys7150 ADSP +
  Desktop\2 QCOM1424, qcadcm7150:40, qcauddev7150:42/43,
  qcaudminiport_Base7150:43/46, qcslimbus7150:45; clone under
  `tmp/phase-drivers2/moorea-pristine/`, not this lane's scratch).
- Harness/seed/iasl: `logs/phase-audiostk-{harness,seed,iasl}.log`
  (`scripts/test-audiostk.py`; seed = delete SPK1 _DEP target
  `\_SB.I2C1`→`\_SB.I2C9` in tmp DSL copy → resolution FAIL, exit 1).
- Prior lanes: acpi/AUDIO-AUDIT.md (PDO cascade, container verdicts),
  acpi/TASWIN-AUDIT.md:75-128 (driver SPB/D0/AFT1), MERGE8-REPORT.md
  (SPK1 verbatim in merged8, 6035 note), merged8:906-945/2566-2591/
  2655-2708 device blocks.
