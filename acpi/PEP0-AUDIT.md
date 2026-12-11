# PEP0-AUDIT — Phase pep0 fragment (Galaxy A71 SM7150)

Deliverable: `acpi/extra-pep0.dsl` (466 lines). Proof:
`scripts/test-pep0-acpi.py` (+ `.sh` wrapper) → `logs/phase-pep0-pyharness.log`,
**PASS 17/17, iasl 0 errors**. Fragment adds `Scope` completions to
`a71.dsl` stubs (PEP0/SPMI/PMIC/PM01/PMAP/CPU0-7) plus one new device
(`AGR0`). No edits to `a71.dsl`, `extra-wlan-bt.dsl`, or perfect-lane files.

## Sources

| Source | Use |
|---|---|
| Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d, `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7125) | Primary shape source: PEP0 559-2035, PMIC 275, PM01 316, PMAP 392, SPMI, AGR0 42722, TZ0-99 42736+ |
| Same repo, `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (SM7125) | Cross-check: PEP0/PMIC/PM01/PMAP/SPMI/CPU `_LPI` identical except HID prefix `QCOM08xx` vs `QCOM14xx`, `_SUB` strings, PPP lists |
| windows_silicon_qcom_moorea@3a2f39bc, `Drivers/SOC/{PowerManagement,PMIC,SPMI,ACPI}/*.inf` (qcpep/qcpmic/qcspmi/qcabd7150) | Bind check: INFs match plain/`QCOM14xx` HIDs (1419, 142E, 1430, 142F, 140C); a52q `08xx` set excluded |
| `linux-android/.../sdmmagpie-pm.dtsi` | A71 idle table (mainline `sm7150.dtsi` has **no** idle-states) |
| `linux-mainline/.../sm7150.dtsi`, `pm6150.dtsi`, `pm6150l.dtsi`, `sm7150-samsung-a71.dts` | SPMI/TSENS/LMH/AOSS IRQs, PMIC SIDs, regulators |
| `linux-android/.../sdmmagpie-regulator.dtsi`, `samsung/sm7150-sec-a71-eur-overlay-r07.dts` | Full regulator ranges; `pm8009@a/b` disabled on A71 |

Classification: **TRANSFERABLE** = copy sister value, A71 DT confirms ·
**ADAPT** = sister shape, A71-specific value · **FABRICATED-RISK** =
excluded, no A71 trace.

## PEP0 elements (`\_SB.PEP0`, stub in `a71.dsl:17-21` QCOM1419/PNP0D80)

| Element | Verdict | Body | Trace |
|---|---|---|---|
| `_DEP {PMIC}` | real, TRANSFERABLE | real | Both sisters identical |
| `_SUB` | real, ADAPT | simplified: returns `SEC07150` if `\_SB.PSUB==SEC07150`, else PSUB | Sister branches IDP/CLS/IDPS strings not copied; PSUB from `a71.dsl:12` |
| `_CRS` 9 IRQs: 538,540,539,541,37,421,64,65,613 | real, TRANSFERABLE | real | ACPI = SPI+32, all traced in `sm7150.dtsi`/android: 538=S506 tsens0 uplow, 540=S508 tsens0 critical, 539=S507 tsens1 uplow, 541=S509 tsens1 critical, 37=S5 apps_rsc, 421=S389 aoss-qmp (Edge, matches DT), 64=S32 lmh little, 65=S33 lmh big, 613=S581 llcc-bwmon (sister Edge; android DT says LEVEL_HIGH — trigger mismatch noted, value traced) |
| `GEPT` → 1 | real, TRANSFERABLE | real sister pattern (BUFF/DATA=One) | Both sisters; PMAP returns 2 (below) |
| `ROST` name + `NPUR(Arg0)` | real, ADAPT | writes `AGR0._PUR[1]`, `Notify(AGR0,0x80)` | AGR0 added in fragment (sister-identical) |
| `CTPM` `{"CORE_TOPOLOGY",8}` | real, TRANSFERABLE | real | 8 CPUs in A71 DT cpu-map |
| `PGDS` → `DCVS`=0, `FPMD` → `FPDP`=0 | real, TRANSFERABLE | real | Both sisters identical |
| `PPPP`/`PPPM` (52 entries), `PRRP`/`PPRR` (27 entries) | real, ADAPT | surya list + `LDO6_A` (in android regulator dtsi); a52q-only `LDO*_P`, `FIXED_VREG1`, `DIVCLK*` third-PMIC/clock entries **excluded** (A71 r07 `pm8009` disabled; see regulator section) | RPMH resource-name strings only; **no voltages, no PowerResources** (sisters have none either) |
| `INTR` | **stub** `Return(Zero)` | TODO phase4 | Sister body = 0x18 package of SM7125 peripheral addresses (`0x17911008`, `0x80900000/0x200000`, `0x0C300000/0x400`, `0x01FD4000/0x08`, `0x17C0000C`); semantics driver-private, SM7125 map not traced to SM7150 → not copied (FABRICATED-RISK if copied) |
| `STND` | **stub** `Return(Zero)` | TODO phase4 | Sister STNX lists 23 `DM*/XM*` dummy-domain names; no such devices in `a71.dsl` |
| `DPRF/DMRF/MPRF/MMRF` | **stub** `Return(Zero)` | TODO phase4 | Sisters return external `\_SB.DPP0/DPP1/MPP0/MPP1` from a sister SSDT; absent here, no A71 trace |
| `THTZ(4)` | **stub** `Return(0xFFFF)` | TODO phase4 | Sister body proxies `\_SB.TZ1/3/5/7…TZ99` ThermalZones (17 zones, both sisters) setting TPSV/TTSP/TTC1/TTC2/TCRT + `Notify 0x81`; A71 DSDT has no TZ devices and sensor→zone mapping is a Samsung firmware table not in DT (DT has tsens0 15 / tsens1 10 sensors, `sm7150.dtsi:2218+`, but no zone assignment). `0xFFFF` = sister unknown-zone sentinel |
| `Field FLD0` over `\_SB.ABD.ROP1` | **omitted** | TODO phase4 | Needs ABD device (QCOM1427/qcabd7150 per Moorea INF); not in `a71.dsl` |
| `_CPC` | **absent** | — | Zero hits in both sisters; no PCC registers in A71 DT. Not invented |

## PMIC / SPMI / PM01 / PMAP

| Element | Verdict | Trace |
|---|---|---|
| SPMI `_CRS Memory32Fixed 0x0C400000 len 0x02800000` | real, TRANSFERABLE | Both sisters identical; aperture covers all DT SPMI windows (`0x0C440000+0x1100` core, `0x0C600000+0x2000000` chnls, `0x0E600000+0x100000`, `0x0E700000+0xA0000`, `0x0C40A000+0x26000`, `sm7150.dtsi:2043`) |
| SPMI `CONF` 26-byte buffer | real, ADAPT (partial) | Sister-identical; bytes 18-25 embed the same `0x0C400000/0x02800000` aperture. Remaining field semantics driver-private (qcspmi7150) — copied verbatim, not decoded |
| PMIC `PMCF` `{3,{0,1},{0x10,0x10},{4,5}}` | real, ADAPT | Both sisters identical. LSID pairs trace to DT: PM6150 SID0/1, PM6150L SID4/5 (`pm6150.dtsi`, `pm6150l.dtsi`). Middle fields (`3`, `0x10,0x10`) semantics untraced — copied, flagged |
| PM01 `_CRS` IRQ `0x201` Shared | real, ADAPT | `0x201`=513=SPI481+32 = SPMI arbiter `periph_irq` (`sm7150.dtsi` spmi_bus). Resolves the `a71.dsl` AUDIT open question (was: "no standalone GIC line"). Both sisters identical |
| PM01 `_DSM` GPIO-controller UUID `4f248f40-d5e2-499f-834c-27758ea1cd3f` → func0 `{0x03}`, func1 `{0,1}` | real, TRANSFERABLE (shape) | Sister-identical. `{0,1}` semantics vs DT pin counts (PM6150 10 pins, PM6150L 12 pins) unresolved — copied, flagged. PM01 in `a71.dsl` is PM6150L (QCOM1430) |
| PMAP `_STA 0x0B`, `GEPT`→2, `_CRS {0x79,0x00}` | real, TRANSFERABLE | Both sisters identical. Base `a71.dsl` PMAP lacked `_STA` (added). Sister `_DEP {PMIC,ABD,SCM0}` **not** copied: ABD absent, base `{PMIC}` kept |
| AGR0 (new Device, `ACPI000C`, `_PUR {1,0}`, `_OST`→`PEP0.ROST`) | real, TRANSFERABLE | Both sisters identical (surya 42722). Only new device in fragment |

## CPU `_LPI` — 24 states (8 CPU × C1/C3/C4), all DT-traced

Mainline `sm7150.dtsi` has no idle-states; source is android
`sdmmagpie-pm.dtsi`. Mapping used (verified by harness set-equality):
**MinResidency = DT `min-residency-us`, WakeLatency = DT
`exit-latency-us`**, PSCI state low bits = DT `psci-cpu-mode`
(C1 mode 1/WFI sentinel `0xFFFFFFFF`, C3 `0x40000003`, C4 `0x40000004` —
sister FFixedHW encoding). CPU0-5 Silver, CPU6-7 Gold.

| Cluster | State | DT (min/exit, mode) | In fragment |
|---|---|---|---|
| Silver CPU0-5 | C1 wfi | 121/60, mode 1 | yes (sister C1 was 0/0 — **not** copied) |
| Silver | C3 pc | 1774/901, mode 3 | yes |
| Silver | C4 rail-pc | 4001/915, mode 4 | yes |
| Gold CPU6-7 | C1 wfi | 121/66, mode 1 | yes |
| Gold | C3 pc | 2207/1244, mode 3 | yes |
| Gold | C4 rail-pc | 5555/1854, mode 4 | yes |
| — | C2 (sister `400/100`, mode 2) | **no DT level** | **excluded** (FABRICATED-RISK) |
| Cluster | D1 l3-wfi 1260/600, D4 l3-pc 6118/3048, Cx-off 8467/4562, LLCC-off 9826/6562 | DT has all | **excluded**: no ACPI container to attach to (`a71.dsl` CPUs are flat `\_SB.CPU0-7`; sisters use `SYSM.CLUS` hierarchy, owned by perfect lane). Sister D2/D4/DRIPS (5900/3000, 6118/3048, 9826/6562) not copied without parent device |
| `_CPC` | — | no PCC in DT, 0 sister hits | absent |

Sister `_LPI` totals 35 states/CPU-set (8×4 + 2 cluster + 1 platform);
fragment ships 24, every one harness-verified against the DT table.

## Regulators (record only — no voltages/PowerResources in ACPI)

Suffix `_A`=PM6150, `_C`=PM6150L. A71 mainline board ranges
(`sm7150-samsung-a71.dts`, µV): PM6150 L4 824-920, L6 1096-1304 (disabled
on board), L9 624-760, L10 1720-1832, L11 1696-1984, L12 1696-1952,
L13 1696-1904 always-on, L15 1696-1904, L16 2424-3304 (disabled),
L17 3000, L18 2800-3000 always-on, L19 2944-3304. PM6150L: L1 1616-1984,
L2 1200-1352, L3 1144-1256, L6 1648-3100, L7 3000-3312, L8 1800-1900
(disabled), L9 2950-3312, L10 3200-3312, L11 2950-3400 (disabled),
BOB 3296-3960. Android `sdmmagpie-regulator.dtsi` adds SMPS levels
(S2/S3_A, S1/S2/S7/S8_C) and full LDO1-19_A / L1-11_C ranges. PPP strings
in fragment name RPMH resources only; the PEP driver applies voltages,
ACPI carries none — same split as both sisters.

## Compile proof

`scripts/test-pep0-acpi.py` (stdlib): builds merged DSDT in
`tmp/phase-pep0/` (`a71.dsl` minus final `}` + fragment + `}`; source
never modified), runs `iasl` (20251212), asserts:

- **0 errors**, AML produced (8433 B). 1 warning: pre-existing
  `SDC2` Warning 3141 (`_DIS` without `_SRS`) in base `a71.dsl` — not
  fragment's, not fixable in this lane. Fragment adds 0 warnings;
  remarks 2120/2173/2089/2146 on fragment methods are the sister
  Name-inside-method pattern (inherited, harmless).
- **No duplicate Device/Method names** vs base (`a71.dsl` +
  `extra-wlan-bt.dsl`), scope-aware programmatic check: fragment
  devices = `{AGR0}`, methods = 25, zero overlap.
- **Every `_LPI` entry traces to DT**: harness parses
  `sdmmagpie-pm.dtsi` idle table, requires Silver pairs
  `{(121,60),(1774,901),(4001,915)}` on CPU0-5, Gold pairs
  `{(121,66),(2207,1244),(5555,1854)}` on CPU6-7, PSCI modes `{1,3,4}`.
- **`SEC07150`** present in fragment and merged DSDT.

Result: `PASS (17/17)` in `logs/phase-pep0-pyharness.log`.

## Blockers / phase-4 integration

1. **Thermal**: `THTZ` stub until `\_SB.TZ*` zones + Samsung
   sensor→zone table exist. DT gives sensors, not zones.
2. **PEP0 private bodies**: `INTR`, `STND`, `DPRF/DMRF/MPRF/MMRF`,
   `FLD0`/ABD — all stubbed/omitted above; need qcpep7150 driver
   semantics or stock A71 ACPI dump. Do not copy SM7125 addresses.
3. **Cluster/platform idle**: D1/D4/Cx-off/LLCC-off levels exist in DT
   but need `SYSM/CLUs` container devices (flat-CPU restructure,
   perfect-lane owned).
4. **Overlap with `acpi/a71-perfect.dsl`**: perfect lane already has
   PEP0 stub, PMCF, PM01, PMAP, SPMI, AGR0, and its own `_LPI`.
   **Do not merge both fragments into one DSDT** — pick one lane's
   PEP0/PMIC/SPMI blocks; this fragment is the `a71.dsl`-based proof.
5. Charger control: deliberately absent (out of scope, all lanes).
