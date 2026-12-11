# A71 DSDT audit — every resource traced to a source

DSDT: `acpi/a71.dsl` (compiles: `iasl`, 0 errors, 1 warning — SDC2 `_DIS`
without `_SRS`, mirrored from surya; 19 style remarks mirroring sister
`_CRS` methods). Compile log: `logs/phase2-iasl.log`.

PSUB choice: **`SEC07150`** — SEC (Samsung Electronics) + 07150 family
suffix used by `IDP07150`/`QRD07150`/`CLS07150` in the Moorea BSP and
`IDP07180` (SM7125) in a52q's DSDT. Distinct from every existing value;
INF patch adds `SUBSYS_SEC07150`. OEM IDs mirror surya verbatim
(`QCOMM` / `SDM7150 `, rev 3) to pair with Moorea common FACP.

Sources, abbreviated:
- **dtsi** = `sm7150.dtsi` in local mainline checkout
  (`/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/`),
  line numbers as read in phase 2.
- **a71dts** = `sm7150-samsung-a71.dts`, same directory (local tree; the
  upstream `sm7150-samsung-a715f.dts` on sm7150-mainline `next` was the
  phase-1 citation — values cross-checked identical for nodes used).
- **surya/a52q** = decompiled DSDTs in Silicium-ACPI@d95abf4
  (`Platforms/Xiaomi/surya/Decompiled/DSDT.dsl`,
  `Platforms/Samsung/a52q/Decompiled/DSDT.dsl`).
- **INVENTORY.md** = this project's phase-1 inventory (Lineage overlay
  r07 + hakios baseline measured values).

GIC convention: ACPI Interrupt() numbers below = GIC_SPI + 32 (both
sisters and Windows convention; verified per-node).

| Device (HID) | Resource | Value | Source |
|---|---|---|---|
| PEP0 (QCOM1419) | none (stub) | — | surya:559 PEP0 header only; thermal methods deliberately omitted, phase-3 |
| SPMI (QCOM140C) | none | — | surya:39056 stub fields (_CID/_UID/_CCA) |
| SCM0 (QCOM140B) | none | — | surya:39018 |
| PMIC (QCOM142E) | _DEP SPMI, _STA 0x0B | — | surya:275 (PMCF method omitted) |
| PM01 (QCOM1430) | no _CRS | — | surya:317 stub; its _CRS IRQ 0x201 is SM7125 wiring, NOT copied (unresolved for A71) |
| PMAP (QCOM142F) | _DEP PMIC | — | surya:394 header pattern |
| GIO0 (QCOM140D) | MMIO 0x03500000+0x300000, IRQ 240 (SPI208) | dtsi:973-979 (reg/interrupts) |
| MMU0 (QCOM1409) | MMIO 0x15000000+0x100000; 81 IRQs SPI 65,96–118,181–192,315–343,398–413 (+32) | dtsi:2061-2067ff "IRQ list from stock DTB"; single SMMU only — surya MMU1 (0x05040000) is SM7125, omitted |
| UFS0 (QCOM24A5) | MMIO 0x01D84000 len 0x14000, IRQ 297 (SPI265) | dtsi:1124-1128 HC reg 0x3000 + PHY @1D87000; len 0x14000 and DEV0 child mirror surya:110 (covers HC+PHY aperture). INVENTORY.md:54-55 |
| SDC2 (QCOM2466) | MMIO 0x08804000+0x1000, IRQs 236 (SPI204 hc) + 254 (SPI222 pwr), GpioInt TLMM88 ActiveHigh | dtsi:1984-1989; cd GPIO88 a71dts:1463 ("final A71 overlay revision moves card detect to TLMM GPIO 88"); surya:206 shape (its pins 0x80/0x45 NOT copied) |
| UCS0 (QCOM14A9) | stub, _DEP PEP0 | surya:42658; A71 pm6150_typec enabled (a71dts &pm6150_typec) |
| URS0 (QCOM1497) | MMIO 0x0A600000 len 0xFC100 (dtsi reg) | dtsi:1242-1244; surya:42232/a52q:53173 pattern (they use len 0xFFFFF) |
| URS0.USB0 | IRQs 0xA5,0xA2,0x206,0x208,0x209; RHUB/PRT1 _UPC/_PLD | surya:42257ff verbatim (SM7150-family DWC3 wake/HS IRQs) |
| UARD (QCOM1418) | MMIO 0x00A88000+0x4000, IRQ 387 (SPI355), _UID 9 | dtsi:1960-1963 (qupv3_se8_2uart); INVENTORY.md:54 ttyHS8. Surya UARD wake GpioInt pin 0x2D omitted — no such pin in A71 dts uart0 node (a71dts &uart0: pinctrl only) |
| IC00 (QCOM1411) | MMIO 0x00880000+0x4000, IRQ 633 (SPI601), _UID 0 | dtsi:1903-1906 (qupv3_se0_i2c); enabled in a71dts (&i2c0; child tas2562 = audio amp, out of scope, no child device emitted) |
| IC07 (QCOM1411) | MMIO 0x00A84000+0x4000, IRQ 386 (SPI354), _UID 7 | dtsi:1946-1949 (qupv3_se7_i2c). Touch child NOT emitted: SEC Y771 (hakios, measured) vs ST FTS vs Synaptics populations conflict — INVENTORY.md:36-48. Controller only |
| IC09 (QCOM1411) | MMIO 0x00A8C000+0x4000, IRQ 388 (SPI356), _UID 9 | dtsi:1969-1972 (i2c9); enabled in a71dts (child fsa4480 mux, no child emitted) |
| GPU0 (QCOM143A) | stub: _CLS package {1,3,0,0}, _HRV 0x7C, MON0 | surya:30018 header mirror. Placeholder only — no GPU accel claimed. Display path = UEFI GOP / simplefb @0x9C000000 (a71dts:53). DXKM INF gets SEC07150 line (phase-2 INF scope) but driver bind to Samsung panel init is unproven |
| BTNS (ACPI0011) | GpioInt PM01 pin 2, ActiveLow, ExclusiveAndWake; _DSD one volume-up entry (0xE9) | a71dts:717 pm6150l gpio2 GPIO_ACTIVE_LOW KEY_VOLUMEUP; entry shape mirrors surya/a52q BTNS _DSD volume-up entry — field semantics unverified on A71. Volume-down = PON resin (a71dts:1275), not a PMIC GPIO pin: omitted |
| CPU0–7 (ACPI0007) | _UID 0–7, _STA 0x0F | surya:39495 pattern minus _LPI (phase-3). 2×A76+6×A55: INVENTORY.md:17 |

## Deliberately absent (phase 2)

- **Touch child on IC07** — population conflict (SEC Y771 / ST FTS /
  Synaptics), INVENTORY.md:36-48. Needs per-unit board-ID.
- **Charger / fuel gauge** — s2mu106 vs s2mu107 populations conflict,
  INVENTORY.md:59-68. Safety-relevant; no nodes emitted.
- **SPI GENI SE6** (0xA80000, fingerprint etspi) — fingerprint out of
  scope; controller omitted until needed.
- **WLAN/BT ACPI nodes** — QCMS subsystem devices are phase-3; the
  SEC07150 INF lines land ahead of them (see patches/).
- **GIC/timer** — from Moorea common APIC/GTDT tables, not DSDT.
- **Regulators** — RPMH resources are created by the PMIC driver
  (QCOM142E/QCOM142F stubs); no regulator devices emitted in phase 2.
- **PEP0 thermal/power methods, PMIC PMCF, CPU _LPI** — sister DSDTs
  carry large method bodies; stubs here satisfy enumeration only.
  Windows boot on this DSDT alone is unproven.
