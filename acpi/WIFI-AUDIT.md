# WiFi completeness audit — Galaxy A71 (SM7150), lane CR-WIFI

Host-only, no device. Snapshot: `acpi/merged4/a71-merged4.dsl`
(WLAN/BT exist only in merged3+; `perfect3` has 0 AMSS/QWLN/BTH0 —
verified by grep, counts in harness log). Deliverables only:
`patches/wifi-complete.patch`, `scripts/test-wifi-acpi.py`,
this file, `logs/phase-wifi-*.log`. No DSL edited.

Fingerprint (CR) lane stopped by user mid-task; its scratch was
reused (`tmp/phase-fp/`) and is cleaned at lane end. No fingerprint
files delivered.

## Verdict (summary)

**Patch REAL but narrow: one line.** AMSS `_DEP` in merged4 is the
phase-3b trimmed `{PEP0}`; patch restores the sister chain +
PEP0 cumulative: `{PEP0, GLNK, PILC, RFS0, RPEN, SSDD}`.
Everything else the tasking suspected is **proven absent-by-design
or already correct** — adding it would invent hardware:

| Suspected item | Verdict |
|---|---|
| PCIe root complex / ECAM `_CRS` / `_PRT` | **NEGATIVE — does not exist on A71.** WLAN is WCN3990 SNOC, not PCIe (below). |
| QCA6390/QCA6391 chip | **NEGATIVE.** 0 hits in all DT trees, both sister DSDTs, Moorea WLAN/qcsubsys INFs. |
| MHI device/IRQ | **NEGATIVE.** `\bmhi\b` = 0 hits in 4 DT trees; SNOC/ath10k-icnss path has no MHI. |
| WLAN ACPI device `_HID QCOM142B` | **NEGATIVE — by design.** INF binds a qcsubsys-created QCMS bus child; sisters have no such ACPI device either. Adding one would double-create the child. |
| WLAN enable/reset `GpioIo` | **NEGATIVE.** DT wifi/icnss has no `gpios` (regulator supplies only); sisters' QWLN has no GPIO either. |
| QWLN `_CRS` windows/IRQs | **Correct** vs DT (MMIO1 + MSA exact; 12 IRQs SPI414-425+32). One sisters-only window kept verbatim (WARN row). |
| AMSS `_SUB=SEC07150` / INF SEC lines | **Correct** (alias present; effective INF SEC via repo patches). |
| AMSS `_DEP` chain | **GAP — patched.** Trimmed `{PEP0}` despite GLNK/PILC/RFS0/RPEN/SSDD being defined in merged4 (extra-amss-deps). |

## Q1 — PCIe root complex? No. Path is SNOC/icnss (WCN3990)

DT evidence (all PM/GPIO/PCIe terms counted programmatically by the
harness over comment-blanked trees):

| Tree | wifi node | `pcie`/`ecam`/`mhi` hits |
|---|---|---|
| mainline `sm7150.dtsi` | `wifi: wifi@18800000` :2328, `compatible="qcom,wcn3990-wifi"` :2329, `reg <0 0x18800000 0 0x800000>` :2330, `iommus <&apps_smmu 0x240 0x1>` :2332, IRQs `GIC_SPI 414..425 LEVEL_HIGH` :2333-2344, `memory-region=<&wlan_msa_mem>` :2345; header comment :2323-2326 names stock `qcom,icnss` at same base/IRQs/SID and mainline `ath10k_snoc` | **0 / 0 / 0** |
| stock `sdmmagpie.dtsi` | `icnss: qcom,icnss@18800000` :2712, reg0 `0x18800000+0x800000` ("membase") :2714, IRQs `<0 414..425 0>` CE0..CE11 :2719-2730, `qcom,wlan-msa-fixed-region=<&wlan_msa_mem>` :2733, supplies `vdd-cx-mx/1.8-xo/1.3-rfa/3.3-ch0` :2734-2737 | **0 / 0 / 0** |
| A71 board `sm7150-samsung-a71.dts` | `&wifi { status="okay"; 5 supplies cx-mx=L9A(PM6150), xo=L1C, rfa=L2C, ch0/ch1=L10C(PM6150L) }` :1984-1991 | **0 / 0 / 0** |
| stock overlay r07 | `fragment@58` MSA reg `0x9a700000+0x180000` :4167-4173 (runtime value; base DTB node is `0x97500000` at sdmmagpie.dtsi:556 — versioning of the same named node, overlay wins; QWLN-AUDIT.md Q1) | **0 / 0 / 0** |

Sisters (Silicium-ACPI `d95abf4`, cloned `tmp/phase-fp/Silicium-ACPI`,
cleaned after run): surya `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl`
and a52q `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` each contain
**0** `PCIe`/`ECAM`/`_PRT`/`PCI0`/`QCOM142B`-as-device/`6390`/`6391`
hits. Their AMSS/QWLN shapes are the SNOC shape copied by merged4:

- surya AMSS :29379-29401 (`_HID QCOM141E`, `_DEP {GLNK,PILC,RFS0,RPEN,SSDD}`,
  `_CRS` IRQ `0x12A` only), QWLN :29403-29528 (windows
  `0x18800000+0x800000`, `0x0C250000+0x10`, `0x97500000+0x180000`,
  IRQs `0x1BE..0x1C9`, `WRST` PowerResource verbatim).
- a52q AMSS :40882-40904 (`QCOM081E` SM7125 spelling — not used),
  QWLN :40906+ (same windows except MSA `0x93900000+0x200000`,
  its SoC's own value — not A71's).

So there is no ECAM window to correct and no `_PRT` to route: the
WLAN function is behind the modem subsystem (AMSS/qcsubsys), not a
PCIe bus. (Moorea MCFG was likewise dropped in MOOREA-AUDIT.md:
4 ECAM segments, 0 `pci` hits in DT — consistent.)

## Q2 — WLAN binding: qcsubsys child, SEC07150 effective

Moorea BSP `windows_silicon_qcom_moorea@3a2f39b` (sparse clone
`tmp/phase-fp/moorea`, UTF-16LE decoded; harness re-decodes live
or falls back to stated constants):

- `Drivers/WLAN/qcwlan7150.inf` :13-15 `Class=Net`, Models :30-34:
  `QCMS\VEN_QCOM&DEV_142B` plain + `&SUBSYS_IDP07150/QRD07150/IDPA7150/QRDA7150`.
  **0 `PCI\VEN_` HWIDs, 0 `6390/6391`.** Pristine has no SEC line;
  repo patch `patches/moorea-a71-subsys.patch` adds
  `QCMS\VEN_QCOM&DEV_142B&SUBSYS_SEC07150` x2 (staged per
  DRIVERS-AUDIT.md; harness unions patch-added lines into the
  effective set and asserts SEC07150 present).
- `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`:
  AMSS binds `ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150/QRD07150/...`
  + plain `ACPI\QCOM141E` :55-59; `[AMSS_Children_MSM]` :191-194
  creates `Desktop\0 _HID="QCOM142B"` — the QCMS child the WLAN
  INF matches. Repo patch `patches/moorea-amss-subsys.patch`
  adds `DEV_141E&SUBSYS_SEC07150` x2 (MSM sections only).

Merged4 ACPI side (lines 1141-1268 region): `PSUB="SEC07150"` :36;
AMSS `_HID QCOM141E` :1193 + `Alias(\_SB.PSUB,_SUB)` :1194 —
`_SUB` present (sisters carry none on AMSS; A71 addition is what
propagates SEC07150 to the qcsubsys-created child ID). QWLN is a
resource holder child with `_ADR Zero`, **no `_HID`** :1210-1212 —
correct by design, identical to both sisters.

## Q3 — IRQs / windows / GPIOs vs DT

QWLN `_CRS` (merged4 :1222-1248) vs traced truth:

| Window/IRQ | Merged4 | DT truth | Verdict |
|---|---|---|---|
| MMIO1 | `0x18800000+0x800000` | wifi/icnss membase exact (both trees) | ✓ DT-exact |
| MMIO2 | `0x0C250000+0x10` | 0 DT hits in every tree (QWLN-AUDIT Q3) | ⚠ sisters-only, kept verbatim surya:29431/a52q:40934 — harness WARN, not PASS-claimed as DT |
| MSA | `0x9A700000+0x180000` | `wlan_msa_mem` mainline :309-312 == r07 frag@58 (harness parses both, asserts equal) | ✓ DT-exact (runtime overlay value; NOT surya's 0x97500000) |
| IRQs | `0x1BE..0x1C9` (12, Level/ActiveHigh; `0x1C0` ExclusiveAndWake) | SPI414-425 + 32 = `0x1BE..0x1C9` (mainline LEVEL_HIGH; stock CE0..CE11); wake bit is sister-traced (surya:29446) | ✓ exact both trees + both sisters |
| GPIOs | none | wifi/icnss blocks contain no `gpios` property (harness asserts); power = 5 regulator supplies (PEP/RPMH on Windows) | ✓ none to add |
| `WRST` | PowerResource `0x05,0` empty `_ON/_OFF/_RST` :1252-1257 | surya:29490-29503 verbatim | ✓; sister `_STA` Scope (needs `\_SB.SOID/PLST`, absent) correctly omitted — AMSS-AUDIT.md SKIP list |

AMSS `_CRS` IRQ `0x12A` matches sisters. QWLN `_DEP {PEP0,MMU0}`
matches sisters exactly.

## Current merged4 state table

| Device | HID | _SUB | _CRS summary | State |
|---|---|---|---|---|
| UAR4 (SE3 UART, BT) | QCOM1418 | alias ✓ | SE3 MMIO/IRQ/GPIO41 | correct, untouched |
| BTH0 (BT) | QCOM1471 | alias ✓ | UartSerialBusV2 -> UAR4 | correct, untouched (harness byte-compares block base vs patched) |
| AMSS | QCOM141E | alias ✓ | IRQ 0x12A | **_DEP trimmed {PEP0} :1196 — GAP, patched** |
| AMSS.QWLN | (none, by design) | — | windows/IRQs above | correct |
| COEX | QCOM145F | alias ✓ | — | correct |

## Patch rationale (`patches/wifi-complete.patch`, REAL/NARROW, vs merged4)

One hunk at merged4:1186-1196: refresh the stale "_DEP trimmed… TODO"
comment and replace
`Name (_DEP, Package (One) { \_SB.PEP0 })` with
`Name (_DEP, Package (0x06) { \_SB.PEP0, \_SB.GLNK, \_SB.PILC, \_SB.RFS0, \_SB.RPEN, \_SB.SSDD })`.
Trace: sister chain surya:29382-29389 (a52q:40885-40892 identical
names); PEP0 kept cumulative per AMSS-AUDIT.md step 2 (measured
compile there). All six targets are defined in merged4
(PEP0 base; GLNK/PILC/RFS0/RPEN/SSDD from extra-amss-deps,
merged4:1270+) — harness asserts target existence programmatically.
Without it, AMSS (hence qcsubsys -> QCMS WLAN child -> qcwlan)
enumerates before its GLINK/PIL/RemoteFS/reset/SSDD dependencies.
Enumeration ≠ start remains true (PIL/TZ/TFTP loader chain
unproven — AMSS-AUDIT.md blockers; not an ACPI-shape gap).

Explicitly **not** in patch (negative proof above): PCIe RC/ECAM/
`_PRT`, QWLN `_HID`, GpioIo, MSA "correction" to a sister value,
BTH0/UAR4 changes.

## BT coexistence note

BT is a separate UART path (BTH0/UAR4, GPIO41 wake on SE3), also
not PCIe — consistent with WCN3990 combo (SNOC WLAN + UART BT).
Patch does not touch it; harness asserts BTH0 block identical
base-vs-patched. Shared fate is only via AMSS/qcsubsys enumeration
order and PEP0/PMIC rails, both already present.

## Remaining non-ACPI-shape risks (preserved, not patched here)

1. **Firmware map:** MSA `0x9A700000+0x180000` sits inside the
   firmware DXE-Heap Conventional descriptor — Windows memory map
   must carve it as reserved before WLAN enable (QWLN-AUDIT.md Q2
   recipe). ACPI `Memory32Fixed` alone does not stop the allocator.
2. **Loader chain:** PIL-TZ/TFTP/GLNK start + WLAN PD up
   (`wlanmdsp.mbn` via modem firmware) is unproven on A71
   (AMSS-AUDIT.md). RFS0 is header-only (no traced `_CRS`).
3. **MMIO2 `0x0C250000+0x10`** remains sisters-only-unverified.

## Verification

`scripts/test-wifi-acpi.py` (stdlib): DT parse (mainline local +
stock `sdmmagpie.dtsi`/`r07` local trees at
`/home/signalss/a71-mainline/...`, stated in harness header);
INF decode (live clone pre-cleanup
`tmp/phase-fp/moorea` @3a2f39b, else
`tmp/phase-drivers2/moorea-pristine`, else stated fallback
constants; SEC union from repo INF patches); sister parse
(`tmp/phase-fp/Silicium-ACPI` @d95abf4, else fallback constants);
temp-apply patch (`patch -p1`, fallback `git apply`) on merged4
copy under `tmp/phase-fp/harness-*` (auto-cleaned); iasl
base 0/0/85 remarks -> patched 0/0/85 (AML 14196 -> 14216 bytes);
duplicate watched `Device()` = 0.

- Normal: `logs/phase-wifi-harness.log` — **PASS, exit 0**
  (24 pass / 0 fail / 1 warn [MMIO2 sisters-only]).
- Seed: `--seed` bumps QWLN membase `0x18800000 -> 0x18801000`
  (+0x1000; the ECAM-analog — no ECAM exists on this path) in the
  temp patched copy -> `logs/phase-wifi-seed.log` — **FAIL,
  exit 1**, exactly 1 failing check (`crs-win-dt`).
- Post-cleanup rerun (clones removed from `tmp/phase-fp/`):
  `logs/phase-wifi-harness-fallback.log` — **PASS, exit 0**
  (INF via `tmp/phase-drivers2/moorea-pristine`, sisters via
  stated fallback constants).

## Merged6 integration note

Apply `patches/wifi-complete.patch` to the merged4-derived base
(one hunk, AMSS `_DEP` + comment; no other device touched).
Re-run `scripts/test-wifi-acpi.py` (expect PASS; if run after
`tmp/phase-fp/` cleanup it uses the moorea-pristine clone or
fallback constants and sister fallback constants — both stated
in its INFO lines). The DXE-Heap MSA carve-out (firmware lane)
and PIL/TZ loader proof remain separate gates before claiming
WLAN works; BTH0 needs no merged6 change.
