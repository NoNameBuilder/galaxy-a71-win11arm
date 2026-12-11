# PON-WIN audit — Windows PON/power-button path ecosystem (SM7150-class)

Deliverable: `acpi/extra-pon-win.dsl` — **POSITIVE fragment**
(`Scope (\_SB.BTNS)` replacement `_CRS`/`_DSD`: PM01 GpioInt pin 0 =
power, pin 1 = volume-down, existing A71 volume-up pin 2 kept at index 1).
Proof: `scripts/test-pon-win.py` → `logs/phase-ponwin-harness-live.log`
(**PASS**, LIVE mode) and `logs/phase-ponwin-seed.log` (**FAIL** exit 1:
seeded invented HID `QCOM0PON`). Post-cleanup rerun:
`logs/phase-ponwin-harness-recorded.log` (RECORDED mode, scratch gone).
`a71-perfect.dsl`, `perfect2`, and all existing fragments untouched.

**Headline verdict:** No SPMI-irq-style PON ACPI device and no PON INF
exist anywhere searched (548 BSP INFs, 27 Silicium DSDTs, Lumia ASL —
PON/resin/kpdpwr = 0 in every Windows INF/DSDT body). The proven Windows
path is **driver-emulated PON**: `qcpmicgpio` presents the PMIC PON
KPDPWR/RESIN interrupts as PM01 GpioInt pins consumed by BTNS
`ACPI0011` (Windows in-box `HidInterrupt.sys`). On the 7150 family those
pins are **0 (power) / 1 (vol-)** — surya proves the mapping on identical
platform/driver (`QCOM1430`, `_DSM1 {0, 1}`, DT PON wiring key-for-key
equal to A71). A71 power button is therefore **not hardware-dead**; the
missing piece is the BTNS `_CRS`/`_DSD` entries, supplied by
`extra-pon-win.dsl`. This supersedes the "NEGATIVE-PON-only" conclusion
of `acpi/PON-AUDIT.md` / `acpi/BTNS-AUDIT.md` for pins 0/1 (their DT
argument — no `gpios` property on PON nodes — is correct but does not
reach the driver-emulated pin space; see §3).

## 1. Search log (source, query/command, result)

GitHub code/repository search API (`gh api search/...`, authenticated).
Rate limit was hit mid-lane on the org-scoped queries (recorded below);
those were superseded by direct shallow clones + local grep, which are
strictly stronger (full INF bodies, deterministic file lists).

| # | Source | Query | Result |
|---|---|---|---|
| 1 | GitHub code search | `pm6150 pon` | total 6512 — Linux DT/driver hits only (pm6150.dtsi copies, pm8941-pwrkey); no Windows PON INF/code in top 30 |
| 2 | GitHub code search | `qcom pon windows acpi` | total 13648 — noise (docs, kernels); no PON ACPI construct |
| 3 | GitHub code search | `QCOM1430` | total 0 (code search does not index UTF-16 INFs / decompiled DSL tokenization; clone grep below is authoritative) |
| 4 | GitHub code search | `resin kpdpwr` | total 15488 — Linux, bootloader, and WOA-Project/Lumia950XLPkg UEFI `Pm8x41Dxe` (see #14) |
| 5 | GitHub code search | `PON_KPDPWR` | total 3752 — Linux `qpnp-power-on` / `pm8941-pwrkey` only |
| 6 | GitHub code search | `qcpmicgpio` | total 367 — OpenBSD FDT driver (`qcpmicgpio.c`) and mirrors; Qualcomm Windows source not public |
| 7 | GitHub code search | `power button snapdragon windows` | total 36160 — noise |
| 8 | GitHub code search | `ACPI0011 buttons` | total 816 — Microsoft ACPI-button doc, LiberNT `genbtn` (#16), agcarbajo Fold3 `buttons.asl` (#17), ACPICA `ahids.c` |
| 9 | GitHub code search | `org:WOA-Project PON` | total 1256 — `mu_andromeda_platforms` `EFIPmicPon.h` (UEFI), Lumia950XLPkg `Pm8x41*`, docs; no Windows PON driver |
| 10 | GitHub code search | `org:WOA-Project resin` | total 8 — all `Lumia950XLPkg` UEFI (`Driver/Pm8x41Dxe`, `QcomPmicResetSystemLib`, `KeypadDeviceImplLib`) |
| 11 | GitHub code search | `org:WOA-Project kpdpwr`, `org:WOA-Project QCOM1430`, `org:edk2-porting PON/resin/kpdpwr/QCOM1430`, `org:Project-Silicium PON/resin/kpdpwr`, `extension:inf pon/resin/kpdpwr/QCOM1430`, `pm6150 extension:inf` | API rate-limit exceeded (403) on all — superseded by clone grep rows 13–22 |
| 12 | GitHub repo search | `pm6150 pon` / `qcom pon` / `QCOM1430` / `renegade-project` / `Project-Silicium` / `windows arm qualcomm drivers` | 0 / 0 / 0 / 42 (edk2-porting = Renegade Project) / 18 / 3 (`WOA-Project/MSM8994-8992-NT-ARM64-Drivers` et al.) |
| 13 | Org inventory `gh repo list --limit 200` | edk2-porting (22), Project-Silicium (5), WOA-Project (157) | Driver repos beyond Moorea: `edk2-porting/WOA-Drivers`, `sdm845-drivers`, `MiPad5-Drivers`, `LGE-SM8150-Drivers`, `edk2-sm7150`; `WOA-Project/windows_silicon_qcom_{lahaina,kona,hana,napali,nazgul,istari,warlock,rennell,kodiak,waipio,kailua,lanai,atherton}`, `LumiaButtonsGPIO`, `Project-Croissant` (full lists in scratch search logs) |
| 14 | Clone `WOA-Project/Lumia950XLPkg@cfc68a4d19fc7e8645bff6d8fce7308ad8494a76` | grep `.asl/.c/.h` (629 files) for PON/RESIN/KPDPWR/BTNS/ACPI0011 | PON only in UEFI `Pm8x41Dxe` (PON register defines `PON_* 0x808…`, `PON_RESIN_N_RESET_S*`, S2-reset resin handling — pre-OS, not Windows ACPI). Windows-side BTNS in `AcpiTables/8994/src/DSDT.asl:46784+` is again PM01 GpioInts (`0x0040/0x0610/0x0041…`, PM01 `QCOM2458`, `_DSM1 {0x40, 0x41}`) |
| 15 | Clone `WOA-Project/LumiaButtonsGPIO@1e67adc1414d2b30b4be22dc79aed2d189269f99` | INF + source grep | Custom HID buttons driver binding `ACPI\QCOM2066` ("replaces Microsoft stock Button GPIO driver"); GpioInt-based, PON/resin/kpdpwr = 0. Another proof the Windows pattern is GPIO-resource buttons, never SPMI PON IRQs |
| 16 | Clone `LiberNT/LiberNT@3813724d0b14b717cac5f1e02489ba185b6a9e2e` | `drivers/acpi/genbtn/genbtn.inf` | Generic `ACPI\ACPI0011` buttons driver (ReactOS-style, GPL); no QCOM/PON content. Used by harness as the found-corpus ACPI0011 INF bind |
| 17 | File fetch `agcarbajo/Port-Windows-11-Galaxy-Z-Fold3@4deac2f9a7f0f8221f33818cc23b3733db5aa778` `uefi/acpi/buttons.asl` + README | full read | **Explicit annotation**: "Power key: PMK8350 PON KPDPWR", "Volume down: PMK8350 PON RESIN", "Volume up: PM8350 GPIO6"; chain comment "SPMI arbiter (qcspmi) -> PMIC core (qcpmic) -> PMIC GPIO/interrupt controller PM01 (qcpmicgpio) -> Generic Buttons Device (inbox hidinterrupt)"; `_DSD` comments "Interrupt 0 (KPDPWR)", "Interrupt 2 (RESIN)". README status: Buttons ✅ working. SM8350 pins 7/6, `_DSM1 {7, 6}` |
| 18 | Web (Microsoft Learn) | "ACPI Button Device" + "GPIO Controller _DSM" | `ACPI0011` → in-box `HidInterrupt.sys`; `_CRS` GpioInt index 0 = Power, 1 = Vol+, 2 = Vol−; `_DSD` control field 2 = interrupt index. GPIO `_DSM` function 1 = ActiveBoth pins asserted **high** (package of controller-relative pin numbers) |
| 19 | Web | surya/A71 DT key wiring cross-check | mainline `sm7125-xiaomi-common.dtsi`: `&pm6150_resin` KEY_VOLUMEDOWN enabled, gpio-keys = vol-up only (`pm6150l_gpios 2`); stock surya boot log shows `qcom,qpnp-power-on` / `pm8941_pwrkey` input device; third-party surya notes: "power and volume down on the PM6150 PON block, volume up on PM6150L GPIO2 (SPMI SID 4)" |

Clone-grep rows (harness-recomputed, deterministic sorted lists):

| # | Clone (repo@commit) | INF bodies scanned | PON terms in INFs | PMIC-GPIO INF bind |
|---|---|---|---|---|
| 20 | `Project-Aloha/windows_silicon_qcom_moorea@3a2f39bc612f648c1e12c6dfa38821229b0e95c7` | 109 `.inf` | resin 0, kpdpwr 0, word-PON 0, "power button" 0, ACPI0011 0 | `qcpmicgpio7150.inf` → `ACPI\QCOM1430` (only QCOM1430 hit) |
| 21 | `WOA-Project/windows_silicon_qcom_lahaina@b15ff64d04a3b7ba3bc11d554f899c751ccf6435` (SM8350) | 160 `.inf` | all 0 | `qcpmicgpio8350.inf` → `ACPI\QCOM1A2D` |
| 22 | `WOA-Project/windows_silicon_qcom_kona@22221a09e02cb7054792427af60299b1c34d3c3e` (SM8250) | 136 `.inf` | all 0 | `qcpmicgpio8250.inf` → `ACPI\QCOM2530` |
| 23 | `WOA-Project/windows_silicon_qcom_rennell@b9b9f48a86544389a3711c7ebd45b400b131203a` (SM7250) + `..._warlock@bfc0a7e781dde992a0514d31165c57a825a50eef` (SM670) | 0 + 0 (tree = 6 files each, empty BSP skeletons) | — | — |
| 24 | `edk2-porting/WOA-Drivers@524346372da2091e905164841317f35c35947a82` (Renegade) | 143 `.inf_` (components = MSM8998 + SDM845 only) | all 0 | `qcpmicgpio8998.inf_` → `QCOM0066`; `qcpmicgpio850.inf_` → `QCOM0269` |
| 25 | Total BSP INF corpus | **548** | **PON/resin/kpdpwr/"power button" = 0 in all 548** | see above |

Binary-string spot checks (closed-source `.sys`): `qcpmicgpio7150.sys`
(110824 B) — GPIO CLX only, Bank/Pin-mask traces, no PON strings.
`qcpmic7150.sys` (PMIC core) — PON register logging (`PON_REASON1`,
`PON_TRIGGER_EN`, boot-reason logging), consistent with the core driver
owning the SPMI PON peripheral and the GPIO CLX presenting emulated pins.

## 2. Sister DSDT corpus — BTNS power-key wiring (Silicium-ACPI @d95abf48088db3ee186d9c218d924fdfecd0673d)

27 `DSDT.dsl` files (deterministic `Platforms/**/Decompiled/DSDT.dsl` list).
Comment-stripped totals across all 27: word-`PON` **0**, `resin` **0**,
`kpdpwr` **0**. 15 DSDTs are full (`BTNS`+`PM01` present); 12 are stub
CPU/USB-only tables with no PMIC/BTNS at all (Lenovo 9707f/j706f, Nothing
pong/spacewar, OnePlus aston/kebab, Realme bitra, Samsung r9qb2, Xiaomi
fog/spes/tapas, ZTE nx729j — excluded from wiring stats, counted in totals).

Power entry = `_CRS` GpioInt index 0 (Microsoft spec, row 18), which is
also the only `ExclusiveAndWake` entry and `_DSD` control interrupt 0
(usage `0x01/0x81` System Power Down). Vol+ = index 1, Vol− = index 2.

| Platform | PM01 HID | Power (`_CRS[0]`, wake) | Vol+ (`_CRS[1]`) | Vol− (`_CRS[2]`) | PM01 `_DSM` fn1 |
|---|---|---|---|---|---|
| Xiaomi/surya | QCOM1430 | **PM01 pin 0x0000** | PM01 0x0209 | PM01 pin 0x0001 | {0, 1} |
| Samsung/a52q | QCOM0830 | **PM01 pin 0x0000** | PM01 0x020F | PM01 pin 0x0001 | {0, 1} |
| Xiaomi/miatoll | QCOM0830 | PM01 0x0000 | PM01 0x0209 | PM01 0x0001 | {0, 1} |
| Xiaomi/alioth | QCOM252D | PM01 0x0000 | PM01 0x0085 | PM01 0x0001 | {0, 1} |
| Xiaomi/cepheus | QCOM0530 | PM01 0x0000 | PM01 0x0085 | PM01 0x0001 (+GIO0 0x61 extra) | {0, 1} |
| Xiaomi/nabu | QCOM0530 | PM01 0x0000 | PM01 0x0085 | PM01 0x0001 | {0, 1} |
| Xiaomi/pipa | QCOM0530 | PM01 0x0000 | PM01 0x0085 | PM01 0x0001 | {0, 1} |
| Xiaomi/vayu | QCOM0530 | PM01 0x0000 | PM01 0x0085 | PM01 0x0001 | {0, 1} |
| LG/caymanslm | QCOM0269 | PM01 0x0000 | PM01 0x0085 | PM01 0x0001 (+2 extra PM01) | {0, 1} |
| LG/mh2 | QCOM0530 | PM01 0x0000 | PM01 0x0085 | PM01 0x0001 | {0, 1} |
| OnePlus/lemonade | QCOM1A2D | **PM01 pin 0x0007** | PM01 0x00C6 | PM01 pin 0x0006 | {7, 6} |
| Samsung/a52sxq | QCOM0A2D | PM01 0x0007 | PM01 0x00C6 | PM01 0x0006 | {7, 6} |
| Xiaomi/lisa | QCOM0A2D | PM01 0x0007 | PM01 0x00C6 | PM01 0x0006 | {7, 6} |
| Xiaomi/renoir | QCOM092D | PM01 0x0007 | PM01 0x00C6 | PM01 0x0006 | {7, 6} |
| Xiaomi/venus | QCOM1A2D | PM01 0x0007 | PM01 0x00C6 | PM01 0x0006 | {7, 6} |

**Pattern (15/15, no exception):** PM01 `_DSM` function-1 package =
{power pin, vol− pin} exactly — `{0, 1}` on 7150/8150/8250-class PMICs,
`{7, 6}` on 8350-class. It never contains the vol+ pin. Per the Microsoft
GPIO `_DSM` doc (row 18), function 1 lists ActiveBoth pins asserted
high — i.e. the driver-emulated PON pins, not the real vol+ GPIO
(asserted low, PullUp). No sister BTNS contains a Notify/`_AEI`/`_Lxx`:
delivery is `HidInterrupt.sys` consuming the GpioInt resources, same
shape as PEP0-INTR-AUDIT found for A71.

**Sister claim verified for power specifically:** yes at ACPI level —
surya and a52q both wire power as BTNS `_CRS[0]` = `\_SB.PM01` GpioInt
pin `0x0000`, `ExclusiveAndWake`. And surya's DT proves the key itself
is PON (no GPIO0 key in any surya DT source; §1 row 19), so pin 0 in
`qcpmicgpio7150` ACPI space is the emulated KPDPWR interrupt, not a
PM6150L GPIO. The prior audits' sister claim ("keys via PM01 GPIO")
is thus correct in ACPI terms and wrong only if read as DT GPIO wiring.

## 3. Our DSDT (perfect2) — which device could host PON interrupts?

Parsed from `acpi/perfect2/a71-perfect2.dsl` (harness asserts):

| Device | HID | Relevant resources |
|---|---|---|
| `\_SB.SPMI` | QCOM140C | `_CRS` Memory32Fixed `0x0C400000` len `0x2800000`; `CONF` buffer |
| `\_SB.PMIC` | QCOM142E | `_DEP` SPMI; `PMCF` CFG0 (SID table incl. `{4, 5}`) |
| `\_SB.PM01` | QCOM1430 | `_DEP` PMIC; `_CRS` Interrupt `0x201` (SPMI arbiter); `_DSM` GPIO UUID Arg2 0→`{0x03}`, 1→**`{0, 1}`** |
| `\_SB.PEP0` | QCOM1419 | `_CRS` 8 wake IRQs; no INTR in perfect2 (PEP0-INTR-AUDIT: sends nothing, not on button path) |
| `\_SB.BTNS` | ACPI0011 | `_CRS` single GpioInt: PM01 pin 2 (vol+); `_DSD` single entry `{0, 0, 1, 0x0C, 0xE9}` |

Smoking gun: perfect2 PM01 `_DSM` function 1 already returns `{0, 1}` —
the exact surya power/vol− pin pair — but perfect2 BTNS never consumes
pins 0/1. No other perfect2 device can host PON: SPMI is a bus window
only, PMIC core has no button resources, PEP0 INTR sends nothing
(PEP0-INTR-AUDIT). **PM01 (via BTNS) is the only host**, matching the
Fold3-annotated chain. A71 DT matches surya DT key-for-key (PON pwrkey
`0x8:0`, resin `0x8:1` with A71 `KEY_VOLUMEDOWN` override, vol+ PM6150L
GPIO2), and A71 PM01 HID/driver/`_DSM` are identical to surya's.

## 4. Verdict per key

| Key | DT source (A71) | Windows path | Missing artifact (exact) |
|---|---|---|---|
| Power | PM6150 PON `pwrkey`, SPMI irq `<0 0x8 0 EDGE_BOTH>`, no `gpios` | **PATH-EXISTS**: BTNS `_CRS[0]` PM01 GpioInt pin **0** (`ExclusiveAndWake`, PullDown) → `qcpmicgpio7150` emulated KPDPWR → in-box `HidInterrupt.sys` (surya-identical construct; Fold3-annotated mechanism) | BTNS `_CRS[0]` + `_DSD` power control (interrupt 0, `0x01/0x81`) — supplied by `extra-pon-win.dsl` |
| Vol− | PM6150 PON `resin`, SPMI irq `<0 0x8 1 EDGE_BOTH>`, no `gpios` | **PATH-EXISTS**: BTNS `_CRS[2]` PM01 GpioInt pin **1** (`Exclusive`, PullDown) → emulated RESIN (same construct) | BTNS `_CRS[2]` + `_DSD` vol− control (interrupt 2, `0x0C/0xEA`) — supplied by `extra-pon-win.dsl` |
| Vol+ | PM6150L GPIO2 (separate lane) | Already in perfect2 BTNS (pin 2); sister encoding `0x0209` vs perfect2 `2` remains unresolved (prior audits) — **not changed here**, entry kept verbatim at new index 1 | BTNS-lane PullUp bias patch applies on top at merge |

Negative half (exhaustive): no SPMI-PON ACPI device (`_HID` + `_CRS`
SPMI irq `0x8:0/1`), no PON/resin/kpdpwr INF, and no Windows PON client
driver exist in any searched corpus — 548 BSP INFs (Moorea 109 +
Lahaina 160 + Kona 136 + Renegade 143), 27/27 Silicium DSDTs, Lumia
ACPI (PON there is UEFI `Pm8x41Dxe` only), LiberNT genbtn, Fold3.
Anyone waiting for a `QCOMxxxx` PON-client INF will wait forever; the
BSP design is PM01-emulated pins + in-box generic buttons.

## 5. Hardware-limitation assessment (A71 consequence)

A71 is **not** hardware-limited. Identical evidence chain to surya:
same PMIC set (PM6150 + PM6150L), same PM01 HID `QCOM1430` +
`qcpmicgpio7150` driver, same `_DSM1 {0, 1}`, same DT key wiring
(PON power/vol−, GPIO2 vol+). Power button in Windows is available
exactly as far as the BTNS ACPI entries exist — perfect2 omits pins
0/1, so today short-press power/vol− events are lost (UEFI ButtonsDxe
still handles pre-OS presses; `qcpmic7150` core still logs PON boot
reasons). With `extra-pon-win.dsl` merged (BTNS `_CRS`/`_DSD`
replacement per fragment recipe), power short-press → System Power
Down usage and vol− → Consumer Volume Decrement via `HidInterrupt.sys`,
including `ExclusiveAndWake` power-button wake signalling through the
PM01/SPMI path (subject to the PEP0 wake caveats in PEP0-INTR-AUDIT —
INTR=0 does not affect the GPIO/buttons delivery path traced there).

Residual risk, stated plainly: no Qualcomm source text names
"pin 0 = KPDPWR" for 7150 (`qcpmicgpio7150.sys` closed, no PON strings;
INF carries no pin registry). The mapping rests on (a) surya
identical-platform correlation (same HID/`_DSM`/DT, shipped Silicium
AML), (b) 15/15 corpus `_DSM1` = {power, vol−} pattern, (c) Microsoft
`_DSM` fn1 semantics, and (d) Fold3's explicit KPDPWR/RESIN annotation
+ working-buttons claim for the sibling 8350 family (pins 7/6). If the
7150 stepping's driver table differed from surya's, pins 0/1 would be
inert — no DT-invented hardware is asserted (PM6150L GPIO0/1 existence
is neither claimed nor needed). Hardware test is the final arbiter;
ACPI-side risk is a dead entry, not a hang.

## 6. Integration note for merge

- `extra-pon-win.dsl` is `Scope (\_SB.BTNS)` only (no new Device, no
  `_HID`): merge = replace perfect2 BTNS `_CRS` method and `_DSD` name
  with the fragment's (harness `transplant()` does exactly this and
  iasl-compiles clean). PM01/PEP0 untouched — association is to the
  existing PM01 by GpioInt resource, per the traced construct; there
  is no PM01-scope addition to make because perfect2 PM01 `_DSM`
  already declares pins {0, 1}.
- Interaction with `patches/a71-dsl-btns-complete.patch` (vol+ PullUp):
  apply that one-word bias change to the fragment's vol+ entry
  (index 1, pin 2) at merge; do not apply the BTNS patch's
  NEGATIVE-PON comment block (superseded by §4). BTNS lane should
  revise its Power/Vol− verdicts from NEGATIVE-PON-only to
  PATH-EXISTS via emulated pins 0/1.
- `acpi/extra-pon.dsl` (prior lane, zero-scope NEGATIVE) is superseded
  for pins 0/1 by this lane's ecosystem evidence; its Moorea-only
  scope (109 INFs, no sister-DT correlation) could not see the
  emulation. Keep or retire it at merge owner's discretion — it adds
  no namespace objects either way.

## 7. Harness

`python3 scripts/test-pon-win.py` (stdlib): LIVE mode recomputes from
`tmp/phase-ponwin/corpus` clones — BSP INF counts/terms/binds (548),
Silicium 27-DSDT PON-zero + 15/15 BTNS pattern + surya/a52q pins,
Fold3 annotation, perfect2/SPMI/PM01/DT parses, fragment pins/[0,2,1]/
_DSD indexes, ACPI0011 INF bind (LiberNT genbtn.inf), audit-table
presence, temp-merged iasl (perfect2 BTNS transplant) 0 errors, PM01/
BTNS duplicates 0. RECORDED mode (post-cleanup): corpus constants from
§1/§2 tables, all non-corpus asserts still live. `--seed` appends
`Device(PON0){_HID QCOM0PON}` → `frag-hid-bind`/`frag-scope` FAIL,
exit 1 (`logs/phase-ponwin-seed.log`).
