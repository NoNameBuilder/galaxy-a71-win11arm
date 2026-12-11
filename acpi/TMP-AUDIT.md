# TMP-AUDIT — _TMP thermal-read path (Galaxy A71 SM7150)

Deliverable: `acpi/extra-tmp.dsl` — **NEGATIVE fragment** (zero
Scope blocks, comments only, same precedent as `extra-power.dsl`).
Proof: `scripts/test-tmp-path.py` → `logs/phase-tmp-pyharness.log`
(**PASS 28/28, iasl 0 errors**, AML 12020 B); seed in
`logs/phase-tmp-seed.log` (**FAIL exit 1** as required: namespace
assert `NOSUCH: not in merged namespace` + duplicate `_TMP` +
iasl errors). No edits to THERMAL-AUDIT/THTZ-MAP/PEP0-AUDIT,
`extra-thermal.dsl`, `extra-pep0.dsl`, or FD files. FLD0 bitfields
not touched (ABD lane owns them).

## Verdict (read first)

**No public WoA ACPI source defines `_TMP` for a Qualcomm thermal
zone — 0 bodies found anywhere searched.** Temp delivery is
qcpep-driver private: every sister zone ships trip methods only
(`_PSV/_TSP/_TC1/_TC2/_CRT` backed by mutable Names written via
`PEP0.THTZ(Arg0..Arg3)`, Arg0 = TZ number, `Notify(TZ,0x81)` on
set — see THTZ-MAP), and the ASL side exposes no temperature-read
op at all (`extra-pep0.dsl` has no tsens/ADC-TM read; its PEP0
`_CRS` is wake IRQs only). `qcpep7150.sys` evidently reads TSENS
itself out-of-band (internal `Tsens_GetTemp`/`TSens_GetTempRange`
surfaces in binary strings), but no shipped artifact names an
ASL→qcpep temperature call, an IOCTL, or the TZ→channel map for
reading. Emitting `_TMP` bodies here would require inventing
MMIO offsets, scaling, valid-bit handling and channel dispatch —
rejected. The 7 zones in `extra-thermal.dsl` keep their stub
`_TMP { Return (Zero) }`.

## Q1 — search log (exhaustive, counts are results)

Clones (scratch `tmp/phase-tmp/`, removed at end of lane):
`Project-Silicium/Silicium-ACPI` @ `d95abf48088db3ee186d9c218d924fdfecd0673d`
and `Project-Aloha/windows_silicon_qcom_moorea` @
`3a2f39bc612f648c1e12c6dfa38821229b0e95c7`. Grep method (harness):
every `*.dsl`/`*.asl` under each clone, sorted deterministic file
list, substring counts for `_TMP`, `ADCTM`, `TSENS`, plus
`ThermalZone`/`_PSV` control counts proving the corpus contains
real thermal zones.

| Corpus | Files | `_TMP` | `ADCTM` | `TSENS` | `ThermalZone` | `_PSV` |
|---|---|---|---|---|---|---|
| Silicium-ACPI all platforms (44 platform dirs incl. surya, a52q, miatoll; no `phoenix` dir at this commit) + `Silicon/Qualcomm/*` (incl. Moorea common) + `Common/` | 185 `.dsl`/`.asl` | **0** | **0** | **0** | 491 | 1252 |
| Moorea BSP `windows_silicon_qcom_moorea` (whole tree) | 0 `.asl`/`.dsl` (109 `.inf`, 83 `.sys`, 56 `.dll`) | 0 in ASL (no ASL shipped); binary-string hits only, see Q3 | 0 in ASL | 0 in ASL | 0 | 0 |

Per-platform spot rows (files, `_TMP`): surya (1,0), a52q (1,0),
miatoll (1,0), alioth/cepheus/lisa/nabu/pipa/renoir/vayu/venus/
vili (1,0), LG caymanslm/mh2 (1,0), OnePlus lemonade (1,0),
Samsung a52sxq (1,0), Silicon/Qualcomm aggregate (142,0) —
all zero; the full per-platform table is in the harness log.
Moorea common inside Silicium (`Silicon/Qualcomm/Moorea/`)
ships no DSDT at all in Decompiled/ (APIC/CSRT/DBG2/FACP/FACS/
GTDT/IORT/MCFG/PPTT only) and its `DSDT_Minimal.asl` has no
`_TMP` either (counted in the 185).

**Bodies quoted: none — there are none to quote.** The closest
sister thermal shape is the tripless `_TMP`-less zone already
in THERMAL-AUDIT (surya DSDT.dsl:42758 TZ1: `_HID/_UID/_TZD`,
`TPSV` Name + `_PSV`, `_TZP=Zero`, `_DEP {PEP0}`; no `_TMP`,
no `_DSD` sensor package in any of the 491 sister zones).

Web queries (recorded, no Qualcomm `_TMP` body found):
`"_TMP" Qualcomm thermal zone ACPI DSDT Windows on ARM Silicium`;
`edk2-porting Renegade Qualcomm ACPI _TMP ThermalZone DSDT`
(edk2-msm ships `.aml` only and reuses the same Silicium DSDTs —
no ASL source, hence no new `_TMP`); `qcpep7150 THTZ
Tsens_GetTemp driver source` (no source; only the BSP binary).
Generic ACPI-spec `_TMP` examples (Raspberry Pi, HP laptop EC
stubs) are not Qualcomm WoA bodies and were not copied.

## Q2 — hardware path on SM7150 (DT ground truth)

| Block | Node (file:line) | reg / cells / sensors | IRQs |
|---|---|---|---|
| tsens0 | `tsens0: thermal-sensor@c263000`, `sm7150.dtsi:2222`, compat `qcom,sm7150-tsens` | TM `0x0c263000/0x1ff` + SROT `0x0c222000/0x1ff` (2224-2225); `#qcom,sensors=<15>` (2226); `#thermal-sensor-cells=<1>` (2230) | SPI506 uplow, SPI508 critical (2227-2229) |
| tsens1 | `tsens1: thermal-sensor@c265000`, `sm7150.dtsi:2233` | TM `0x0c265000/0x1ff` + SROT `0x0c223000/0x1ff` (2235-2236); sensors `<10>` (2237); cells `<1>` (2241) | SPI507 uplow, SPI509 critical (2238-2240) |
| PM6150 ADC-TM5 | `pm6150_adc_tm: adc-tm@3500`, `pm6150.dtsi:135`, compat `qcom,spmi-adc-tm5` | SPMI `reg=<0x3500>` (137); cells `<1>` (139); board node enabled `sm7150-samsung-a71.dts:1426` | `interrupts=<0x0 0x35 0x0 EDGE_RISING>` (138) |
| PM6150L ADC-TM5 | `pm6150l_adc_tm_real: adc-tm@3500`, `pm6150l.dtsi:85` | SPMI `reg=<0x3500>` (87); cells `<1>` (89); board `sm7150-samsung-a71.dts:1487` | `<0x4 0x35 0x0 EDGE_RISING>` (88) |
| LMH cluster0/1 | `lmh_cluster1: lmh@18350800` `sm7150.dtsi:2274`; `lmh_cluster0: lmh@18358800` `:2287`, compat `qcom,sm7150-lmh` | `reg 0x18350800/0x400`, `0x18358800/0x400`; arm/low/high temps 60000/84500/85000 mC (2280-2282, 2292-2294) | SPI33 big (2277), SPI32 little (2290) |

Which block would qcpep use for `_TMP` on Windows? **TSENS.**
Evidence: (1) all 7 zones in `extra-thermal.dsl` are tsens-fed
(TZ1 tsens0/1, TZ3 tsens0/9, TZ5 tsens0/13, TZ9 tsens1/6,
TZ15 tsens0/7, TZ18 tsens0/8, TZ40 tsens1/1 — THTZ-MAP table);
none of the 7 is an ADC-TM5 zone (xo/rfpa/quiet/conn/cam-ftherm/
nvm have no TZ device). (2) Sister PEP0 `_CRS` (surya
DSDT.dsl:1563-1604; A71 `extra-pep0.dsl:37-45`): IRQs
538/540/539/541 = tsens0/1 uplow+critical (SPI506/508/507/509
+32), 64/65 = LMH little/big (SPI32/33 +32) — **LMH IRQ present**,
plus 37 apps_rsc, 421 aoss-qmp, 613 llcc-bwmon. The `_CRS`
carries **no MMIO** for tsens/LMH/ADC-TM: resource delivery to
qcpep is interrupts-only in ASL (any MMIO map is whatever qcpep
takes from its INF/package data, Q3), so an ASL `_TMP` cannot
even name the registers from `_CRS` today. (3) `qcpep7150.sys`
binary strings expose an internal TSENS implementation
(`Tsens_GetTemp`, `TSens_GetTempRange`, calibration/threshold
callbacks, `LMH_DCVSH_THERMAL`) and zero `ADCTM` strings — LMH
is qcpep-internal throttling hardware it drives, ADC-TM5 is a
separate SPMI client (`qcadc7150.sys` in the BSP carries the
ADCTM strings found by whole-tree grep). So on Windows the
temperature source for these zones is the tsens controllers,
read by qcpep in kernel space — precisely the path ASL `_TMP`
would duplicate if it existed. It does not.

## Q3 — qcpep driver interface inventory (Moorea BSP)

Shipped in `Drivers/SOC/PowerManagement/` (+ extension):

| Artifact | Detail |
|---|---|
| `qcpep.wd7150.inf` / `qcpep.wp7150.inf` (153744 / 153202 B, UTF-16LE) | `DriverVer 11/19/2024, 1.0.1030.0000`; Class System; binds `ACPI\QCOM1419` (`Pep_Device.json`-style `[QC.NTARM64.10.0...16299]` model); service `qcpep`, `StartType=0` boot-start kernel driver, `ServiceBinary=%13%\qcpep7150.sys` |
| `Extensions/PowerManagement/qcpepextension7150.inf` | Extension `{21E3E289-...}` for `ACPI\VEN_QCOM&DEV_1419`, no methods |
| `qcpep7150.sys` (2347624 B) + `.cat` catalogs | Binary only. Strings show internal TSENS + LMH-DCVS + `THTZ` callback use; no exported header |
| IOCTLs / headers / source | **None shipped**: 0 `.h`, 0 `.c` for PEP in the whole BSP (109 INFs, binaries + INF + catalog only). No `IOCTL_*` string in either INF |

Semantics therefore = **unknown by artifact**: the INF names the
HID/service/binary and nothing about temperature. The exact
missing artifact to unblock `_TMP` is **qcpep7150 driver
source or its public header** (`Drivers/SOC/PowerManagement/`
source: the PEP framework `THTZ` callback contract + the
TSENS read API it wraps, e.g. `PEP_LMH_mon.c`/`Tsens_*` as
named in the binary) — or a stock A71 ACPI dump containing a
real `_TMP` body. Short of that, any of: tsens register
offsets/scaling copied from Linux `tsens.c`, ADC-TM5 SPMI
transactions, or a TZ-number→channel dispatch invented from
THTZ-MAP's S2ZN table, would be fabricated semantics.

## Thermal safety note (honest consequence)

The 7 zones keep stub `_TMP = Return (Zero)` from
`extra-thermal.dsl`. Zero tenths-Kelvin is not a temperature:
OSPM passive/critical evaluation against `_PSV` (3830/3680/
3880 tenths-K in the fragment) can never fire from zone
temperature, so **Windows thermal throttling via PEP/`_TMP`
polling is dead** — no passive cooling, no critical shutdown
from these zones. Protection, if any, must come from qcpep's
own out-of-band TSENS/LMH paths (IRQs 538-541/64/65, `THTZ`
trip programming) and LMH hardware, neither of which this
lane proves end-to-end. Do not treat this fragment (or the
thermal stubs) as thermal protection on device.

## Compile proof

`scripts/test-tmp-path.py` (stdlib): (a) corpus grep above
(185 files, `_TMP`/`ADCTM`/`TSENS` all 0, controls counted);
(b) DT parse asserts tsens0/tsens1 (15/10 sensors, cells=1,
reg present) + ADC-TM5 ×2 + LMH ×2 found; (c) merged compile
`acpi/merged/a71-merged.dsl` (minus final `}`) +
`extra-thermal.dsl` + `extra-tmp.dsl` under iasl 20251212:
**0 errors**, AML 12020 B, duplicate Method paths **0** (the
7 pre-existing `extra-thermal` stub `_TMP`s are the only ones);
(d) NEGATIVE assert: fragment code (comments/strings stripped)
contains no `_TMP`, consistent with corpus 0. Seed: invented
`Scope(\_SB.TZ1){ Method(_TMP..){ Return(NOSUCH) } }` appended
to a tmp copy → harness **FAIL exit 1** (namespace assert +
duplicate + iasl Error 6074/6126), `logs/phase-tmp-seed.log`.

## Integration recipe (merge agent)

1. Merge `extra-tmp.dsl` as-is (comments-only): it changes no
   namespace; `_TMP` stays the `extra-thermal.dsl` stub.
2. Unblock only with qcpep7150 source/header (above) or a
   stock dump `_TMP` body; then emit per-zone
   `Scope (\_SB.TZx)` bodies for TZ1/TZ3/TZ5/TZ9/TZ15/TZ18/
   TZ40 replacing the stubs in `extra-thermal.dsl` (watch the
   duplicate-`_TMP` tripwire the harness checks), wiring the
   TZ→(tsens,channel) map from THTZ-MAP ground truth.
3. Until then, keep the safety note above attached to any
   on-device thermal claim.
