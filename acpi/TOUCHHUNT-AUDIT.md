# TOUCHHUNT audit — Windows touch driver hunt for A71 (host-only static)

Lane TOUCHHUNT. Scratch `tmp/phase-touchhunt/` only (shallow clones,
deleted at lane end, verified empty). No device ops, no downloads
beyond those clones, no git ops on the project. Deliverables: this
file, `scripts/test-touchhunt.py`, `logs/phase-touchhunt-*.log`.
`patches/touch-inf-fix.patch`: **omitted — NEGATIVE** (no INF Models
fix proven; see §4).

**Headline: a bindable driver for the merged8 touch device already
exists as-is.** `FingerTipS556A.inf` binds `ACPI\STFT556A` plain —
exact match to merged8 TSC1 `_HID`, HIDClass KMDF, prebuilt
`.sys`/`.cat` shipped in the a52sxq pack. No Models patch, no
`SUBSYS_SEC07150` line needed. Moorea BSP ships no touch driver
(109 INFs, LED-only HIDClass); uke-touch-hid is a Novatek NT36532
**SPI** part (`ACPI\UKET0001`) — wrong HID and wrong transport for
A71's I2C ST population; SEC `SCSY0761` driver exists but remains
NO-EMIT per SECTOUCH-AUDIT (pin-9 double-claim); Synaptics DSX
remains NEGATIVE per TOUCHWIN-AUDIT.

## 1. A71 touch ACPI identity (merged8, exact)

`acpi/merged8/a71-merged8.dsl` TSC1 (transplant of
`acpi/extra-touchwin.dsl`, CY lane), lines 780-830 verbatim essentials:

```
Device (TSC1)
{
    Name (_HID, "STFT556A")  // _HID: Hardware ID (FingerTipS556A.inf binds ACPI\STFT556A)
    Alias (\_SB.PSUB, _SUB)
    Name (_DEP, Package (0x03) { \_SB.GIO0, \_SB.I2C8, \_SB.PEP0 })
    Method (_CRS, 0, NotSerialized)
    {
        Name (RBUF, ResourceTemplate ()
        {
            I2cSerialBusV2 (0x0049, ControllerInitiated, 0x00061A80,
                AddressingMode7Bit, "\\_SB.I2C8",
                0x00, ResourceConsumer, , Exclusive, )
            GpioInt (Level, ActiveLow, Exclusive, PullUp, 0x0000,
                "\\_SB.GIO0", 0x00, ResourceConsumer, , )
                { 0x0009 }   // IRQ TLMM9 (all DT populations)
            GpioIo (Exclusive, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                "\\_SB.GIO0", 0x00, ResourceConsumer, , )
                { 0x0008 }   // Reset TLMM8 (st,reset-gpio ACTIVE_HIGH)
        })
        Return (RBUF)
    }
    Method (_S1D/_S2D/_S3D, ...) { Return (0x03) }  // each
}
```

- `_HID` = `STFT556A`; **no `_CID`** in TSC1 block (census: `_CID`
  count 0 for touch; cf. merged8 line 732 comment "no _CID").
- I2C: bus `\_SB.I2C8` (`QCOM1411` @0xA84000 IRQ386, :759-778),
  addr `0x0049` 7-bit, 400 kHz (`0x00061A80`).
- GPIO ints on `\_SB.GIO0`: IRQ `GpioInt Level/ActiveLow/Exclusive/
  PullUp {0x0009}`; reset `GpioIo Exclusive/PullDown {0x0008}`.
- `_SUB` alias → `\_SB.PSUB` = `"SEC07150"` (:35, :784). Per
  SUBSYS-AUDIT §2 the plain HID binds regardless; see §3 column.
- DT populations behind this one device (TOUCHWIN/SECTOUCH,
  unchanged): ST `st,fts` @0x49 IRQ9 reset8 / SEC `sec,sec_ts`
  @0x48 IRQ9 no-reset / Synaptics DSX @0x20 IRQ9 reset8 — only the
  ST population is emitted; per-unit IC is board-ID selected and
  host-unknowable (INVENTORY.md:36-48, conflict preserved).

## 2. Local sources first (snapshot counts, unmodified)

| Source | INFs (decoded) | Touch result |
|---|---|---|
| `vendor/drivers/` (project snapshot) | 109 | 0 touch Models; sole HIDClass INF = `Drivers/SOC/LED/qchwnled7150.inf` |
| `tmp/phase-drivers2/moorea-pristine/` (BSP copy) | 109 | identical result: 0 touch Models, HIDClass = LED only |
| `/home/signalss/a71/` tree (`*synaptics*`/`*touch*` bounded) | 4651 INFs scanned | no Windows touch INF; `*synaptics*` hits under `a71/tmp/cand*/` are XNU `synaptics_report.h` headers/tests only; INF `Touch` hits are UEFI shell `Touch.c`/`gMsTouchPanelGuid` in Mu trees |

Clones (shallow, own `tmp/phase-touchhunt/`, commits match audit
citations byte-exact): `MuxYang/uke-woa-repository@7051f4a6b037`
(URL+commit from `acpi/UKEBUILD-AUDIT.md:13-14`),
`Project-Aloha/windows_oem_samsung_a52sxq@da4c28f26ea`
(TOUCHWIN §1), `ntdevlabs/exynos9810-woa@6e2cacf15f6b` (TOUCHWIN §1).

## 3. Candidate table (Models verbatim vs A71 HID `STFT556A`)

| # | Candidate (clone @commit) | Models line verbatim | HID match vs merged8 TSC1 | Class / transport | `SUBSYS_SEC07150` needed? (SUBSYS-AUDIT rules) | Build system |
|---|---|---|---|---|---|---|
| 1 | Moorea BSP `qci2c7150.inf` (`tmp/phase-drivers2/moorea-pristine/Drivers/SOC/I2C/`, also `vendor/drivers` same path) | `%qci2c.DeviceDesc% = qci2c_Device, ACPI\QCOM1411` | **No-match for touch** — binds the I2C8 *parent bus* (`QCOM1411`), not the touch child; no other BSP INF binds any touch HID (109 INFs, §2) | `Class = System`, KMDF 1.25 I2C bus miniport (`qci2c.sys`) | No — same INF carries the plain line; rule: plain suffices iff plain present (SUBSYS §2) | Prebuilt `.sys`+`.cat` in BSP; no source/vcxproj |
| 2 | **a52sxq FingerTipS556A** (`Project-Aloha/windows_oem_samsung_a52sxq@da4c28f`, `Drivers/Touch/FingerTipS556A.inf`) | `%DeviceDesc% = FingerTipS556A, ACPI\STFT556A` | **EXACT MATCH** (`STFT556A` = TSC1 `_HID`) | `Class = HIDClass`, KMDF 1.15, SPB/I2C vendor-protocol client, `LowerFilters=FingerTipS556A` | **No** — plain present in same INF; 8-char non-`VEN_QCOM&DEV_` HID has no SUBSYS shape in BSP census (SUBSYS §1a: `&SUBSYS_` exists only on `VEN_QCOM&DEV_xxxx`); inventing `ACPI\STFT556A&SUBSYS_SEC07150` would be an unproven format | Prebuilt `FingerTipS556A.sys` + `fingertips556a.cat` shipped; no vcxproj/sln/source in clone |
| 3 | exynos9810 S6SY761Touch (`ntdevlabs/exynos9810-woa@6e2cacf`, `drivers/S6SY761Touch/S6SY761Touch.inf`) | `%DeviceDesc%=S6SY761Touch, ACPI\SCSY0761` | **No-match** vs merged8 (would match only a hypothetical SEC TSC2; NO-EMIT per SECTOUCH §4 pin-9) | `Class=HIDClass`, KMDF 1.15, SPB/I2C, `UpperFilters=mshidkmdf` | No (for binding) — plain present, same non-QCOM shape reasoning as #2 | `S6SY761Touch.vcxproj` (+ tests vcxproj) present; GPL source in repo |
| 4 | uke-touch-hid (`MuxYang/uke-woa-repository@7051f4a`, `drivers/uke-touch-hid/uke_touch_hid.inf`) | `%UkeTouch.DeviceDesc% = UkeTouch_Inst, ACPI\UKET0001` | **No-match** — `UKET0001` ≠ `STFT556A`; Novatek NT36532 part, not ST FTS556A | `Class = HIDClass`, KMDF 1.33, VHF; **SPI-only**: driver accepts only `CM_RESOURCE_CONNECTION_TYPE_SERIAL_SPI` (I2C refs = 0 in `uke_touch_hid.c`) | No — irrelevant: wrong HID + wrong transport; a SUBSYS line cannot fix protocol | `build.py` (MSVC 14.51 + WDK 10.0.26100, `UKE_MSVC_DIR`/`UKE_WDK_ROOT`); no vcxproj; panel firmware not in repo |
| 5 | TOUCHWIN citation-only: surya/vayu `nt36xxx.inf` → `ACPI\NTTS36672C`; Renegade SynapticsTouch → `MSHW1003` | (audit citations only, not cloned this lane) | No-match (SPI NovaTek / Lumia Synaptics HID-I2C part — neither is A71 ST I2C) | HIDClass per TOUCHWIN §1 | No (plain binds per citations) | per TOUCHWIN §1 |

Uke detail: `uke-touch-thp` vendor reference sources also exist in
the uke repo (`gpl/uke-touch-thp/vendor/nvt_touch_*`) — Linux-side
Novatek reference material, no INF, hence not a Windows candidate.

## 4. Verdict

**Bindable driver exists — candidate #2, as-is, no adaptation.**
merged8 TSC1 `_HID "STFT556A"` ⇔ FingerTipS556A.inf Models
`ACPI\STFT556A` exact string match; class HIDClass KMDF SPB matches
the `_CRS` shape (I2cSerialBusV2 connection + GpioInt interrupt);
addr/IRQ/reset are DT-exact per TOUCHWIN §4 (subject to its honest
ST part-variant caveat: a non-FTS556A ST unit probe-fails clean).

- **INF patch: NEGATIVE — `patches/touch-inf-fix.patch` omitted.**
  No 1-line Models fix is proven because none is needed for #2;
  the only candidate a Models line could "fix" is #4 uke, and
  there it would be a false bind (SPI-only driver vs I2C device,
  wrong part/protocol — probe would fail on resource type before
  any touch report). Patching uke INF to add `ACPI\STFT556A` is
  therefore explicitly **not** proven and not emitted.
- `SUBSYS_SEC07150` line: **not needed for any candidate** under
  SUBSYS-AUDIT §2/§4 (plain present in every candidate INF; SUBSYS
  shape exists only for `VEN_QCOM&DEV_` devices; do-not-invent rule).
- Non-ST populations unchanged: SEC driver-found but NO-EMIT
  (SECTOUCH §4: pin-9 double-claim + unsigned/unqualified catalog),
  Synaptics DSX no Windows INF anywhere searched (TOUCHWIN §4).
  Exact unblock artifacts are recorded in those audits; this lane
  adds none and removes none.
- Staging note (spec only, no patch this lane): stage
  `FingerTipS556A.inf/.sys/.cat` from the a52sxq pack verbatim into
  the image driver store; regenerate/verify catalog signature for
  the target image per normal driver-staging rules.

## 5. Harness

`python3 scripts/test-touchhunt.py` (stdlib): merged8 TSC1 parse
(`_HID STFT556A`, no `_CID`, I2C `0x0049` on `\_SB.I2C8`, GpioInt
pin 9 Exclusive, GpioIo reset pin 8, `_SUB` alias→PSUB SEC07150,
`_DEP {GIO0,I2C8,PEP0}`) + candidate token table (embedded recorded
fallback) with LIVE recompute when clones/local BSP trees exist:
decoded-INF Models extraction for FingerTipS556A/S6SY761Touch/
uke_touch_hid/qci2c7150, vendor+moorea-pristine HIDClass census
(LED-only), uke SPI-only transport assert, audit token asserts.
`--seed` flips the TSC1 `_HID` token (`STFT556A→STFT9999`) in a tmp
DSL copy under `tmp/phase-touchhunt/` → `tsc1-hid` FAIL, exit 1
(`logs/phase-touchhunt-seed.log`); normal run PASS remains required
post-cleanup (`logs/phase-touchhunt-harness.log`, embedded fallback).

Recreate scratch (deleted at lane end):
```sh
mkdir -p tmp/phase-touchhunt
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-touchhunt/uke-woa-repository
git clone --depth 1 https://github.com/Project-Aloha/windows_oem_samsung_a52sxq tmp/phase-touchhunt/a52sxq
git clone --depth 1 https://github.com/ntdevlabs/exynos9810-woa tmp/phase-touchhunt/exynos9810-woa
python3 scripts/test-touchhunt.py          # LIVE mode while clones present
python3 scripts/test-touchhunt.py --seed   # expect FAIL/exit 1
```
