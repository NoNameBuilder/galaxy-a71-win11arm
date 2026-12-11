# THTZ-MAP — PEP0 THTZ sensor→zone table (Galaxy A71 SM7150)

Deliverables: `patches/pep0-thtz-table.patch` (proposed, against
`acpi/extra-pep0.dsl`, not applied there), `scripts/test-thtz-acpi.py`
→ `logs/phase-thtz-pyharness.log` (**PASS 31/31 post-cleanup, iasl 0 errors**,
AML 9631 B), seed in `logs/phase-thtz-seed.log` (**FAIL exit 1** as
required). No DSL/fragment/FD file edited by this lane.

## Numbering-system verdict (read first)

**Sister/qcpep `THTZ` Arg0 is a TZ number, NOT a DT sensor channel,
and there is no sensor package in the sister method.** The surya
`THTZ` body (972 lines, DSDT.dsl:563-1534) contains 0 `Package`
hits; the a52q body (830-1801) is byte-identical to surya. Arg0
selects `\_SB.TZ<Arg0>` (1,3,5,7,9,15,16,17,18,19,20,21,22,38,40,41,99);
Arg1 is the trip value, Arg2 the set-flag, Arg3 the trip selector
(0=`_PSV/TPSV`, 1=`_CRT/TCRT` on TZ16/19/99 only, 2=`_TSP/TTSP`,
3=`_TC1/TTC1`, 4=`_TC2/TTC2`); unknown Arg0/Arg3 → `Return(0xFFFF)`.
Equating Arg0 with a DT channel would be wrong for 6 of the 7 A71
zones (only TZ1 coincides: Arg0=1 and tsens0/1):

| TZ (Arg0) | DT zone | DT sensor | Arg0 == channel? |
|---|---|---|---|
| TZ1 (1) | cpu-0-0-thermal | tsens0/1 | yes, coincidence |
| TZ3 (3) | cpu-1-0-thermal | tsens0/9 | **no** |
| TZ5 (5) | gpuss-0-thermal | tsens0/13 | **no** |
| TZ9 (9) | mdm-core-thermal | tsens1/6 | **no** |
| TZ15 (15) | cpuss-0-thermal | tsens0/7 | **no** |
| TZ18 (18) | cpuss-1-thermal | tsens0/8 | **no** |
| TZ40 (40) | cwlan-thermal | tsens1/1 | **no** |

The patch therefore has two parts, kept strictly separate:

1. `THTZ` dispatch in the exact sister shape, restricted to the 7
   zones of `extra-thermal.dsl` and to Arg3==0 (`_PSV/TPSV`): those
   TZs define only `TPSV`/`_PSV` (THERMAL-AUDIT omission), so sister
   Arg3=1..4 branches would reference nonexistent
   `TTSP/TTC1/TTC2/TCRT` Names and return 0xFFFF here. The
   decompiler's `While(One)`/`_T_0.._T_H` Switch lowering is dropped;
   the If/ElseIf chain is semantically the sister dispatch.
   Every other Arg0 (sister-only 7,16,17,19,20,21,22,38,41,99 and
   25 DT zones with no TZ device) keeps stub `0xFFFF`.
2. New `Name (S2ZN, Package (0x07) { Package (0x03) {Arg0, ctrl, chan}, … })`
   in sister PEP0 Package style (cf. `CTPN`/`STNX` in surya PEP0),
   ctrl 0=tsens0 / 1=tsens1. **S2ZN is A71-new ground truth, not a
   sister copy, and qcpep consumption of it is unproven** — it
   records the translation the dispatch cannot express (Arg0 says
   nothing about which tsens channel feeds the zone). `_TMP`
   remains blocked exactly as in THERMAL-AUDIT: sisters ship no
   `_TMP`, temp delivery is qcpep-driver private, and this patch
   (like the sister method) only proxies trip parameters.

## Sister THTZ ASL (exact quote, surya DSDT.dsl:563-622, TZ1 branch)

```asl
            Method (THTZ, 4, NotSerialized)
            {
                While (One)
                {
                    Name (_T_0, 0x00)  // _T_x: Emitted by ASL Compiler, x=0-9, A-Z
                    _T_0 = ToInteger (Arg0)
                    If ((_T_0 == One))
                    {
                        While (One)
                        {
                            Name (_T_1, 0x00)  // _T_x: Emitted by ASL Compiler, x=0-9, A-Z
                            _T_1 = ToInteger (Arg3)
                            If ((_T_1 == Zero))
                            {
                                If (Arg2)
                                {
                                    \_SB.TZ1.TPSV = Arg1
                                    Notify (\_SB.TZ1, 0x81) // Thermal Trip Point Change
                                }

                                Return (\_SB.TZ1._PSV ())
                            }
                            ElseIf ((_T_1 == 0x02))
                            {
                                If (Arg2)
                                {
                                    \_SB.TZ1.TTSP = Arg1
                                    Notify (\_SB.TZ1, 0x81) // Thermal Trip Point Change
                                }

                                Return (\_SB.TZ1._TSP ())
                            }
                            ElseIf ((_T_1 == 0x03))
                            {
                                If (Arg2)
                                {
                                    \_SB.TZ1.TTC1 = Arg1
                                    Notify (\_SB.TZ1, 0x81) // Thermal Trip Point Change
                                }

                                Return (\_SB.TZ1._TC1 ())
                            }
                            ElseIf ((_T_1 == 0x04))
                            {
                                If (Arg2)
                                {
                                    \_SB.TZ1.TTC2 = Arg1
                                    Notify (\_SB.TZ1, 0x81) // Thermal Trip Point Change
                                }

                                Return (\_SB.TZ1._TC2 ())
                            }
                            Else
                            {
                                Return (0xFFFF)
                            }

                            Break
                        }
                    }
```

Other sister branches are this shape with TZ/Arg0/`_T_x` substituted:
TZ3 (0x03), TZ5 (0x05), TZ7 (0x07), TZ9 (0x09), TZ15 (0x0F),
TZ16 (0x10, +Arg3=1 `_CRT/TCRT`), TZ17 (0x11), TZ18 (0x12),
TZ19 (0x13, +`_CRT`), TZ20 (0x14), TZ21 (0x15), TZ22 (0x16),
TZ38 (0x26), TZ40 (0x28), TZ41 (0x29), TZ99 (0x63, +`_CRT`);
outer `Else { Return (0xFFFF) }` at surya:1527-1530. TZ20/21/22/38/41
branches return external refs (`\_SB.TZ20._PSV /* External reference */`
etc. — those zones are defined in other tables, THERMAL-AUDIT).
Commit: Silicium-ACPI `d95abf48088db3ee186d9c218d924fdfecd0673d`
(clone in `tmp/phase-thtz/` during this lane, removed at end; the
harness cross-checks the clone when present and falls back to the
hardcoded case set above).

## DT tsens nodes (`sm7150.dtsi`, mainline)

| Node | Line | compatible | reg regions | #qcom,sensors | #thermal-sensor-cells | IRQs |
|---|---|---|---|---|---|---|
| tsens0 | sm7150.dtsi:2222 | qcom,sm7150-tsens, qcom,tsens-v2 | TM 0x0c263000/0x1ff, SROT 0x0c222000/0x1ff (2224-2225) | 15 (2226) | 1 (2230) | SPI506 uplow, SPI508 critical (2227-2229) |
| tsens1 | sm7150.dtsi:2233 | qcom,sm7150-tsens, qcom,tsens-v2 | TM 0x0c265000/0x1ff, SROT 0x0c223000/0x1ff (2235-2236) | 10 (2237) | 1 (2241) | SPI507 uplow, SPI509 critical (2238-2240) |

Stock presentation differs (`sdmmagpie.dtsi:1474/1486` tsens0/1 at
SROT addresses 0xc222000/0xc223000); channel semantics agree —
stock zones use tsens0 ids 0-14 and tsens1 ids 0-9, the same ranges
the mainline zones below consume.

## Full sensor→zone ground truth (mainline `sm7150-samsung-a71.dts`, 32 zones)

Sensor column is the literal `thermal-sensors = <&label chan>` at
the file:line shown; re-derived by the harness, not copied prose.

| Zone | Sensor node | Channel | Source (sensor line) | In patch? |
|---|---|---|---|---|
| aoss-0-thermal | tsens0 | 0 | sm7150-samsung-a71.dts:82 | listed-missing |
| cpu-0-0-thermal | tsens0 | 1 | sm7150-samsung-a71.dts:100 | **TZ1 mapped** |
| cpu-0-1-thermal | tsens0 | 2 | sm7150-samsung-a71.dts:125 | listed-missing |
| cpu-0-2-thermal | tsens0 | 3 | sm7150-samsung-a71.dts:150 | listed-missing |
| cpu-0-3-thermal | tsens0 | 4 | sm7150-samsung-a71.dts:175 | listed-missing |
| cpu-0-4-thermal | tsens0 | 5 | sm7150-samsung-a71.dts:200 | listed-missing |
| cpu-0-5-thermal | tsens0 | 6 | sm7150-samsung-a71.dts:225 | listed-missing |
| cpuss-0-thermal | tsens0 | 7 | sm7150-samsung-a71.dts:250 | **TZ15 mapped** |
| cpuss-1-thermal | tsens0 | 8 | sm7150-samsung-a71.dts:268 | **TZ18 mapped** |
| cpu-1-0-thermal | tsens0 | 9 | sm7150-samsung-a71.dts:286 | **TZ3 mapped** |
| cpu-1-1-thermal | tsens0 | 10 | sm7150-samsung-a71.dts:311 | listed-missing |
| cpu-1-2-thermal | tsens0 | 11 | sm7150-samsung-a71.dts:336 | listed-missing |
| cpu-1-3-thermal | tsens0 | 12 | sm7150-samsung-a71.dts:361 | listed-missing |
| gpuss-0-thermal | tsens0 | 13 | sm7150-samsung-a71.dts:386 | **TZ5 mapped** |
| gpuss-1-thermal | tsens0 | 14 | sm7150-samsung-a71.dts:411 | listed-missing |
| aoss-1-thermal | tsens1 | 0 | sm7150-samsung-a71.dts:436 | listed-missing |
| cwlan-thermal | tsens1 | 1 | sm7150-samsung-a71.dts:454 | **TZ40 mapped** |
| audio-thermal | tsens1 | 2 | sm7150-samsung-a71.dts:472 | listed-missing |
| ddr-thermal | tsens1 | 3 | sm7150-samsung-a71.dts:490 | listed-missing |
| q6-hvx-thermal | tsens1 | 4 | sm7150-samsung-a71.dts:508 | listed-missing |
| camera-thermal | tsens1 | 5 | sm7150-samsung-a71.dts:526 | listed-missing |
| mdm-core-thermal | tsens1 | 6 | sm7150-samsung-a71.dts:544 | **TZ9 mapped** |
| mdm-dsp-thermal | tsens1 | 7 | sm7150-samsung-a71.dts:562 | listed-missing |
| npu-thermal | tsens1 | 8 | sm7150-samsung-a71.dts:580 | listed-missing |
| video-thermal | tsens1 | 9 | sm7150-samsung-a71.dts:598 | listed-missing |
| xo-thermal | pm6150_adc_tm | 0 | sm7150-samsung-a71.dts:617 | listed-missing |
| rfpa0-thermal | pm6150_adc_tm | 1 | sm7150-samsung-a71.dts:629 | listed-missing |
| rfpa1-thermal | pm6150_adc_tm | 2 | sm7150-samsung-a71.dts:641 | listed-missing |
| quiet-thermal | pm6150_adc_tm | 3 | sm7150-samsung-a71.dts:653 | listed-missing |
| conn-thermal | pm6150l_adc_tm_real | 0 | sm7150-samsung-a71.dts:665 | listed-missing |
| cam-ftherm-thermal | pm6150l_adc_tm_real | 1 | sm7150-samsung-a71.dts:677 | listed-missing |
| nvm-thermal | pm6150l_adc_tm_real | 2 | sm7150-samsung-a71.dts:689 | listed-missing |

Counts: **7 mapped, 25 listed-missing** (no TZ device exists for
them — inventing TZ numbers was rejected in THERMAL-AUDIT; they
keep the `0xFFFF` stub). TZ↔DTZONE links come from the `DTZONE`
markers in `acpi/extra-thermal.dsl` (TZ1 cpu-0-0, TZ3 cpu-1-0,
TZ5 gpuss-0, TZ9 mdm-core, TZ15 cpuss-0, TZ18 cpuss-1, TZ40 cwlan).

## Stock-android vs mainline conflicts (flagged, not re-decided)

Reused from THERMAL-AUDIT; harness re-verifies the counts, the
verdicts stay that lane's:

- Stock `sdmmagpie-thermal.dtsi` defines **52 zones** (49 with
  `thermal-sensors`): 25 tsens `*-usr`, 7 ADC, `lmh-dcvs-00/01`,
  `gpuss-max-step`, `cpu-0/1-max-step`, ten `cpu-*-step`,
  `aoss-lowc`, `cpu-1-0-lowf`, `npu-step`, `q6-hvx-step`,
  `quiet-therm-step`. Mainline has 32 zones, no LMH/step zones.
- quiet-thermal: stock skin trips 43000-58000 (`quiet-therm-step`)
  have no mainline counterpart (125000 only). Not encoded.
- lmh-dcvs-00/01: stock 95000 overridden by overlay r07 to
  `0x14c08` = 85000 (`sm7150-sec-a71-eur-overlay-r07.dts:4339,4349`;
  harness parses both). No mainline LMH zones. Not encoded.
- Overlay r07 adds **no** `thermal-sensors` refs (harness: 0);
  fragment@0 adds cooling-maps/BCL zones (`pm6150-tz`,
  `pm6150-bcl-lvl0/1/2`, `soc`) absent from mainline DT, targeted
  via `thermal_zones` at overlay:8179. Not encoded.
- ADC-TM5 stock channels are symbolic (`ADC_XO_THERM_PU2` etc.),
  mainline numeric 0-3/0-2 — same physical sensors, different
  numbering system again; none of the 7 mapped zones is ADC.

## Compile proof

`scripts/test-thtz-acpi.py`: applies the patch to a temp copy of
`extra-pep0.dsl` in `tmp/phase-thtz/harness/apply/`, builds
`a71.dsl + patched extra-pep0 + extra-thermal.dsl`, iasl 20251212:
**0 errors**, AML 9631 B, **PASS 31/31** after scratch cleanup
(32/32 with the sister clone present; that cross-check degrades
to an INFO fallback)
(`logs/phase-thtz-pyharness.log`). The thermal fragment is
required in the merge: the literal two-file merge
(a71.dsl + patched extra-pep0) fails iasl Error 6084
("Object does not exist \_SB.TZ1.TPSV" ×21,
`logs/phase-thtz-iasl-2file.log`) because the dispatch references
the TZ devices. Seed: S2ZN TZ3 channel 9+999=1008 (0x3F0) in a tmp
patched copy → **FAIL exit 1** (`logs/phase-thtz-seed.log`):
"chan=1008: not in DT ground truth" + triple/DTZONE mismatch.

## Integration / perfect-dedupe recipe (merge agent)

**Known collision (harness prints it, not a failure):**
`acpi/a71-perfect.dsl` defines `Device (PEP0)` (line 23) with
`_SUB/_CRS/GEPT/ROST` but **no THTZ method** (comment mention
only, line 19). `extra-pep0.dsl` completes the `a71.dsl` PEP0 stub
via `Scope (\_SB.PEP0)` redefining the same `_SUB/_CRS/GEPT/ROST`.
Do not merge both PEP0 lanes into one DSDT.

1. Pick ONE PEP0 lane:
   - **extra lane (proven here):** `a71.dsl` stub + patched
     `extra-pep0.dsl` + `extra-thermal.dsl`, in that order.
   - **perfect lane:** drop the `extra-pep0` Scope wholesale, and
     port this patch's `S2ZN` + `THTZ` body into perfect's
     `Device (PEP0)` (no literal THTZ duplicate to resolve there;
     re-run the harness checks against that base before shipping).
2. Keep `extra-thermal.dsl` in the same DSDT (see Error 6084 proof).
3. Arg3=1..4 stay `0xFFFF` until the thermal lane adds
   `TTSP/TTC1/TTC2/TCRT` Names + `_TSP/_TC1/_TC2/_CRT` methods to
   the 7 TZs; then extend branches per the sister quote above.
4. `_TMP` is still stub: wiring it to S2ZN/tsens MMIO needs qcpep
   temp-delivery semantics (THERMAL-AUDIT blocker, unchanged).
   Do not treat S2ZN as driver-consumed until qcpep7150 evidence
   appears.
