# A71 phase-3b fragment audit — every resource traced

Fragment: `acpi/extra-wlan-bt.dsl` (devices UAR4, BTH0, AMSS+QWLN,
COEX). Compile proof: `scripts/test-extra-acpi.sh` merges a temp
copy of `acpi/a71.dsl` + fragment → iasl 0 errors, 1 pre-existing
warning (SDC2 `_DIS`/`_SRS`, phase-2), 27 remarks (19 pre-existing +
8 new `_CRS` style remarks mirroring phase-2 pattern), 3509-byte AML
(phase-2 alone: 2831). Log: `logs/phase3b-iasl.log`.
`acpi/a71.dsl` itself untouched.

GIC convention: ACPI `Interrupt()` = GIC_SPI + 32 (phase-2 AUDIT.md).

## Sources (exact files)

| Abbrev | Source |
|---|---|
| surya | Silicium-ACPI@d95abf4 `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7125) |
| a52q | Silicium-ACPI@d95abf4 `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (SM7125) |
| morea | windows_silicon_qcom_moorea@3a2f39b (SM7150 QRD/IDP BSP; INFs UTF-16LE) |
| dtsi | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` |
| a71dts | same tree `sm7150-samsung-a71.dts` |
| sd7150 | same host android tree `arch/arm64/boot/dts/qcom/` (sdmmagpie = SM7150 base): `sdmmagpie.dtsi`, `sdmmagpie-qupv3.dtsi` |
| r07 | same tree `arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` (Lineage kernel@1ba7a90 shape) |

## WLAN architecture (load-bearing, read first)

There is **no ACPI WLAN device** in surya or a52q, and none is
emitted here. Moorea WLAN INF matches `QCMS\VEN_QCOM&DEV_142B[&SUBSYS_*]`
(morea `Drivers/WLAN/qcwlan7150.inf:30-34`) — a QCMS-bus child the
qcsubsys driver creates under AMSS from INF registry data
(morea `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf:191-202`
`AMSS_Children_MSM`: `Desktop\0 _HID="QCOM142B"`, DeviceType 0x12,
_UID 0, _ADR 0; same at :222-230, :251-259, :292-300). The DSDT-side
WLAN part is the AMSS/QWLN resource holder. WLAN is therefore
**not SDIO/PCIe-attached in ACPI**: SDC2 (microSD) and any PCIe are
unrelated; WCN3990 registers sit at `0x18800000` as a platform
device (dtsi wifi node) behind the modem subsystem / CNSS PIL path
in Windows drivers (qcwlan strings: `WlanQueryAcpiMsaMemory`,
`cnss_open_tree_target`, `WLANMDSP.MBN` path reg inf:95). No SDIO
function, PCIe root, or DiagPort node is invented.

## Per-resource trace

| Fragment device | Resource | Value in fragment | Traced source |
|---|---|---|---|
| UAR4 (QCOM1418) | _HID/_UID/_CCA/_DEP | QCOM1418, _UID 4, _CCA 0, _DEP {PEP0,MMU0} | surya:27122-27132 verbatim (a52q:38357-38367 same, HID differs — see conflicts) |
| UAR4 | MMIO | 0x0088C000+0x4000 | surya:27137-27140; A71: dtsi:1925-1927 (`qupv3_se3_4uart` reg stub), sd7150 `sdmmagpie-qupv3.dtsi:132-135` (SE3 HS-UART), r07:8216 SE3 symbol→fragment@27 enabled r07:2752-2758 |
| UAR4 | IRQ | 636 (0x27C) | surya:27141-27144; SPI604 = sd7150 `sdmmagpie-qupv3.dtsi:145` (`&pdc GIC_SPI 604`) + mainline stub has no IRQ (omitted there, not a conflict) |
| UAR4 | GpioInt wake | TLMM 41, Edge ActiveLow PullDown | surya:27145-27150 pin 0x29; A71: sd7150 `sdmmagpie-qupv3.dtsi:145-146` (`<&tlmm 41 0>` wake IRQ pair) |
| UAR4 | _STA | 0x0F | surya:27155-27158. **Conflict:** a52q UAR4 _STA is 0x0B (a52q:38390-38393). surya value kept; a52q HID is the SM7125-spelling family (`QCOM0818`, a52q:38359) — not usable for Moorea 7150 INF |
| BTH0 (QCOM1471) | _HID/_SUB/_DEP | QCOM1471, `_SUB`=PSUB, _DEP {PEP0,PMIC,UAR4} | surya:43718-43727 verbatim; INF target morea `qcbtfmuart7150.inf:44-47` (+ phase-2 SEC07150 line in `patches/moorea-a71-subsys.patch`) |
| BTH0 | _PRW/_S0W/_S4W | {0,0}, 0x02, 0x02 | surya:43728-43734 verbatim |
| BTH0 | _CRS UartSerialBusV2 | 115200 (0x1C200), 8-N-1, 0xC0, LE, HW flow, 0x20/0x20, `\_SB.UAR4` | surya:43735-43746 verbatim. Runtime 3.2 Mbaud from INF (`qcbtfmuart7150.inf:98-99`), not ACPI |
| BTH0 | _STA | 0x0F | surya:43748-43751. **Conflict:** a52q BTH0 HID is `QCOM0871` (a52q:54615) — SM7125 spelling, would not match Moorea 7150 INF; surya spelling used |
| AMSS (QCOM141E) | _HID/_CCA | QCOM141E, _CCA 0 | surya:29381,29390 (a52q:40893 HID is `QCOM081E`, conflict — same spelling issue) |
| AMSS | _SUB | alias PSUB (**divergence**) | Sisters carry **no** `_SUB` on AMSS (surya:29379-29401, a52q:40882-40904). Added deliberately: qcsubsys reads parent `_SUB` (string `_SUB` in qcsubsys7150.sys; INF AMSS lines carry `&SUBSYS_IDP07150` etc, morea qcsubsys7150.inf:55-59) so the QCMS WLAN child gets `SUBSYS_SEC07150` and matches the phase-2 patched WLAN INF line. **Gap:** qcsubsys INF itself has no SEC07150 AMSS line yet — see PHASE3B.md integration steps |
| AMSS | _DEP | {PEP0} only (**trimmed**) | Sisters: _DEP {GLNK,PILC,RFS0,RPEN,SSDD} (surya:29382-29389). None of those exist in phase-2 a71.dsl, so referencing them breaks the merge compile. Trimmed + TODO(phase4) in fragment comment |
| AMSS | _CRS IRQ | 298 (0x12A), Edge | surya:29391-29401; A71: SPI266 — dtsi:2582 (`remoteproc_mpss` interrupts-extended) and sd7150 `sdmmagpie.dtsi:2653` (`pil_modem` GIC_SPI 266) |
| AMSS.QWLN | _ADR/_DEP/_PRW/_S0W/_S4W/_PRR | 0; {PEP0,MMU0}; {0,0}; 2; 2; WRST | surya:29403-29421 verbatim (a52q:40906-40924 identical) |
| QWLN | MMIO1 | 0x18800000+0x800000 | surya:29426-29429 + a52q:40929-40932; A71: dtsi:2304-2307 wifi@18800000 reg, sd7150 `sdmmagpie.dtsi:2714` icnss membase |
| QWLN | MMIO2 | 0x0C250000+0x10 | surya:29430-29433 + a52q:40933-40936 **only**. **Not found** in any A71 DT searched (dtsi/a71dts/sd7150/r07). Kept verbatim from both sisters (identical on two boards ⇒ likely family constant picked up by both stock DSDTs), flagged sisters-only/unverified-on-A71. Phase-4 must confirm against an SM7150 IDP DSDT or drop it |
| QWLN | MMIO3 (wlan MSA) | **0x9A700000+0x180000 (A71 value)** | A71: dtsi:309-312 `wlan_msa_mem`, r07:4171 fragment@58 same reg, dtsi:2321 wifi memory-region. **Conflict preserved:** surya uses 0x97500000+0x180000 (surya:29434-29437), a52q 0x93900000+0x200000 (a52q:40937-40940) — both SM7125 values, neither copied |
| QWLN | IRQs | 446-457 (0x1BE-0x1C9), 448 (0x1C0) ExclusiveAndWake, rest Exclusive Level | surya:29438-29485 (a52q:40941-40988 identical); A71: SPI414-425 — dtsi:2309-2320 and sd7150 `sdmmagpie.dtsi:2719-2730` (CE0-CE11 named) |
| QWLN | WRST PowerResource | empty _ON/_OFF/_RST, sys 5 level 0 | surya:29490-29503 verbatim (bodies empty in stock too). Sisters' WRST `_STA` scope (surya:29515-29528) needs `\_SB.SOID`/`\_SB.PLST` — absent in a71.dsl, omitted + TODO |
| COEX (QCOM145F) | _HID/_SUB only | QCOM145F | surya:29508-29511 (created via nested `Scope(\_SB)` inside AMSS; emitted directly under \_SB here — same namespace path). INF: morea `QcLteCoexMgr7150.inf:35` plain `ACPI\QCOM145F` |
| PEP0 | — | **not redefined** | a71.dsl already has the phase-2 PEP0 stub (QCOM1419). No PMCF/_LPI/PEP thermal bodies copied — sisters carry them as large method bodies tied to GLNK/PILC/RPEN (surya PEP0 from :559, PMIC PMCF :289-312); inventing them is out of scope and would reference absent devices |

## Duplicate-name / resource conflicts vs phase-2 a71.dsl

Checked programmatically (regex over both files):

- Device names: base {PEP0,SPMI,SCM0,PMIC,PM01,PMAP,GIO0,MMU0,UFS0,
  DEV0,SDC2,UCS0,URS0,USB0,RHUB,PRT1,UARD,IC00,IC07,IC09,GPU0,MON0,
  BTNS,CPU0-7} vs fragment {UAR4,BTH0,AMSS,QWLN,COEX} → **zero
  collisions**. Note UARD (SE8 debug, _UID 9) and new UAR4 (SE3 BT,
  _UID 4) are distinct devices — BT must not reuse UARD.
- MMIO windows: new 0x88C000, 0x18800000, 0x0C250000, 0x9A700000 —
  none overlap any phase-2 window (0x880000 IC00 is adjacent:
  SE0 0x880000+0x4000, SE1/SE2 skipped, SE3 0x88C000 starts after
  SE2's 0x888000+0x4000 — no overlap).
- IRQs: new {298, 446-457, 636} — zero overlap with phase-2 set
  (MMU0's list ends at 445; UFS0 is 297, so AMSS 298 is free).

## Deliberately absent

- ACPI QCOM142B WLAN device (QCMS child, see above), SDIO-WLAN,
  PCIe-WLAN, DiagPort — no traced DSDT form on any sister.
- AMSS _DEP completion (GLNK/PILC/RFS0/RPEN/SSDD), WRST _STA,
  PEP0/PMIC/CPU power bodies, FMSL (QCOM146F, surya:43708 FM radio
  transport — out of WLAN/BT scope), GPS (QCOM1472), ADSP/CDSP/SSDD/
  QSM subsystem stubs (modem start chain beyond AMSS — phase-4
  decides; qcsubsys also binds QCOM141D/1420/1422/1423, morea
  qcsubsys7150.inf:46-52).
- Touch/charger nodes — research only in PHASE3B.md (populations
  conflict; see there).
