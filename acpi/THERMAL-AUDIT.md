# THERMAL-AUDIT — TZ thermal zones fragment (Galaxy A71 SM7150)

Deliverable: `acpi/extra-thermal.dsl` (7 ThermalZones, all
STUB-DATA-ONLY). Proof: `scripts/test-thermal-acpi.py` →
`logs/phase-thermal-pyharness.log`, **PASS 14/14, iasl 0 errors**
(1 pre-existing warning, see compile proof). Seed test in
`logs/phase-thermal-seed.log` FAILs exit 1 as required.
No edits to `a71.dsl`, `a71-perfect.dsl`, `extra-pep0.dsl`, or
other `extra-*.dsl` (parallel owners). Unblocks the PEP0-AUDIT
blocker only partially: zone devices + converted trips now
exist; real `_TMP` still blocked (exact blocker below).

## Sources

| Tag | File |
|---|---|
| A71DTS | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| DTSI | same dir, `sm7150.dtsi` |
| PM6150/PM6150L | same dir, `pm6150.dtsi` / `pm6150l.dtsi` |
| AND | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-thermal.dtsi` (Lineage `android_kernel_samsung_a71` @ `c8f7691c7`, local checkout) |
| OVR | same tree, `.../dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` (stock r07) |
| SURYA | Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d, `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7125) |
| A52Q | same repo, `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (SM7125) |
| PEP0F | `acpi/extra-pep0.dsl` (read-only this lane) |

Classification: **TRANSFERABLE** = sister pattern + A71-traced
data, complete · **STUB-DATA-ONLY** = trip constants convertible
from A71 DT, `_TMP` body needs qcpep private semantics ·
**SKIP** = sister-only zone with no A71 DT zone (or trip-less
companion / external-only). Result: **0 TRANSFERABLE, 7
STUB-DATA-ONLY, rest SKIP** — no zone qualifies as TRANSFERABLE
because neither sister defines `_TMP` (0 hits in both DSDTs).

## DT thermal zones (A71DTS `thermal_zones`, 32 zones)

Sensor controllers: `tsens0` (`sm7150.dtsi:2222`, TM `0xc263000`,
SROT `0xc222000`, `#qcom,sensors=<15>`, SPI506/508) and `tsens1`
(`sm7150.dtsi:2233`, TM `0xc265000`, SROT `0xc223000`, 10 sensors,
SPI507/509); PM6150 ADC-TM5 `pm6150_adc_tm` (`pm6150.dtsi:135`,
board node `A71DTS:1426`) and PM6150L `pm6150l_adc_tm_real`
(`pm6150l.dtsi:85`, board `A71DTS:1487`). Every trip in every
zone is `type="passive"` — mainline A71 DT has no critical/
hot trips. Temperatures/hysteresis in millicelsius.

| Zone (A71DTS line) | Sensor | Polling-passive | Trips (temp/hyst, all passive) |
|---|---|---|---|
| aoss-0-thermal (81) | tsens0/0 | – | 115000/5000; 125000/1000 |
| cpu-0-0-thermal (99) | tsens0/1 | 250 | 110000/10000; 115000/5000 |
| cpu-0-1-thermal (124) | tsens0/2 | 250 | 110000/10000; 115000/5000 |
| cpu-0-2-thermal (149) | tsens0/3 | 250 | 110000/10000; 115000/5000 |
| cpu-0-3-thermal (174) | tsens0/4 | 250 | 110000/10000; 115000/5000 |
| cpu-0-4-thermal (199) | tsens0/5 | 250 | 110000/10000; 115000/5000 |
| cpu-0-5-thermal (224) | tsens0/6 | 250 | 110000/10000; 115000/5000 |
| cpuss-0-thermal (249) | tsens0/7 | – | 115000/5000; 125000/1000 |
| cpuss-1-thermal (267) | tsens0/8 | – | 115000/5000; 125000/1000 |
| cpu-1-0-thermal (285) | tsens0/9 | 250 | 110000/10000; 115000/5000 |
| cpu-1-1-thermal (310) | tsens0/10 | 250 | 110000/10000; 115000/5000 |
| cpu-1-2-thermal (335) | tsens0/11 | 250 | 110000/10000; 115000/5000 |
| cpu-1-3-thermal (360) | tsens0/12 | 250 | 110000/10000; 115000/5000 |
| gpuss-0-thermal (385) | tsens0/13 | 250 | 95000/1000; 115000/5000 |
| gpuss-1-thermal (410) | tsens0/14 | 250 | 95000/1000; 115000/5000 |
| aoss-1-thermal (435) | tsens1/0 | – | 115000/5000; 125000/1000 |
| cwlan-thermal (453) | tsens1/1 | – | 115000/5000; 125000/1000 |
| audio-thermal (471) | tsens1/2 | – | 115000/5000; 125000/1000 |
| ddr-thermal (489) | tsens1/3 | – | 115000/5000; 125000/1000 |
| q6-hvx-thermal (507) | tsens1/4 | – | 115000/5000; 125000/1000 |
| camera-thermal (525) | tsens1/5 | – | 115000/5000; 125000/1000 |
| mdm-core-thermal (543) | tsens1/6 | – | 115000/5000; 125000/1000 |
| mdm-dsp-thermal (561) | tsens1/7 | – | 115000/5000; 125000/1000 |
| npu-thermal (579) | tsens1/8 | – | 115000/5000; 125000/1000 |
| video-thermal (597) | tsens1/9 | – | 115000/5000; 125000/1000 |
| xo-thermal (616) | pm6150_adc_tm/0 | – | 125000/1000 |
| rfpa0-thermal (628) | pm6150_adc_tm/1 | – | 125000/1000 |
| rfpa1-thermal (640) | pm6150_adc_tm/2 | – | 125000/1000 |
| quiet-thermal (652) | pm6150_adc_tm/3 | – | 125000/1000 |
| conn-thermal (664) | pm6150l_adc_tm_real/0 | – | 125000/1000 |
| cam-ftherm-thermal (676) | pm6150l_adc_tm_real/1 | – | 125000/1000 |
| nvm-thermal (688) | pm6150l_adc_tm_real/2 | – | 125000/1000 |

Stock channel names for the ADC-TM5 zones (AND:604-694):
xo=`ADC_XO_THERM_PU2`, rf-pa0=`ADC_AMUX_THM2_PU2`,
rf-pa1=`ADC_AMUX_THM3_PU2`, quiet=`ADC_AMUX_THM4_PU2`,
conn=`ADC_AMUX_THM1_PU2` (PM6150L), camera-ftherm=`ADC_AMUX_THM3_PU2`
(PM6150L), nvm=`ADC_GPIO4_PU2` (PM6150L).

### Stock (AND) + overlay (OVR) conflicts — flagged, not hidden

`AND` (`&thermal_zones`, AND:99+) defines **52 zones**: the 25
tsens zones above as `*-usr` (115000/5000 + 125000/1000,
polling 0, `user_space`/wake-capable), the 7 ADC zones
(125000/1000), `lmh-dcvs-00/01` (95000/30000, AND:705-735),
`gpuss-max-step` (95000, AND:737), `cpu-0/1-max-step`
(120000, AND:758-784), ten `cpu-*-step` (110000/10000,
AND:786-1014), `aoss-lowc` + `cpu-1-0-lowf` (5000/5000,
tracks-low, AND:1016-1086), `npu-step` (95000, AND:1088),
`q6-hvx-step` (95000/20000, 95000/0, 105000/5000, AND:1111),
`quiet-therm-step` (skin/battery/modem 43000-58000 on the
quiet ADC sensor, AND:1155-1320).

Conflicts vs the mainline table above (stock-wins rule,
PERFECT-AUDIT GIO0 precedent): the fragment converts the
**mainline first trip per zone**, which equals the stock
`*-step` trip for CPU (110000) and GPU (95000) zones and the
stock first trip elsewhere, but:

1. **quiet-thermal**: stock skin trips 43000-58000 (AND:1161-1221)
   have no mainline counterpart (125000 only). Not encoded —
   encoded or not, flag stands for the merge agent.
2. **lmh-dcvs-00/01**: stock 95000 (AND:714,730) overridden by
   OVR fragment@67 to `0x14c08` = 85000 (OVR:4339,4349).
   Stock overlay wins over stock dtsi. Mainline A71 DT has
   no LMH zones at all. Not encoded (no mainline DT zone).
3. **OVR fragment@0** (OVR:14-179) adds only `cooling-maps`
   (+ `disable-thermal-zone`) onto stock `pm6150-tz`,
   `pm6150l-tz`, `pm6150-bcl-lvl0/1/2`, `soc` zones — BCL
   zones defined in the stock base DTB, absent from mainline
   A71 DT. No trip temperatures there (the only two
   `temperature=` properties in OVR are the LMH ones above).
4. Polling: stock is mostly 0 (interrupt/`user_space`);
   mainline CPU/GPU zones carry 250. Fragment `_TZP=0`
   follows the sister + stock interrupt model (tsens uplow
   IRQs already in PEP0 `_CRS`, PEP0F:37-40).

## Sister pattern (SURYA = A52Q except HID prefix)

Both DSDTs define 17 `ThermalZone (TZ<n>)` objects directly
under `\_SB` (SURYA:42736-43406; A52Q:53656-54326; block diff
is only `QCOM14xx` vs `QCOM08xx` HIDs). Moorea7150 INFs bind
`QCOM14xx`, so surya HIDs are used (PEP0-AUDIT INF check).
No `_TMP` anywhere (0 hits, both), no `_DSD` sensor packages,
no INT3400-style HID — HIDs are `QCOM144B/144F/145C/145D/145E/
145F/1462/1463/1465/1467/149D/149E`. Shape per trip-bearing zone:

```
ThermalZone (TZ1) {
  Name (_HID, "QCOM145C")  Name (_UID, One)
  Name (_TZD, Package { \_SB.PEP0 })        // cooled devices
  Name (TPSV, 0x0EC4)
  Method (_PSV) { Return (\_SB.TZ1.TPSV) }  // _TC1/_TC2/_TSP same shape
  Name (_TZP, Zero)
  Method (_DEP) { Return (Package { \_SB.PEP0 }) }
}
```

Trip params live in mutable Names (`TPSV/TTSP/TTC1/TTC2`, plus
`TCRT` on TZ16/19/99) written by `PEP0.THTZ(Arg0..Arg3)`
(SURYA:563+, identical in A52Q): Arg0 = TZ number
(1,3,5,7,9,15,16,17,18,19,20,21,22,38,40,41,99), Arg3 =
0→`TPSV/_PSV`, 1→`TCRT/_CRT`, 2→`TTSP/_TSP`, 3→`TTC1/_TC1`,
4→`TTC2/_TC2`; Arg2 set writes the Name and `Notify(TZ,0x81)`;
unknown → `Return(0xFFFF)` (the PEP0F stub sentinel).
Odd zones list `_TZD={\_SB.PEP0}`; even companions (TZ0/TZ2)
list cooled CPUs under `\_SB.SYSM.CLUS.*` with no trips.
Stray `External(_SB_.TZ20/TZ21/TZ38.*)` (SURYA:29-72) means
those zones are completed by another table — not defined in
either DSDT (defined in e.g. vayu/pipa DSDTs in same repo).

## Conversion (millicelsius → ACPI tenths-Kelvin)

Exact: `tenthsK = mc/100 + 2731.5` (K·10 = C·10 + 2731.5).
Sister integer rule (all 7 distinct sister constants):
`tenthsK = mc/100 + 2730` for whole-°C trips — i.e. the
sister firmware truncates the 2731.5 offset to a whole-K
2730 (values sit 1.5 tenths-K = 0.15 K below exact).
Evidence: 105°C→3780 `0x0EC4`, 95→3680 `0x0E60`,
125→3980 `0x0F8C`, 145→4180 `0x1054`, 10→2830 `0x0B0E`,
85→3580 `0x0DFC`, 115→3880 `0x0F28`. Every DT trip in both
tables is a whole °C, so no fractional rounding arises;
the harness recomputes with `mc//100 + 2730` and rejects
non-multiples of 100. Fragment `TPSV` = converted **first**
DT trip of its `DTZONE` (documented per zone in the DSL).

## Per-zone verdicts

Sister TZ → fragment (HID/UID/_TZD from sister; TPSV from A71 DT):

| TZ | Sister (SURYA line, HID/UID, sister TPSV) | DTZONE (first trip) | Verdict |
|---|---|---|---|
| TZ1 | 42758, QCOM145C/1, 0x0EC4 (105C) | cpu-0-0-thermal 110000→0x0EF6 | STUB-DATA-ONLY, in fragment |
| TZ3 | 42819, QCOM145D/1, 0x0EC4 | cpu-1-0-thermal 110000→0x0EF6 | STUB-DATA-ONLY, in fragment |
| TZ5 | 42862, QCOM149D/0, 0x0E60 (95C) | gpuss-0-thermal 95000→0x0E60 | STUB-DATA-ONLY, in fragment (TPSV matches sister) |
| TZ9 | 42946, QCOM149E/0, 0x0E60 | mdm-core-thermal 115000→0x0F28 | STUB-DATA-ONLY, in fragment; `_TZD` AMSS/MPTM absent in bases → `{PEP0}` |
| TZ15 | 43001, QCOM1462/0, 0x0EC4 | cpuss-0-thermal 115000→0x0F28 | STUB-DATA-ONLY, in fragment; `_TZD` SYSM.CLUS CPUs → flat `CPU0-7` |
| TZ18 | 43156, QCOM1465/0, 0x0EC4 | cpuss-1-thermal 115000→0x0F28 | STUB-DATA-ONLY, in fragment; as TZ15 |
| TZ40 | 43297, QCOM144B/0, 0x0DFC (85C) | cwlan-thermal 115000→0x0F28 | STUB-DATA-ONLY, in fragment; `_TZD` COEX absent → `{PEP0}` |
| TZ0 | 42736, QCOM145C/0, no trips | — (silver companion of TZ1) | SKIP (trip-less, SYSM.CLUS route absent; covered by TZ1) |
| TZ2 | 42801, QCOM145D/0, no trips | — (gold companion of TZ3) | SKIP (as TZ0) |
| TZ7 | 42904, QCOM144F/0, 0x0E60 | — (`_TZD` GPU0.AVS0, absent everywhere here; DT gpuss-1 has no sister TZ) | SKIP |
| TZ16 | 43052, QCOM1462/1, 0x0F8C + TCRT 0x1054 | — (no DT critical trip; pair of TZ15) | SKIP |
| TZ17 | 43102, QCOM1462/2, 0x0B0E, INVT/_MTL | — (mainline has no low-temp zone; stock low zones unmatched) | SKIP |
| TZ19 | 43207, QCOM1465/1, as TZ16 | — | SKIP |
| TZ22 | 43257, QCOM1463/0, no trips in DSDT | — (gold, covered by TZ3) | SKIP |
| TZ23 | 43277, QCOM1467/0, no trips | — | SKIP |
| TZ41 | 43339, QCOM145F/1, `_TSP/_TZP` only | — | SKIP |
| TZ99 | 43347, QCOM145E/0x64, 0x0EC4 + TCRT 0x0F28 | — (no DT global zone) | SKIP |
| TZ20/21/38 | External-only (SURYA:29-65), in THTZ cases | — | SKIP (defined in other tables; no A71 trace) |

DT zones not in the fragment (25): aoss-0/aoss-1, cpu-0-1..5,
cpu-1-1..3, gpuss-1, audio, ddr, q6-hvx, camera, mdm-dsp, npu,
video, xo, rfpa0, rfpa1, quiet, conn, cam-ftherm, nvm — each
has exactly one sister `TZ` per *cluster/device group* (sister
model), not per DT sensor; mapping six silver DT zones onto
the single sister silver zone one-to-one would invent TZ
numbers. They are represented by their group representative
above; per-sensor zones need the Samsung sensor→zone table.

Fragment omissions per zone (all 7): `_TC1/_TC2/_TSP/_MTL/_CRT`
omitted — sister values (`TTC1/TTC2/TTSP` Names) are IDP
constants; DT hysteresis/polling have no traced unit mapping
to TTC/TTSP. `_STA=0x0F` added (sister TZ9 shape / standard).
`_TMP` stub `Return(Zero)` with TODO, per task rule (no sister
body exists to copy; PEP0F has no temp-read op — blocker next).

## _TMP blocker (exact)

Real `_TMP` needs the qcpep7150 temp-delivery semantics:
sisters ship **no `_TMP` method at all**, so OSPM temp must
arrive via the qcpep driver out-of-band; `PEP0.THTZ` is only
the driver→ASL trip-parameter get/set callback (Arg mapping
above). `extra-pep0.dsl` exposes no op that reads a tsens/
ADC-TM channel (its TM IRQs 538-541 are wake resources only;
INTR/STND/DPRF… are stubs, THTZ stub returns `0xFFFF`), and
THTZ Arg0→(tsens0/1, adc_tm) channel mapping is the missing
Samsung firmware sensor→zone table (PEP0-AUDIT:39). Without
a stock A71 ACPI dump or qcpep7150 driver evidence, any
`_TMP` body (tsens MMIO offsets, ADC-TM5 reads, zone-id
dispatch) would be invented. Fragment `_TMP` stubs return
Zero and must not be treated as thermal protection.

## Compile proof

`scripts/test-thermal-acpi.py` (stdlib): parses the 32 DT
zones, both fragments' namespaces, recomputes every TPSV;
builds merged `a71.dsl + extra-pep0.dsl + extra-thermal.dsl`
in `tmp/phase-thermal/harness/`, runs iasl 20251212:
**0 errors**, AML 9203 B, **1 warning** — pre-existing
`Warning 3141` (SDC2 `_DIS` without `_SRS`, base `a71.dsl`,
not this fragment) + 42 remarks (base/pep0 sister-style
patterns; fragment adds none). Duplicate
Device/ThermalZone names vs `a71-perfect.dsl` +
`extra-pep0.dsl` = 0. Result `PASS (14/14)`,
`logs/phase-thermal-pyharness.log`. Seed: TZ1 TPSV
`0x0EF6→0x0EF7` in a tmp copy → harness FAIL exit 1
(`logs/phase-thermal-seed.log`).

## Integration recipe (merge agent)

1. Insert `extra-thermal.dsl` at DefinitionBlock level,
   **after** `extra-pep0.dsl` in the merged DSDT (PEP0 device
   stub is in the base; `\_SB.PEP0` refs in `_DEP/_TZD` must
   resolve — order vs PEP0/THTZ: thermal zones first-class
   under `\_SB`, THTZ body lives in `PEP0` scope from PEP0F;
   neither fragment defines the other's objects).
2. Pick ONE PEP0 lane before merging (PEP0-AUDIT overlap
   warning): this fragment was proofed against `a71.dsl` +
   `extra-pep0.dsl`; `a71-perfect.dsl` carries its own PEP0
   stub — do not merge both PEP0 blocks.
3. Replace the `PEP0.THTZ` stub (`Return(0xFFFF)`) with the
   sister THTZ body restricted to Arg0 ∈ {1,3,5,9,15,18,40}
   only once the sensor→zone table is known; `0xFFFF`
   remains correct for every other Arg0.
4. Phase-4: real `_TMP` bodies (qcpep semantics), `_TC*`
   constants if driver docs appear, skin/LMH/BCL zones if
   stock-wins trips are adopted (conflicts flagged above,
   currently unencoded).
