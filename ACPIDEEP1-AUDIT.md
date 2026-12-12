# ACPIDEEP1 audit — merged8 DSDT vs SM7150 kernel device-tree ground truth (discrepancy hunt)

Lane ACPIDEEP1. LIGHT only. NO EMULATION/QEMU, NO builds/compiles — **iasl NOT run this lane** (compare `.dsl` text + checker output only; see §0). Python stdlib only (`nice -n 10` ≤60s/run). Scratch only `tmp/phase-acpideep1/` (removed at end, verified absent). Logs: `logs/phase-acpideep1-*.log`. Harness: `scripts/test-acpideep1.py`.
PROVEN_DISCREPANCIES 3
**Verdict: 3 proven discrepancies (D1 LLC IRQ, D2 BAME IRQ, D3 QWLN window2), named below with both-side quotes. Everything else either CLEAR (agrees incl. stock included files the checker does not scan) or GAP (no DT counterpart by design / checker coverage gap). No speculation rows.**

## 0. Sources, checker actual, limits

- DSL ground truth this lane: `acpi/merged8/a71-merged8.dsl` (161791 B, sha256 4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4), 89 `Device` blocks parsed (direct-text extraction, nested children separate rows).
- Briefed AML (`merged8` AML 16357B sha 76b4f20f…68b): **ABSENT in searched trees** — `acpi/merged8/` contains only `a71-merged8.dsl`; no `*.aml` of 16357 B and no `vendor/` AML found (walked `vendor/` names + project `*.aml`: only `acpi/moorea-fixed/*.aml` 64–1921 B). GAP: AML not compared byte-wise; all verdicts are DSL-text vs DT-text. Do not treat briefed AML sha as verified here.
- Checker: `scripts/check-acpi.py` sha256 6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057 (matches briefed 6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057).
  - **This lane actual (CAP-compliant, iasl NOT run): `SUMMARY pass=73 fail=1 warn=44`, rc=1** (`logs/phase-acpideep1-checker-textonly.log`, run with `PATH=/nonexistent` so `shutil.which("iasl")` fails closed). Sole FAIL is exactly `FAIL iasl iasl not found on PATH` — checker-cited reason, not a DSL failure. WARN 44 vs historical 45 = the missing iasl-remarks WARN (no compile emitted it).
  - Historical full-checker output (checker output only, not re-run this lane): `logs/phase-checkint-merged8.log` and `logs/phase-fuzzfix1-merged8.log` both `SUMMARY pass=74 fail=0 warn=45` / `RESULT PASS` — matches briefed expect rc0 74/0/45. Difference textonly-vs-historical is exactly the iasl line (PASS→FAIL, −1 WARN): 74/0/45 → 73/1/44.
  - Checker default DT inputs (from its INFO lines): mainline `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` + `sm7150-samsung-a71.dts` + stock overlay `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` (reg_bases=245, spi=193, nodes=2092); stock `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi` + `sdmmagpie-usb.dtsi` + `sdmmagpie-camera.dtsi` (nodes=502). **Checker does not follow `#include`s** — this lane additionally scanned included stock files where a WARN pointed (see §2): `sdmmagpie-qupv3.dtsi`, `sdmmagpie-pinctrl.dtsi`, `sdmmagpie-coresight.dtsi`, `pm6150.dtsi` (both trees). All files <500KB; total scan well ≤10MB.
- Read: `acpi/HANGSYNTH221-AUDIT.md` (94515 B, 243 lines; no LLC/BAME/QWLN/SPMI/CPAS rows — hang registry carries no device-tree IRQ verdicts for D1–D3, so nothing there contradicts or confirms them; treated as background only).
- Method per check: (1) HID/UID duplicates internal to DSL; (2) _HRV vs DT node `version`/`revision` props; (3) _CRS Interrupt/Memory32Fixed vs DT `interrupts`/`reg` of base-mapped node (mainline, stock, board, overlay, included files); (4) _STA for UART/UFS/RTC; (5) _PS0/_PR0 refs vs defined PowerResource objects; (6) IRQ >919 scan both sides (ACPI = SPI+32, so >919 ⇔ SPI >887).
- Proven = DSL resource quoted (file:line) AND DT counterpart quoted (file:line, full owner node where IRQ-set absence is the claim) AND searched-tree absence where claimed (named files grepped). Checker WARN alone never counted.

## 1. Proven discrepancies (3)

### D1 — LLC `_CRS` IRQ 614 (SPI 582) has no DT owner; both LLCC nodes declare no interrupts
- DSL side: `acpi/merged8/a71-merged8.dsl:3015` `Memory32Fixed (ReadWrite, 0x09600000, 0x00050000)` and `:3016` `Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x00000266 }` (0x266 = 614 = SPI 582 + 32). Base/size themselves CLEAR: matches mainline third reg below exactly.
- DT side (owner node, complete): `sm7150.dtsi:2479-2485` `system-cache-controller@9200000 { compatible = "qcom,sm7150-llcc"; reg = <0 0x09200000 0 0x50000>, <0 0x09280000 0 0x50000>, <0 0x09600000 0 0x50000>; reg-names = "llcc0_base", "llcc1_base", "llcc_broadcast_base"; };` — no `interrupts` property. Stock owner: `sdmmagpie.dtsi:1507-1512` `qcom,llcc@9200000 { compatible = "qcom,llcc-core", "syscon", "simple-mfd"; reg = <0x9200000 0x450000>; reg-names = "llcc_base"; ... }` — also no `interrupts`.
- Absence search: `\b582\b` = 0 hits in `sm7150.dtsi`, `sm7150-samsung-a71.dts`, overlay r07, `sdmmagpie*.dtsi` (all), `sdmmagpie-camera.dtsi`, `sdmmagpie-usb.dtsi`. Checker concurs in WARN form: `irq-unmatched LLC line3016 ACPI-614 (SPI 582) not in any DTS interrupts/...` and `irq-trigger SKIP _SB.LLC matched=0/1; DT node(s) [system-cache-controller@9200000 (sm7150.dtsi:2479)] carry no comparable entry`.
- Discrepancy: DSL claims exclusive GIC IRQ 614 for LLC; no searched DT node owns SPI 582 or gives LLCC any IRQ. Either the IRQ is a firmware/sister-only routing DT never models (then DT ground truth cannot support it) or it is wrong. Counted proven on DT-vs-DSL texts as quoted.
- Harness spot re-check (§5) re-greps this pair live.

### D2 — BAME `_CRS` IRQ 199 (SPI 167) absent from owner `tmc_etr` node (DT IRQ is SPI 270 only) and unowned in searched trees
- DSL side: `a71-merged8.dsl:2955` `Memory32Fixed (ReadWrite, 0x06064000, 0x00015000)` and `:2956` `Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x000000C7 }` (0xC7 = 199 = SPI 167 + 32). Comment at `:2943-2944`: `BAME: CoreSight TMC-ETR BAM window. Debug only; no QDSS consumer in A71 DSDTs.`
- DT side (owner node): `sdmmagpie-coresight.dtsi:105-126` `tmc_etr: tmc@6048000 { ... reg = <0x6048000 0x1000>, <0x6064000 0x15000>; reg-names = "tmc-base", "bam-base"; ... interrupts = <GIC_SPI 270 IRQ_TYPE_EDGE_RISING>; interrupt-names = "byte-cntr-irq"; }`. Base/size CLEAR (second reg = DSL window exactly, also corroborated `sdmmagpie-usb.dtsi:124` `qcom,peer-bam-physical-address = <0x6064000>`).
- Absence search: `\b167\b` in `sdmmagpie*.dtsi` = only unrelated `sdmmagpie-gpu.dtsi:519 qcom,speed-bin = <167>`; in `sm7150.dtsi` only a comment `:1842`. No DT node owns SPI 167. Checker: `irq-unmatched BAME line2956 ACPI-199 (SPI 167) not in any DTS interrupts/...`.
- Discrepancy: owner node's sole DT IRQ is SPI 270; DSL BAME claims SPI 167 instead/in addition via a separate device on the bam-base sub-window. No searched DT text supports 167.

### D3 — QWLN `_CRS` second window `0x0C250000+0x10` has no DT `reg` counterpart in any searched tree
- DSL side: `a71-merged8.dsl:1497-1499` three windows: `0x18800000, 0x00800000` / `0x0C250000, 0x00000010` / `0x9A700000, 0x00180000`, then IRQs 0x01BE–0x01C9 (446–457).
- DT side: windows 1 and 3 CLEAR — `sdmmagpie.dtsi:2714-2716` icnss `reg = <0x18800000 0x800000>, <0xa0000000 0x10000000>, <0xb0000000 0x10000>` (reg-names membase/smmu_iova_base/smmu_iova_ipa) and mainline `sm7150.dtsi:2752` `reg = <0 0x18800000 0 0x800000>`; window 3 is DT reserved `wlan-msa` (`0x9a700000` size `0x180000`, checker `dt_reserved` list). IRQs 446–457 = SPI 414–425 CLEAR both trees (`sdmmagpie.dtsi:2719-2730`, `sm7150.dtsi:2755-2766`).
- Absence search: `c250000` = 0 hits in `sdmmagpie*.dtsi`, `sm7150.dtsi`, `sm7150-samsung-a71.dts`, overlay r07. Checker: `addr-unmatched QWLN line1498 0x0c250000+0x10 NOT found in any DTS reg base`.
- Discrepancy: 16-byte MMIO claim at 0x0C250000 with no DT reg anywhere searched (disjoint, contains no DT reg — unlike SPMI/GIO0/QGP sub/superset windows in §2 which resolve). Counted proven as an unmatched _CRS window vs DT ground truth; purpose/register identity unknowable from DT texts.

## 2. Checks that came out CLEAR (with resolving quotes — checker WARNs that are checker-coverage gaps, not discrepancies)

- **HID/UID duplicates: none.** Same-HID groups all carry distinct _UID (QCOM1409 MMU0 Zero/MMU1 One; QCOM1418 UARD 0x09/UAR4 0x04; QCOM140F SPI2 0x02/SP07 0x07; QCOM1411 I2C1 One/I2C3 0x03/I2C8 0x08/IC10 0x0A; QCOM149B IMM0/1; QCOM1412 ADC1/2; ACPI0007 CPU0–7 Zero..7; QCOM140A BAM1 One/BAME 0x0E; QCOM1493 QGP0 Zero/QGP1 One). Zero same-(HID,UID) pairs. Checker concurs: `PASS duplicate 0 duplicate paths among 655 objects`.
- **Missing _HID: intentional, not counted.** `_SB.AMSS.QWLN` (DSL `:1482-1484` comment: `No _HID (sisters have none; QCOM142B lives on the QCMS child, not in ACPI)`), `UFS0.DEV0`/`GPU0.MON0` (_ADR children), `URS0.USB0.RHUB(.PRT1)` (USB composite children). No top-level device lacks _HID.
- **_HRV (MMU0/MMU1 0x0001 @DSL299/400, GPU0 0x7C @1000, LLC 0x0001 @3010): no DT counterpart to contradict.** DT owner bodies (`iommu@15000000 sm7150.dtsi:2511`, `iommu@5040000 :1973`, `display-subsystem@ae00000 :1997`, LLCC `:2479`) contain no `version`/`revision` property (searched). CLEAR/gap: _HRV is an ACPI revision ID with no DT ground-truth field; nothing proven either way.
- **Stock CPAS SPI459 camera case: CLEAR.** DSL CAMP `:3212-3227` windows `0x0AC40000/0x1000, 0x0AC42000/0x5000, 0x0AC4A000/0x1000, 0x0AC4B000/0x1000`, IRQs `:3228-3239` `0x1EC, 0x1ED, 0x1EB` (492, 493, 491). DT stock: `sdmmagpie-camera.dtsi:1043-1047` CPAS `reg = <0xac40000 0x1000>, <0xac42000 0x6000>` + `interrupts = <0 459 0>` (459+32=491 ✓). Checker main-pool WARN (`irq-unmatched CAMP ACPI-491`) is pool coverage only; checker stock-aware 5e: `PASS irq-complete _SB.CAMP exact gic-n=3 ... source-set=stock:sdmmagpie-camera.dtsi nodes=[cam_cci0..., cam_cci1..., qcom,cam-cpas@ac40000]`. Note (not counted): DSL second window size 0x5000 vs DT reg 0x6000 — DSL claims a sub-window of the DT reg; subset windows also occur at QGP0/1 and are not treated as discrepancies.
- **SPI2 SE1: CLEAR via stock include checker does not scan.** DSL `:672-674` base 0x884000 IRQ 634 (=SPI602). Mainline stub `sm7150.dtsi:2345-2347` has reg only (checker SKIP source), but stock included `sdmmagpie-qupv3.dtsi:195-208` `qupv3_se1_spi: spi@0x884000 { reg = <0x884000 0x4000>; ... interrupts = <GIC_SPI 602 0>; }` ✓.
- **I2C3 SE2: CLEAR.** DSL `:693-695` 0x888000 IRQ 635 (=SPI603). Board `sm7150-samsung-a71.dts:2053-2057` `&qupv3_se2_i2c { compatible = "qcom,geni-i2c"; interrupts = <GIC_SPI 603 IRQ_TYPE_LEVEL_HIGH>; }` and stock `sdmmagpie-qupv3.dtsi:71-74` same ✓.
- **GIO0 TLMM: CLEAR via stock include.** DSL `:285-287` `0x03400000, 0x00DC2000`, IRQ 240 (=SPI208). Stock `sdmmagpie-pinctrl.dtsi:14-18` `tlmm: pinctrl@3400000 { reg = <0x03400000 0xdc2000>, ...; interrupts = <0 208 0>; }` exact ✓. (Mainline west bank 0x3500000 @`sm7150.dtsi:1306` is the field DSL comment at `:271-275` explicitly rejects for stock hardware.)
- **QGP0/QGP1 GPI-DMA: CLEAR (sub-windows, IRQ subsets).** DSL QGP0 `:2973-2976` base 0x00804000 IRQs 276/278/280 (=SPI244/246/248); DT `gpi_dma0: dma-controller@800000` `sm7150.dtsi:2282-2290` reg `0x00800000/0x60000`, interrupts SPI244–251 (DSL = even subset within mask). QGP1 `:2993-2996` 0x00A04000 IRQs 312/314/316 (=SPI280/282/284); DT `gpi_dma1@a00000 :2299-2307` SPI279–284,293,294 ✓. Stock twins `sdmmagpie.dtsi:1098-1101,1114-1117` same sets.
- **SPMI window + IRQ481: CLEAR.** DSL SPMI `:104` window `0x0C400000, 0x02800000` covers DT spmi regs `sm7150.dtsi:2495-2499` (core 0xc440000, chnls 0xc600000, obsrvr 0xe600000, intr 0xe700000, cnfg 0xc40a000) — superset arbiter window, sister-verbatim per comment `:96-99`. The arbiter IRQ SPI481 (=ACPI 513) is carried by DSL PM01 `:175-177` `Interrupt ... { 0x00000201 }` (also `0x201`=513 ✓), matching DT `sm7150.dtsi:2502` `interrupts = <GIC_SPI 481 IRQ_TYPE_LEVEL_HIGH>`. Checker addr-unmatched WARN is base-not-a-reg-base only.
- **_STA always-on (UART/UFS/RTC): CLEAR.** UARD `:656` and UAR4 `:1433` _STA Return(0x0F); SPI2/I2C1/I2C3/I2C8/SP07/IC10 likewise 0x0F. UFS0 has no _STA (ACPI default present) and board DT enables it: `sm7150-samsung-a71.dts:1563-1569` `&ufs_mem_hc { ... status = "okay"; }` with DSL IRQ 297 = DT ufshc SPI265+32 ✓ (`sm7150.dtsi:1552` node). UAR4 board `&qupv3_se3_4uart :2001-2009` `interrupts-extended = <&intc GIC_SPI 604 ...>, <&tlmm 41 ...>; status = "okay"` vs DSL `:1424-1429` IRQ 0x027C=636 (604+32 ✓) + GpioInt pin41 ✓. UARD overlay hsuart `status = "ok"` @a88000 (overlay-r07:5747) vs DSL IRQ 387 = SPI355 ✓. RTC PRTC `:219-221` _STA Return(0x0B) (present+functional); DT RTC exists both trees: stock `pm6150.dtsi:513` `pm6150_rtc: qcom,pm6150_rtc { compatible = "qcom,qpnp-rtc"; ...`, mainline `pm6150.dtsi:145-146` `pm6150_rtc: rtc@6000 { compatible = "qcom,pm8941-rtc";`.
- **_PS0/_PR0 power states: CLEAR — none exist to reference undefined resources.** DSL-wide search: `Method (_PS0/_PR0...)` = 0 hits (only comments mention _PS0 at `:1753` and `:2399`). Sole defined PowerResource: `PowerResource (WRST, 0x05, 0x0000)` at `:1527` inside QWLN, referenced by QWLN `_PRR` Package `{ \_SB.AMSS.QWLN.WRST }` at `:1492` — defined ✓. No _PS0/_PR0/_PS3 method references any undefined name.
- **GIC/SPI >919: CLEAR.** DSL max Interrupt number = 639 (MPCS csiphy3; 159 DSL IRQs total). DT max SPI: mainline 644, stock 607 (parser pools). Nothing approaches 919 (SPI 887). Checker dsl-int guard (FUZZFIX1 oversize-int handling in `scripts/check-acpi.py:833-842`) emitted no `dsl-int` FAIL on merged8.
- **IRQ completeness elsewhere: CLEAR where checker maps.** Checker textonly log PASS lines include exact sets for UFS0, SDC2 (mainline sdhc2 [236,254]; stock sdhci node parses empty — board/mainline is the matching ground truth), SP07/I2C1/I2C8/IC10/UAR4/UARD exact-1, MMU0/MMU1 (SPI sets identical; DT PPI entries are not GIC_SPIs and checker excludes them), GPU0 IRQ115=SPI83 (`sm7150.dtsi` mdss), GSI/IPA v8-split exact, BAM1 304, CAMP/JPGE/MPCS stock-exact (MPCS DSL [509,510,511,639] = stock csiphy0–3 SPIs 477,478,479,607+32). USB0 DSL [165,162,518,520,521] = DT dwc3/ssusb IRQs plus PDC-translated `pdc_acpi=[518,520,521]` (checker INFO line).

## 3. Gaps (not discrepancies — no DT counterpart expected in searched trees, or checker pool limits)

- No-base firmware/mailbox devices (checker SKIP source-set=none): PEP0 (IRQs 37,64,65,421,538–541), AMSS (298), GLNK (202,204,481,483,606,608), ADSP (194), CDSP (610). These are firmware/mailbox constructs with no MMIO base to map to a DT node; completeness unverified by checker and by this lane. Not counted.
- Header-only Moorea service stubs (HID, no _CRS): COEX, RMNT/MBRG/RMAT/CCID/GPS/RVRM family, SEN2, AUDS, ARPC/ARPD, SSDD, RFS0, TFTP, PDSR, IPC0, RPEN, BTNS, AGR0, TSC1, SPK1, IMM0/1, ADC1/2 (see table GAP rows). DT has no counterpart node by design; HID binding is to Moorea INFs, not DT compatibles.
- Checker coverage gaps resolved this lane by included files (not DSL faults): SPI2 (sdmmagpie-qupv3.dtsi), GIO0 (sdmmagpie-pinctrl.dtsi), BAME base (sdmmagpie-coresight.dtsi — base CLEAR, IRQ D2 stands), CAMP/JPGE (camera stock pool already applied by checker 5e).
- AML absent (see §0): briefed 16357B AML sha 76b4f20f…68b not found on disk; DSL-vs-DT text is the only comparison made. If that AML exists elsewhere, D1–D3 verdicts could in principle differ in compiled form (they should not: sources quoted are the DSL definitions).
- _HRV has no DT field (see §2): cannot be proven or refuted from DT.
- HANGSYNTH221 carries no rows for LLC/BAME/QWLN/SPMI/CPAS (0 hits each): D1–D3 are new findings relative to that registry, not contradictions of it.

## 4. Per-device table (DSL direct-text; DT node at first _CRS base, mainline then stock)

| Device | HID·UID·HRV | DSL bases | DSL IRQs (ACPI) | DT node at base | Verdict |
|---|---|---|---|---|---|
| _SB.PEP0 L43 | QCOM1419 | — | 538,540,539,541,37,421,64,65 | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.ABD L70 | QCOM1427·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.SPMI L90 | QCOM140C·One | 0xc400000 | — | — (no DT node at first base) | CLEAR (window covers DT spmi regs; IRQ481 on PM01) |
| _SB.SCM0 L121 | QCOM140B·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.PMIC L128 | QCOM142E | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.PM01 L164 | QCOM1430·One | — | 513 | — | CLEAR (IRQ513 = DT SPMI SPI481, carried here not on SPMI) |
| _SB.PMAP L193 | QCOM142F | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.PRTC L212 | ACPI000E | — | — | — | CLEAR (_STA 0x0B present; DT pm6150_rtc) |
| _SB.GIO0 L276 | QCOM140D·Zero | 0x3400000 | 240 | — (no DT node at first base) | CLEAR (stock pinctrl@3400000 SPI208) |
| _SB.MMU0 L299 | QCOM1409·Zero·HRV0x0001 | 0x15000000 | 97,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,213,214,215,216,217,218,219,220,221,222,223,224,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445 | — | CLEAR |
| _SB.MMU1 L400 | QCOM1409·One·HRV0x0001 | 0x5040000 | 261,263,396,397,398,399,400,401,402,403 | — | CLEAR |
| _SB.UFS0 L429 | QCOM24A5·Zero | 0x1d84000 | 297 | — | CLEAR (no _STA = default present; board &ufs_mem_hc okay SPI265) |
| _SB.UFS0.DEV0 L452 | — | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.SDC2 L460 | QCOM2466·One | 0x8804000 | 236,254 | — | CLEAR |
| _SB.UCS0 L505 | QCOM14A9·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.URS0 L550 | QCOM1497·Zero | 0xa600000 | — | — | CLEAR |
| _SB.URS0.USB0 L562 | — | — | 165,162,518,520,521 | — | CLEAR (composite child; IRQs incl. PDC 518/520/521) |
| _SB.URS0.USB0.RHUB L579 | — | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.URS0.USB0.RHUB.PRT1 L582 | — | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.UARD L639 | QCOM1418·0x09 | 0xa88000 | 387 | — | CLEAR (_STA 0x0F; overlay hsuart ok @a88000 SPI355) |
| _SB.SPI2 L661 | QCOM140F·0x02 | 0x884000 | 634 | — | CLEAR (stock qupv3 se1_spi SPI602) |
| _SB.I2C3 L682 | QCOM1411·0x03 | 0x888000 | 635 | — | CLEAR (board a71 SPI603 + stock qupv3) |
| _SB.SP07 L703 | QCOM140F·0x07 | 0xa80000 | 385 | — | CLEAR |
| _SB.I2C1 L739 | QCOM1411·One | 0x880000 | 633 | — | CLEAR |
| _SB.I2C8 L759 | QCOM1411·0x08 | 0xa84000 | 386 | — | CLEAR |
| _SB.TSC1 L781 | STFT556A | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.SPK1 L906 | TAS256X·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.IC10 L947 | QCOM1411·0x0A | 0xa8c000 | 388 | — | CLEAR |
| _SB.IMM0 L976 | QCOM149B·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.IMM1 L983 | QCOM149B·One | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.GPU0 L994 | QCOM143A·Zero·HRV0x7C | 0xae00000 | 115 | — | CLEAR |
| _SB.GPU0.MON0 L1001 | — | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.ADC1 L1049 | QCOM1412·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.ADC2 L1182 | QCOM1412·One | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.AGR0 L1316 | ACPI000C | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.BTNS L1336 | ACPI0011·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU0 L1372 | ACPI0007·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU1 L1374 | ACPI0007·One | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU2 L1376 | ACPI0007·0x02 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU3 L1378 | ACPI0007·0x03 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU4 L1380 | ACPI0007·0x04 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU5 L1382 | ACPI0007·0x05 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU6 L1384 | ACPI0007·0x06 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CPU7 L1386 | ACPI0007·0x07 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.UAR4 L1413 | QCOM1418·0x04 | 0x88c000 | 636 | — | CLEAR (_STA 0x0F; board &qupv3_se3_4uart okay, SPI604+TLMM41) |
| _SB.BTH0 L1438 | QCOM1471 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.AMSS L1466 | QCOM141E | — | 298 | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.AMSS.QWLN L1485 | — | 0x18800000,0xc250000,0x9a700000 | 446,447,448,449,450,451,452,453,454,455,456,457 | — | PROVEN D3 |
| _SB.COEX L1538 | QCOM145F | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.RPEN L1566 | QCOM14E0 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.GLNK L1576 | QCOM148D·Zero | — | 483,204,608,481,202,606 | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.IPC0 L1604 | QCOM140E | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.PILC L1617 | QCOM14DF | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.PDSR L1625 | QCOM14DC | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.TFTP L1634 | QCOM148B | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.SSDD L1643 | QCOM1422 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.RFS0 L1655 | QCOM1417 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.ARPC L2566 | QCOM1460 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.ADSP L2576 | QCOM141D | — | 194 | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CDSP L2596 | QCOM1423 | — | 610 | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.ARPD L2655 | QCOM148A | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.AUDS L2704 | QCOM14D2·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.QSM L2716 | QCOM1420 | 0x97f00000 | — | — | CLEAR |
| _SB.SEN2 L2742 | QCOM149F | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.GSI L2813 | QCOM1483·Zero | 0x1e04000 | 464 | — | CLEAR |
| _SB.TREE L2834 | QCOM1476·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.IPA L2845 | QCOM1470·Zero | 0x1e40000,0x1e47000 | 343 | — | CLEAR |
| _SB.BAM1 L2926 | QCOM140A·One | 0x1dc4000 | 304 | — | CLEAR |
| _SB.BAME L2945 | QCOM140A·0x0E | 0x6064000 | 199 | — (no DT node at first base) | PROVEN D2 |
| _SB.QGP0 L2963 | QCOM1493·Zero | 0x804000 | 276,278,280 | — (no DT node at first base) | CLEAR (gpi_dma0 sub-window, SPI244/246/248 subset) |
| _SB.QGP1 L2983 | QCOM1493·One | 0xa04000 | 312,314,316 | — (no DT node at first base) | CLEAR (gpi_dma1 sub-window, SPI280/282/284 subset) |
| _SB.LLC L3005 | QCOM148C·HRV0x0001 | 0x9600000 | 614 | — | PROVEN D1 |
| _SB.RMNT L3070 | QCOM14A1 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.MBRG L3079 | QCOM1407 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.RMAT L3089 | QCOM1408 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CCID L3100 | QCOM14A7 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.GPS L3112 | QCOM1472·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.RVRM L3124 | QCOM14A8 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.CAMP L3197 | QCOM1435·0x1B | 0xac40000,0xac42000,0xac4a000,0xac4b000 | 492,493,491 | qcom,cam-cpas@ac40000 (sdmmagpie-camera.dtsi:1036) | CLEAR (stock camera CPAS SPI459) |
| _SB.JPGE L3404 | QCOM1436·0x17 | 0xac4e000,0xac52000 | 506,507 | cam_jpeg_enc: qcom,jpegenc@ac4e000 (sdmmagpie-camera.dtsi:921) | CLEAR (stock camera jpeg) |
| _SB.DBUS L3533 | QCOM14CF | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.DPLB L3553 | QCOM1477 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.MPTM L3559 | QCOM14AF | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.QCDB L3566 | QCOM1461 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.QDCI L3572 | QCOM1413 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.QDIG L3579 | QCOM1414 | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |
| _SB.MPCS L3587 | QCOM14A4·0x18 | 0xace0000,0xace2000,0xace4000,0xace6000 | 509,510,511,639 | — | CLEAR |
| _SB.SSVC L3669 | QCOM1491·Zero | — | — | — | GAP (no _CRS base; header/firmware child, no DT counterpart expected) |

## 5. Harness / seed / cleanup

`scripts/test-acpideep1.py` (stdlib, `nice -n 10`, ≤60s, no iasl): asserts audit tokens incl. `PROVEN_DISCREPANCIES 3`, D1/D2/D3 names, checker actuals (textonly `pass=73 fail=1 warn=44` rc1 iasl-line + historical `pass=74 fail=0 warn=45`), DSL/checker sha256 tokens, CPAS SPI459 pair; live spot re-check of ONE quoted pair (D1): re-greps DSL LLC block for `0x00000266`/0x09600000 and re-reads both DT LLCC node bodies asserting no `interrupts` property and no `582` in the searched DT files. Live checks are text-only (no iasl, no compile).
- Normal: PASS rc0 (`logs/phase-acpideep1-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-acpideep1/seed-audit.md`, count token flipped `PROVEN_DISCREPANCIES 3`→`PROVEN_DISCREPANCIES 4`): FAIL rc1 expected (`logs/phase-acpideep1-seed.log`); seed copy self-cleans its file.
- Post-cleanup rerun: PASS rc0 (`logs/phase-acpideep1-harness-postclean.log`), seed FAIL (`logs/phase-acpideep1-seed-postclean.log`), scratch absent verified (`logs/phase-acpideep1-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-acpideep1-cleanup-final.log`, `SCRATCH_ABSENT_OK`). Aborted ASSETS318 scratch `tmp/phase-assets318/` and its logs also removed this lane (redirect).
Deliverables only: this audit, `scripts/test-acpideep1.py`, `logs/phase-acpideep1-*.log`.
