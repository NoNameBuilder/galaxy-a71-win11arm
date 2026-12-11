# Display (MDP/DSI) ACPI audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope: `acpi/extra-display.dsl` + `scripts/test-display-acpi.py`
only. No base DSDT, fragment, or FD file edited. Host-only, no device.

## Verdict: NEGATIVE — no MDP/DSI ACPI device exists to add

Neither sister DSDT defines a standalone MDP, DSI, DSS or DISP device.
On both sisters the MDSS window, its interrupt, and the display-output
list live inside `GPU0` (`QCOM143A` surya / `QCOM083A` a52q), and the
Moorea SM7150 reference tables likewise know only `\_SB.GPU0`. A71's
perfect DSDT already mirrors that shape (GPU0 header-only, no `_CRS`),
deliberately. Windows display on A71 is therefore the UEFI GOP path,
not an ACPI display device. `extra-display.dsl` is a comment-only
(zero-device) include; inventing a `DISP`/`MDP` node would need an
invented HID, match no INF, and re-claim the `0x0AE00000` window that
sister `GPU0._CRS` already owns.

Proof: `scripts/test-display-acpi.py` → `logs/phase-display-harness.log`
(**PASS**, exit 0; seeded invented device → FAIL, exit 1,
`logs/phase-display-harness-negative.log`).

Sources (line numbers as read for this audit):

- **surya / a52q** = Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d
  `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (45,806 lines) /
  `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (56,701 lines), cloned to
  `tmp/phase-display/Silicium-ACPI/` this lane (scratch, removed after;
  the harness re-clones automatically if absent)
- **moorea** = same clone, `Silicon/Qualcomm/Moorea/Decompiled/IORT.dsl`,
  `Silicon/Qualcomm/Moorea/DSDT_Minimal.asl` (69 lines; the clone carries
  no decompiled Moorea `DSDT.dsl`)
- **dtsi** = `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`
- **a71dts** = same dir, `sm7150-samsung-a71.dts`
- **r07** = `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`
- **perfect** = `acpi/a71-perfect.dsl`; **extra-gpu** = `acpi/extra-gpu.dsl`

## Q1 — Sister evidence: display is GPU0-internal, GOP-only in UEFI

Grep over both sister DSDTs (harness check 3; full device list in
`logs/phase-display-probe.log`, GPU0 blocks in
`logs/phase-display-sister-gpu0.log`):

| Pattern | surya | a52q |
|---|---|---|
| `Device (...)` names matching MDP/DSI/DISP/MDSS, or `DSS<digit>` | 0 of 118 devices | 0 of 122 devices |
| `\bMDP\b` | 0 | 0 |
| `DSS0` | 0 | 0 |
| `Device (GPU0)` | 1 (surya:30018) | 1 (a52q:41603) |

Exact sister quotes:

- surya GPU0 header (surya:30018-30024):
  `Device (GPU0)` / `Name (_HID, "QCOM143A")` / `_CLS 0x0003000000000000`
  / `_HRV 0x7C`, child `MON0` `_ADR Zero` (surya:30025-30031).
- a52q GPU0 header (a52q:41603-41609): same shape, HID `QCOM083A`
  (SM7125 value), `_HRV 0x7C`, `MON0`.
- MDSS window inside `GPU0._CRS`, both sisters identical first entry:
  `Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)`
  (surya:30050-30053, a52q:41635-41638), followed by IRQ `0x73`
  (surya:30058-30061, a52q:41643-41646). The window
  `0xAE00000..0xAF51000` folds in everything display: mdss
  `0xAE00000+0x1000`, mdp `0xAE01000+0x8F000` (ends `0xAE90000`), vbif
  `0xAEB0000`, dp `0xAE90000`, dsi0 `0xAE94000` — all A71 DT regs below.
- Display-output list also GPU0-internal: `Name (_DOD, Package (0x01)
  { 0x00024321 })` (surya:38609-38612, a52q:49648-49651), where
  `0x24321` is the `AVS0` child `_ADR` (surya:38613-38615) — a camera
  AVStream child (`CHDV` names "QCOM_AVStream_7150" / "Qualcomm Camera
  AVStream Mini Driver", surya:38633-38656), not a panel device.
- Resource-class strings under `GPU0.RESI` name the display resources
  as GPU0 resources: `"MDP_REGS","DISPLAY"` (surya:30121-30122,
  a52q:41706-41707), `"VSYNC_INTERRUPT","DISPLAY"` (surya:30135-30136).
- Sister `GPU0._CRS` does carry one panel-adjacent descriptor —
  `GpioIo (Shared, PullUp, ..., "\\_SB.GIO0", ...) { 0x0021 }`
  (surya:30102-30107, a52q:41687-41692) — but pin `0x21`=33 is
  surya/a52q wiring, not A71 panel pins 11/10 (see GPIO-AUDIT.md:48).
  It is a shape precedent only; it cites no A71 pin.

False hits, checked and excluded:

- `QDSS` (surya:41207 HID `QCOM145A`, a52q:52032 HID `QCOM085A`) is the
  trace/debug subsystem: `_STA` returns 0 / 0x0B (surya:41217-41220),
  `_CRS` = IRQs `0x12E`/`0x43` + windows `0x06000000`/`0x16000000`/
  `0x07000000` (surya:41226-41245). Debug, not display; the harness
  device-name grep (`MDP|DSI|DISP|MDSS` substring or `DSS<digit>`
  fullmatch) correctly does not count it.
- `DSI` text hits (surya:37108+, a52q:48679+) are `</DSI>` fragments of
  an XML config blob inside PEP0 buffers, not devices.
- `mdss` string hits (surya:3807 `"mdss_core_gdsc"`, surya:4385+
  `"disp_cc_mdss_*_clk"`) are PEP0 clock/power-episode names, not
  devices.
- Moorea reference: `IORT.dsl:234` names only `\_SB.GPU0` (and
  `GPU0.AVS0` at IORT:1043); `DSDT_Minimal.asl` defines no GPU/display
  device at all.

Why perfect does not copy sister `GPU0._CRS` (already decided, not
reopened here — GPU-AUDIT.md, MERGE-REPORT.md collisions #1/#2): sister
bases `0x5060000` (A71 DT GMU reg is `0x506A000`, dtsi:1496),
`0x508D000`, `0x88E0000`, `0xC200000` have no A71 dtsi reg base, and the
`_DEP` chain (surya:30033-30045: MMU0, MMU1, IMM0, IMM1, PEP0, PMIC,
PILC, RPEN, TREE, SCM0) is unsatisfiable on the A71 DSDT. Perfect keeps
GPU0 header-only (perfect:705-720: HID `QCOM143A` at :711, `_CLS`
`Package(0x04)` at :714, `MON0` at :716-719).

## Q2 — A71 DT mdss / panel table (traced, emits nothing)

Note IRQ shape: the mdss node is itself an interrupt controller
(`interrupt-controller`, dtsi:1585). MDP/DSI0/DP IRQs are mdss-local
cells (`<0>`, `<4>`, `<12>`), not GIC SPIs; only `SPI 83` reaches the
GIC. ACPI conversion seen on sisters: `83 + 32 = 115 = 0x73`, exactly
the first `GPU0._CRS` interrupt above — cross-check that the sister
window's IRQ is the mdss parent IRQ, Level (dtsi:1584).

| Node / item | Reg base+size | IRQ | Source |
|---|---|---|---|
| mdss `display-subsystem@ae00000`, `qcom,sm7150-mdss` | `0x0AE00000 + 0x1000` | GIC SPI 83 LEVEL_HIGH; `iommus = <&apps_smmu 0x800 0x440>` | dtsi:1569-1585 (:1571 reg, :1579 iommus, :1584 irq) |
| mdp `display-controller@ae01000`, `qcom,sm7150-dpu` | mdp `0x0AE01000 + 0x8F000`; vbif `0x0AEB0000 + 0x2008` | mdss-local `<0>` (`interrupt-parent = <&mdss>`) | dtsi:1592-1613 (:1594-1595 reg, :1612-1613 irq) |
| sde_dp `displayport-controller@ae90000` | `0x0AE90000` +0x200/+0x200/+0x600, `0xAE90A00`, `0xAE91000` (+0x600 each) | mdss-local `<12>` | dtsi:1669-1678; disabled, no DP alt-mode on A71 (dtsi:1664-1668, :1707) |
| dsi0 `dsi@ae94000`, `qcom,sm7150-dsi-ctrl` | `0x0AE94000 + 0x400` | mdss-local `<4>`; `phys = <&mdss_dsi0_phy>` | dtsi:1754-1776 (:1757 reg, :1760 irq) |
| dsi0 phy `phy@ae94400`, `qcom,dsi-phy-10nm` | `0x0AE94400+0x200`, `0x0AE94600+0x280`, `0x0AE94A00+0x1E0` | — | dtsi:1819-1824 |
| board enables | `&mdss`, `&mdp` status okay | — | a71dts:1693-1699 |
| `&dsi0` | `vdda-supply = <&pm6150l_l3>` (1.144–1.232 V) | — | a71dts:1701-1704 |
| panel `samsung,s6e3fa9-amb667um06` | `reg = <0>` (DSI virtual channel, not MMIO) | — | a71dts:1706-1708 |
| panel reset | `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>` | TLMM 11 | a71dts:1710 |
| panel rails (phandles) | `vddi-supply = <&panel_vddi>`, `vddr-supply = <&panel_vddr>` | — | a71dts:1711-1712 |
| panel link | `data-lanes = <0 1 2 3>` (4 lanes) | — | a71dts:1725-1728 |
| dsi0 phy supplies | `vdds-supply = <&pm6150_l4>` (both phys) | — | a71dts:1730-1737 |
| TE pin state | `pins = "gpio10"`, `function = "mdp_vsync"`, bias-pull-down | TLMM 10 (mux, not gpio-API) | a71dts:1173-1179 |
| reset pin state | `pins = "gpio11"`, `function = "gpio"`, bias-disable | TLMM 11 | a71dts:1181-1186 |
| OCTA vddi fixed regulator | `gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>`, enable-active-high, boot-on; no voltage (off-SoC rail) | TLMM 69 | a71dts:776-782 |
| OCTA vddr fixed regulator | `gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>`, enable-active-high, boot-on; no voltage | TLMM 64 | a71dts:784-790 |
| boot framebuffer | `framebuffer@9c000000`, simple-framebuffer 1080×2400 `a8r8g8b8` | — | a71dts:53-60 |
| r07 panel node | `ss_dsi_panel_S6E3FA9_AMB667UM06_FHD`, `dsi_cmd_mode`, ctrl/phy num 0 | — | r07:7267-7273, :7298, :7414-7415 |
| r07 panel GPIOs | `qcom,platform-reset-gpio = <0xffffffff 0xb 0x0>` = TLMM11; `qcom,platform-te-gpio = <0xffffffff 0xa 0x0>` = TLMM10; `samsung,ub-con-det = <0xffffffff 0x42 0x0>` = TLMM66 | TLMM 11/10/66 | r07:7418-7420; `tlmm` fixup r07:8198 resolves fragment@138 cells to `tlmm` |
| r07 panel timing | width `0x438`=1080, height `0x960`=2400 | — | r07:7429-7430 |
| r07 OCTA rails | `fixed_reg_octa_vddi` `gpio = <0xffffffff 0x45 0x0>` = TLMM69 (fragment@142); `fixed_reg_octa_vddr` `gpio = <0xffffffff 0x40 0x0>` = TLMM64 (fragment@143) | TLMM 69/64 | r07:7751-7760, :7768-7777; fixups r07:8172-8173 |

All of the above is reproduced by the harness parser (checks
`dt-mdss-*`, `dt-tlmm-*`, `dt-panel-*`, `dt-r07-*`): 15 mdss-subtree
regs, SPI 83, locals {0, 4, 12}, TLMM {11, 10, 69, 64} in a71dts.

Deferred with nothing to attach to (GPIO-AUDIT.md deferred #1 stands):
panel reset TLMM11, TE TLMM10 (additionally a `mdp_vsync` mux function
in mainline, a71dts:1176 — not obviously a GpioInt descriptor), OCTA
rails TLMM69/TLMM64, `ub-con-det` TLMM66. Panel rails 69/64 stay
deferred: sister pattern (above) carries them on no device, and the
DT phandle trace resolves to off-SoC fixed regulators with no ACPI
regulator device on A71.

## Windows display path (why GOP, not ACPI)

1. **UEFI firmware draws the panel.** hakios DisplayDxe GOP is exercised
   on A71 (INVENTORY.md:24-27, including the pinned `{4096,1080}`
   QueryMode quirk), driving MDSS/DSI/panel directly in firmware —
   no ACPI device involved. The DT `simple-framebuffer` at
   `0x9C000000` (a71dts:53-60) is the same placeholder idea for the
   kernel handoff.
2. **Windows basic display consumes GOP.** Boot/boot-environment
   display comes from the UEFI GOP console; this needs no DSDT node.
3. **Accelerated display would bind GPU0, not a display device.** The
   Moorea DXKM INF matches only `ACPI\VEN_QCOM&DEV_143A&SUBSYS_*`
   (`patches/moorea-a71-subsys.patch:37-41`, incl. the A71
   `SUBSYS_SEC07150` line at :40). That HID is `GPU0`. INVENTORY.md:32-34
   records the GPU driver-bound on QRD/IDP only, sister Mu-Silicium
   marks GPU ❌ in Windows, not exercised on A71 — GPU-AUDIT.md DXKM
   status. Even a working bind would still face the missing
   `GPU0._CRS`/`_DEP` contract above.
4. **An invented node is therefore doubly wrong:** no INF matches an
   `MDP`/`DISP` HID (no such HID is traced anywhere), and its MMIO
   (`0x0AE00000` window) is the same window sister `GPU0._CRS` claims —
   a future real GPU0 contract and an invented DISP node would fight
   over one register block with two different drivers' expectations.

## Integration recipe

Negative route: `extra-display.dsl` is comment-only. It may be inserted
anywhere inside the `DefinitionBlock` (or omitted from the build
entirely — keep the file as the audit record). No device name can
collide (harness check 4 vs perfect + extra-gpu). Recommended: process
it last / as a no-op after extra-gpu; order has no effect.

What evidence would change this verdict (any one):

1. Stock SM7150 QRD/IDP Windows-BSP ACPI showing a display device —
   name, HID, and `_CRS` shape. The Silicium clone's Moorea folder has
   only `DSDT_Minimal.asl` + IORT; a full Moorea DSDT (from BSP AML)
   would be the place to look.
2. Retail A71 stock ACPI (from Samsung firmware) defining an
   MDP/DSI/display device.
3. A display INF (DXKM or other) matching a HID other than `DEV_143A`.

Then, and only then: device name/HID copied from that evidence (not
invented `DISP`), `_CRS` from the DT table above (MMIO `0x0AE00000`
window split per the sister shape, IRQ ACPI 115 Level = SPI 83+32,
mdss-local 0/4 only if the sister shape exposes them), panel
`GpioIo` TLMM11 / `GpioInt` TLMM10 only if the sister `_CRS` pattern
carries panel GPIOs, rails TLMM69/64 only with a traced ACPI regulator
device. Name choice recorded against GPU0 at that time.

## Harness

`python3 scripts/test-display-acpi.py` (stdlib; `--dtsi/--a71dts/--r07/
--base/--fragment/--surya/--a52q` overrides): parses the three DT
sources, asserts the traced mdss/panel values above, asserts the
fragment defines nothing (negative route) and that every MMIO/IRQ/GPIO
it might contain is in the DT parse sets (138 reg bases, 171 ACPI IRQs
incl. SPI+32, 24 GPIO pins), runs the sister grep counts (0
display-named devices, `\bMDP\b`=0, `DSS0`=0 on both; GPU0 HID/window/
`_DOD`/`MDP_REGS` present), checks duplicate device names = 0 vs
perfect (40 devices) + extra-gpu (MMU1), temp-merges into a copy of
`a71-perfect.dsl` under `tmp/phase-display/harness/`, and compiles.

Measured: base-alone `0 errors, 0 warnings, 57 remarks` → merged
identical `0/0/57`, AML produced (`logs/phase-display-harness.log`,
RESULT PASS, exit 0). Negative control: internal seed (invented
`DISP` device, HID `QCOM143B`, MMIO `0x0BADF000`, IRQ 999, GPIO 121 in
a tmp copy) is rejected by the DT-set assertions
(`mmio-not-in-dt-set`, `irq-not-in-dt-set`, `gpio-not-in-dt-set`), and
`--fragment tmp/.../seeded-fragment.dsl` exits 1
(`logs/phase-display-harness-negative.log`).

Logs: `logs/phase-display-probe.log`,
`logs/phase-display-sister-gpu0.log`, `logs/phase-display-harness.log`,
`logs/phase-display-harness-negative.log`. Scratch `tmp/phase-display/`
(clone + harness copies) removed at end of lane.
