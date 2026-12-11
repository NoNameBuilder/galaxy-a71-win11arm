# A71 DSDT Perfect Audit

Old: `acpi/a71.dsl` (phase-2, 466 lines) → New: `acpi/a71-perfect.dsl`.
New file compiles with iasl 20251212: **0 errors, 0 warnings**, 57 remarks
(all 2120/2173 "create named objects in method" from sister-style
`Name (RBUF...)` inside `_CRS`, 2× 2089 PRTC unused fields, 1× 2106).
AML decompiled (`iasl -d`) and device/resource diff checked: no duplicate
paths, all new `_CRS` present in AML. Log: `logs/phase-acpi-perfect-iasl.log`.
Patch: `patches/a71-dsl-perfect.patch` (old → perfect).

Rules applied: no invented addresses/voltages/IRQs. Every added/changed
resource traces to a source below. Unproven sister bodies (IDP tables,
board-specific pins) stay absent or stub+TODO. Conflicts preserved, never
silently picked (see UNRESOLVED).

## Source legend

| Tag | File |
|---|---|
| LIVE | `/home/signalss/a71/hakios-devices/a71/tmp/live.dts` — stock A71 live FDT dump |
| DTSI | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` |
| PM6150 | `.../qcom/pm6150.dtsi` (mainline, same dir) |
| PM6150L | `.../qcom/pm6150l.dtsi` (mainline, same dir) |
| A71DTS | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| OVR | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` (stock r07) |
| SURYA | `Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` @ d95abf4 (SM7125 IDP07150) |
| A52Q | `Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl` @ d95abf4 (SM7325 IDP07180) |
| MOOREA | `windows_silicon_qcom_moorea` @ 3a2f39b, `Drivers/SOC/.../*.inf` |

## Old → perfect, line by line

| Device | Resource | Old (a71.dsl) | Perfect (a71-perfect.dsl) | Source file:line |
|---|---|---|---|---|
| PEP0 | `_SUB` | absent (Alias only via PSUB name elsewhere) | `Method (_SUB) { Return (\_SB.PSUB) }` | SURYA:1540-1561 pattern; PSUB=`SEC07150` a71.dsl:12 |
| PEP0 | `_CRS` | absent | 8 Interrupts: TSENS 538,540,539,541 (Level, ExclusiveAndWake); RSC 37 (Level); AOSS 421 (Edge); LMH 64,65 (Level) | DTSI:2227-2228 (tsens0 SPI506/508), DTSI:2238-2239 (tsens1 SPI507/509), DTSI:996-998 (apps_rsc SPI5), DTSI:2333-2336 (aoss_qmp SPI389 Edge), DTSI:2277 (lmh big SPI33), DTSI:2290 (lmh little SPI32); GSI=SPI+32. Order/flags mirror SURYA:1563-1604 minus last IRQ (see UNRESOLVED #7) |
| PEP0 | `GEPT`, `ROST` | absent | `GEPT` returns 1; `ROST` name | SURYA:1618-1625 (GEPT DATA=1), SURYA:1627 + AGR0 _OST SURYA:42730-42733 |
| PEP0 | THTZ/INTR/PGDS/STND/CTPM bodies | absent | **still absent (stub)** | SURYA:563-1700+ encode IDP07150 thermal/power tables (e.g. INTR MMIO 0x17911008/0x0C300000 SURYA:1634-1664); no SM7150/Samsung evidence to retarget |
| ABD | whole device | absent | **ADDED** HID QCOM1427, UID0, `_DEP {PEP0}`, GenericSerialBus opregion, `AVBL`+`_REG` | SURYA:253-271 verbatim; MOOREA `Drivers/SOC/ACPI/qcabd.inf` binds ACPI\QCOM1427 |
| SPMI | `_CRS` | absent | `Memory32Fixed 0x0C400000 len 0x02800000` | SURYA:39056-39073 and A52Q:50086-50103 identical; all SM7150 arbiter regs inside window: DTSI:2045-2050 / LIVE:3862 (core 0xC440000/0x1100, chnls 0xC600000/0x2000000, obsrvr 0xE600000/0x100000, intr 0xE700000/0xA0000, cnfg 0xC40A000/0x26000) |
| SPMI | `CONF` | absent | sister 26-byte buffer verbatim | SURYA:39075-39085 = A52Q:50105-50115; slave table {0,1}+{4,5} matches PM6150 slave0 PM6150:37-39 / PM6150L slaves 4,5 PM6150L:41 + lsid5 |
| PMIC | `PMCF` | absent | `PMCF` CFG0 `{0x03,{0,1},{0x10,0x10},{4,5}}` | SURYA:289-313 = A52Q PMCF; pairs = PM6150 (0,1) + PM6150L (4,5): PM6150:37-39, PM6150L:41 |
| PM01 | `_CRS` | absent ("A71 dtsi gives no standalone GIC line") | `Interrupt Level 0x201` | SURYA:330-340 = A52Q:404-414 identical; same PM6150L gpio@c000 slave4: PM6150L:95-103 |
| PM01 | `_DSM` | absent | GPIO-controller `_DSM` (func0→0x03, func1→{0,1}) | SURYA:342-389 = A52Q:416-463; rewritten clean ASL, semantics identical (old decompiled form gave iasl 3115/3107/3134) |
| PMAP | `_DEP` | `{PMIC}` | `{PMIC, ABD, SCM0}` | SURYA:396-401 = A52Q:470-475 |
| PMAP | `_STA`, `GEPT`, `_CRS` | absent | `_STA 0x0B`; `GEPT`→2; `_CRS` Buffer {0x79,0x00} | SURYA:402-423 = A52Q:476-497 |
| PRTC | whole device | absent | **ADDED** ACPI000E RTC: `_DEP {PMAP}`, `_STA 0x0B`, `_GCP`=4, `_GRT`/`_SRT` via ABD.ROP1 field | SURYA:426-483 (only `_DEP` string form `\"\\_SB.PMAP\"` converted to reference); PM6150 RTC exists: PM6150:145-149 (rtc@6000) |
| GIO0 | `_CRS` MMIO | 0x03500000 len 0x300000 | **0x03400000 len 0x00DC2000** | LIVE:10421-10425 stock `pinctrl@3400000 reg <0x3400000 0xdc2000>`, SPI 0xd0=208. Old value = mainline west bank DTSI:973-979 — **conflicts with stock**, stock wins |
| GIO0 | `_CRS` IRQ | 240 Shared | 240 Shared (unchanged) | LIVE:10425 SPI208 → GSI240; DTSI:979 agrees on IRQ |
| GIO0 | `OFNI` | absent | `OFNI` returns "w" | SURYA:39125-39132 = A52Q:50159-50166 |
| GIO0 | `GABL`/`_REG`, `_AEI`/`_E75` | absent | **still absent** | Sister `_REG` has no opregion here (iasl 3079); `_AEI` pin 0x75/GPU notify SURYA:39143-39155 is SM7125/7325 wake routing, no A71 evidence |
| MMU0 | `_CRS` MMIO+IRQs | 0x15000000/0x100000, 81 Level IRQs | unchanged (verified correct) | LIVE:10107-10117 (0x41,0x60-0x76,0xB5-0xC0,0x13B-0x157,0x18E-0x19D, flags 0x04=LevelHigh) = DTSI:2061-2140 list; GSI=SPI+32 matches old list exactly |
| MMU0 | `_DEP` | `{PEP0}` | unchanged | SURYA:29706-29709 `_DEP {MMU1}` is SM7125 chained-SMMU topology; SM7150 nodes independent (LIVE:10107) |
| MMU1 | whole device | absent | **ADDED** HID QCOM1409 UID1, `_DEP {PEP0}`, MMIO 0x05040000/0x10000, Level IRQs 261,263,396-403 | DTSI:1545-1560 adreno_smmu (SPI 229,231,364-371 → GSI+32); LIVE:17518-17520 kgsl-iommu@5040000/0x10000; shape mirrors SURYA:29950-30002 MMU1 |
| UFS0 | `_CRS` | 0x01D84000/0x14000 IRQ297 | unchanged (verified) | LIVE:3733-3737 HC 0x1D84000/0x3000 + ICE 0x1D90000/0x8000 (end = 0x1D98000 = old window end), SPI0x109=265→297; SURYA:124-131 same window/IRQ |
| SDC2 | `_CRS` | 0x08804000/0x1000, IRQs 236/254, GpioInt TLMM88 Edge ActiveHigh | unchanged (verified) | LIVE:3639-3644 (0xCC=204, 0xDE=222 → 236/254); DTSI:1984-1989; cd pin88: A71DTS:1456-1463 sdhc2 node |
| SDC2 | `_DIS` | present alone → iasl 3141 warning | **removed** (with `_SRS` trial; `_SRS` alone triggers missing-`_PRS` 3141) | Optional methods, no state; SURYA:248-250 keeps `_DIS` but does not compile warning-free on current iasl |
| UCS0 | `_CRS` GpioIo | absent (stub) | **still absent (stub kept)** | Sister pin 0x68=104 SURYA:42669-42674 would be **wrong on A71**: gpio104 = fuel_irq OVR:5010-5016. CCOT/HPDF shim SURYA:42679-42720 needs SB names/CC semantics unverified → omitted |
| URS0 | `_CRS` MMIO len | 0x000FC100 | **0x000FFFFF** | LIVE:15783-15786 ssusb@a600000 reg len 0x100000; SURYA:42250-42256 ACPI len 0xFFFFF. Old len was mainline DWC3 core DTSI:1244 |
| USB0 | `_CRS` IRQs | 0xA5,0xA2,0x206,0x208,0x209 | unchanged (verified) | LIVE:15792 glue 489/130/486/488 via PDC (518/520/521 = 0x206/208/209) + LIVE:15818 dwc3 0x85=133→165=0xA5; DTSI:1266-1274 |
| USB0 | `_DSM` | absent | USB-controller `_DSM` (func0: 0x1D/0x01 by Arg1; 2,3→0; 4→2) | SURYA:42337-42410+; rewritten clean ASL, semantics identical |
| USB0.PRT1 | `_PLD` | no PLD_Panel | added `PLD_Panel="BACK"` | SURYA:42310 = A52Q:53230 |
| UARD | `_CRS`, `_UID` | 0xA88000/0x4000 IRQ387 UID9 | unchanged (verified) | LIVE SE8 node / DTSI:1960-1963 (SPI355→387); UID9 matches SURYA:27165+A52Q UARD; no wake GpioInt: A71DTS:1502-1507 uart0 has none (surya pin0x2D SURYA:27183-27188 omitted) |
| IC00→I2C1 | name+`_UID` | IC00 UID0 @0x880000 IRQ633 | **I2C1 UID1** (addr/IRQ unchanged) | MMIO→slot map identical on both sisters: SURYA:27263-27286 SPI1@0x880000 UID1, A52Q:38429 I2C1@0x880000 UID1; LIVE:7863-7866 SE0 IRQ0x259=601→633; A71 SE0=I2C A71DTS:1540-1552 |
| SPI2 | whole device | absent | **ADDED** SE1 SPI 0x884000/0x4000 IRQ634 UID2 `_DEP {PEP0,MMU0}` | LIVE:8005-8016 spi@0x884000 IRQ0x25A=602→634; slot2 by sister formula (wrap0 pos+1: SURYA 880000→1, 888000→3, 88C000→4); stock child ese_spi OVR:6667-6676 (controller only, no child added) |
| I2C3 | whole device | absent | **ADDED** SE2 I2C 0x888000/0x4000 IRQ635 UID3 | SURYA:27199-27229 identical addr/IRQ/UID; LIVE:7899-7902 IRQ0x25B=603→635; stock NFC bus OVR:6643-6652 pn547 (controller only) |
| SP07 | whole device | absent | **ADDED** SE6 SPI 0xA80000/0x4000 IRQ385 UID7 `_DEP {PEP0,MMU0}` | LIVE:8243-8251 spi@0xa80000 IRQ0x161=353→385; slot7 by sister formula (wrap1 pos+7: A88000→9, A8C000→10); stock child etspi OVR:6558-6575 (controller only) |
| IC07→I2C8 | name+`_UID` | IC07 UID7 @0xA84000 IRQ386 | **I2C8 UID8** (addr/IRQ unchanged) | A52Q:38483 I2C8@0xA84000 UID8 IRQ0x182=386 identical; DTSI:1946-1949 SE7 SPI354→386 |
| IC09→IC10 | name+`_UID` | IC09 UID9 @0xA8C000 IRQ388 | **IC10 UID0x0A** (addr/IRQ unchanged) | SURYA:27231-27261 = A52Q:38511 IC10@0xA8C000 UID0x0A IRQ388; DTSI:1969-1972 SE9 SPI356→388 |
| GPU0 | `_CLS` | Package {1,3,0,0} | **unchanged** (trial scalar 0x0003000000000000 SURYA:30023 → iasl Error 6105 "_CLS: Package required"; reverted) | iasl 20251212 on current file |
| GPU0 | `_CRS`/`_DEP` | absent (placeholder) | still absent (placeholder kept) | Sister _CRS SURYA:30046-30060+ windows (0xAE00000 MDSS-composite) map to SM7125 display layout, not proven for A71; `_DEP` references IMM0/1,PILC,RPEN,TREE which do not exist here |
| ADC1 | whole device | absent | **ADDED** HID QCOM1412 UID0 `_DEP {SPMI,PMIC}` + sister _CRS/ADDV/GENP/VGIO/VTGN | SURYA:43754-43885; A52Q:54649 same-length block (HID family differs); PM6150 ADC slave0 PM6150:121-124; MOOREA `VoltageCurrentMonitoring/qcadc7150.inf` binds QCOM1412 |
| ADC2 | whole device | absent | **ADDED** HID QCOM1412 UID1 (PM6150L ADC) | SURYA:43887+; PM6150L ADC slave4 PM6150L:52-55 |
| AGR0 | whole device | absent | **ADDED** ACPI000C `_PUR {1,0}`, `_OST`→PEP0.ROST | SURYA:42722-42734 = A52Q:53642-53654 |
| BTNS | `_CRS`+`_DSD` | pin2 Edge ActiveLow, entry {0,0,1,0x0C,0xE9} | unchanged | A71DTS:715-722 vol-up pm6150l gpio2. Now resolvable: PM01 gained _CRS/_DSM. Sister 3-button map SURYA:43585+ does not match A71 single-button evidence → not copied (UNRESOLVED #5) |
| CPU0-7 | devices | presence only, flat under \_SB | unchanged | Moorea PPTT references CPUs by Processor ID (APIC), flat layout safe. Sister SYSM/CLUS `_LPI` FFixedHW IDs are SM7125/IDP values; no SM7150 PSCI domain-id evidence in DTSI/LIVE → no `_LPI` copied (UNRESOLVED #3) |
| SCM0 | — | HID QCOM140B UID0 `_STA 0x0F` | unchanged | SURYA:39018-39027 same shape |
| SDC1 | — | absent | still absent | A71 has no eMMC; sdhc_1 is stub-only DTSI:480-482. SURYA:150-204 SDC1 is conditional-emmc topology |
| BAT1/BCL1 | — | absent | still absent | Sister BAT1 capacity SURYA:491-497 is board-specific; A71 FG is Samsung s2mu106/107 on I2C (conflict, UNRESOLVED #2), not PM6150 QG/BCL |

GENI slot map (both sisters, MMIO → _UID): wrap0 0x880000→1,
0x884000→2 (formula), 0x888000→3, 0x88C000→4, 0x890000→5;
wrap1 0xA80000→7 (formula), 0xA84000→8, 0xA88000→9, 0xA8C000→10,
0xA94000→12. Sources: SURYA:27122-27329, A52Q:38357-38543.

## UNRESOLVED (preserved, not silently picked)

1. **TLMM bank description.** Stock LIVE is one region 0x3400000/0xDC2000
   (sdmmagpie-pinctrl); mainline DTSI:973-979 describes west/north/south
   banks at 0x3500000/0x3900000/0x3D00000. Perfect follows stock.
   Moorea qcgpio7150 driver bank expectations (`OFNI`="w") unverified
   against this single-region layout.
2. **Fuel gauge / charger.** s2mu106 vs s2mu107 populations conflict
   (OVR fragments @39/@116/@133/@146). No BAT1/BCL/charger devices added.
3. **CPU idle (`_LPI`).** No SM7150 PSCI domain IDs in DTSI/LIVE/Lineage
   atoll. Sister FFixedHW entries (0xFFFFFFFF, 2, 0x40000003...) are
   SM7125/IDP — not copied. CPUs presence-only.
4. **PEP0 thermal/power bodies + ThermalZones.** Sister TZ0-TZ99/THTZ
   couple to SYSM.CLUS hierarchy and IDP trip tables (e.g. TPSV 0x0EC4).
   A71 dtsi thermal zones exist (A71DTS:79-240ff) but Windows PEP
   zone→sensor mapping for Samsung board is unevidenced. PEP0 stub
   carries only proven SM7150 wakeup IRQs.
5. **BTNS `_DSD` semantics.** Old single-entry map kept. Sister map has
   3 buttons (pins 0/0x209/1, usages 0x0D/0x81/0xE9/0xEA SURYA:43585+);
   A71 evidences only vol-up (pm6150l gpio2). Entry field semantics
   (first fields 0,0 vs sister 1,x) unverified.
6. **GENI `_UID`→clock table.** Slot map proven across SM7125+SM7325
   sisters for identical MMIO bases; Moorea qci2c7150/qcspi7150/qcuart7150
   driver-internal SE/clock table keyed by `_UID` not independently
   verified (binary-only). SPI2/SP07 slots (2/7) are formula-derived
   (no sister device at 0x884000/0xA80000).
7. **PEP0 `_CRS` last sister IRQ.** SURYA:1599-1602 IRQ 0x265=613
   (SPI581) has no SM7150 DTSI/LIVE match — omitted. Remaining 8 matched.
8. **UCS0.** Sister GpioIo pin104 conflicts with A71 fuel_irq gpio104
   (OVR:5010-5016); CCOT/HPDF shim semantics + SB state names unverified
   for A71 Type-C (PM6150 pdphy PM6150:561ff exists, ACPI shim mapping
   unknown). Stub kept so URS0 `_DEP` resolves.
9. **SE3/SE4 UARTs.** 0x88C000 (UAR4-shape, IRQ636, wake pin41 per
   LIVE:7962 interrupts-extended) and 0x890000 exist in stock FDT but
   `status="disabled"` with no overlay child found. Possibly BT-host
   UARTs — owned by parallel WLAN/BT fragment; not added here.
10. **SE5.** 0x894000 slot (wrap0 pos4→slot5 is 0x890000; DTSI mainline
    defines no SE4/SE5 nodes) — no A71 evidence, absent.
11. **GPU0 `_CRS`.** Display/GPU composite windows differ per sister;
    A71 DXKM bind unproven. Placeholder kept; MMU1 now present so a
    future `_DEP` can be added once GPU firmware path is proven.
12. **PML0 (QCOM14B4).** MOOREA PMIC INF lists ACPI\QCOM14B4 next to
    QCOM142E, and A52Q:354-388 has PML0 with `_STA Zero` (I2C-attached
    second PMIC on SM7325). SM7150 PM6150L is SPMI slave4/5 already
    covered by PMIC PMCF+PM01; surya (same PMIC pair) has no PML0.
    Omitted; flagged.
13. **Clocks.** No ACPI clock devices exist in either sister DSDT
    (GCC/QUP clocks are PEP/RPMH-handled by Moorea drivers via their
    own tables). A71: no clock devices added — by sister evidence,
    not by omission.
14. **Regulators.** No ACPI regulator devices in sisters either;
    PM6150/PM6150L RPMH regulators (A71DTS:794,887) are RPMH/PEP
    resources. Represented in ACPI only via PMIC/PM01/PMAP/ABD/PRTC/ADC.
15. **Pre-existing conflicts** (unchanged from phase-2 AUDIT.md):
    touch populations, RAM size, vol-down PON-resin omission,
    live-FDT vs stock-DTB region notes.

## Files

- `acpi/a71-perfect.dsl` — corrected DSDT (this audit's "perfect" column)
- `acpi/PERFECT-AUDIT.md` — this file
- `patches/a71-dsl-perfect.patch` — `a71.dsl` → `a71-perfect.dsl`
- `logs/phase-acpi-perfect-iasl.log` — iasl 20251212 full log (0E/0W)
- `acpi/a71.dsl` untouched.
