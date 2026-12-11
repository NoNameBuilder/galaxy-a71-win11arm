# A71 touch controller ACPI completeness — NEGATIVE (phase-touch)

Deliverables: `patches/touch-complete.patch` (**NEGATIVE, comment-only** vs
`acpi/perfect3/a71-perfect3.dsl`), `scripts/test-touch-acpi.py`,
`logs/phase-touch-harness.log` (**PASS** 19/19, exit 0),
`logs/phase-touch-seed.log` (**FAIL as designed**, exit 1),
`logs/phase-touch-fallback.log` (post-cleanup constants mode).

**Verdict: touch child stays absent from perfect3.** The SE7 bus controller
(`I2C8`, QCOM1411) is already correct against DT. No touch device is added:
no ACPI `_HID` is traced for any A71 population in any source, the Moorea
BSP ships no touch driver, and the three DT populations conflict per-unit
with different I2C addresses, so neither single-device `_CID` probe-all nor
a silently-picked single child is honest. Patch only expands the existing
conflict comment at perfect3:643-644 stating this; code tokens unchanged.

Conflict source (exact): `acpi/PERFECT-AUDIT.md:138-140` UNRESOLVED #15 —
"**Pre-existing conflicts** (unchanged from phase-2 AUDIT.md): touch
populations, RAM size, vol-down PON-resin omission, live-FDT vs stock-DTB
region notes." Probe-all recommendation: `INVENTORY.md:36-48` +
`PHASE3B.md:137-145` (order SEC Y771, ST FTS, Synaptics).

## Population evidence per source

All touch ICs sit on SE7 I2C (`qupv3_se7_i2c` @0xA84000, ACPI `I2C8`).
SE7 identity: mainline `sm7150.dtsi:1969-1981` (`reg <0 0xa84000 0 0x4000>`,
`GIC_SPI 354` → ACPI IRQ 386); stock `stock-a71.dts:8113-8129` (same reg,
SPI `0x162`=354, `status="disabled"`, no children — base DTB only;
`stock-a71.dts` is byte-identical to hakios `tmp/live.dts`, verified by
`diff -q`). r07 fixup `qupv3_se7_i2c = fragment@35+fragment@88+fragment@147`
targets (`...r07.dts:8251`) puts every node below on this bus.

| Population | Mainline `sm7150-samsung-a71.dts` | Stock overlay r07 | Other |
|---|---|---|---|
| **SEC Y771** `sec,sec_ts` @0x48 | `samsung,s6sy761` touchscreen@48 :1797-1806, IRQ TLMM9 `IRQ_TYPE_LEVEL_LOW`, **no reset-gpios**, supplies `tsp_dvdd`+`tsp_ldo_avdd`; comment :1794-1795 "per-unit alternate … absent IC NACKs probe" | frag88 `touchscreen@48` :4793-4824 (`sec,sec_ts`, reg 0x48, `sec,irq_gpio` TLMM9/0x2008 :4803, `sec,dvdd_gpio` PM6150Gpio4 :4804 via pm6150_gpios fixup :8261, fw `tsp_sec/y771_a71_1l.bin` :4809); frag147 :7920-7922 sets it `ok` | hakios measured/exercised (`INVENTORY.md:38-41`: I2C 0x48 SE7, IRQ GPIO9, AVDD GPIO56 3.3V, DVDD PM6150 GPIO4) — only population with exercised evidence |
| **ST FTS** `st,fts` @0x49 | `st,stmfts` touchscreen@49 :1777-1792, IRQ TLMM9 LEVEL_LOW, `reset-gpios` TLMM8 ACTIVE_HIGH, supplies `pm6150_l10`+`pm6150l_l7` | frag35 `st_fts@49` :2876-2893 (`st,fts`, reg 0x49, `st,irq-gpio` TLMM9/0x2008 :2887, `st,reset-gpio` TLMM8/0x0 :2888); frag35 sets DT fallback `qcom,i2c-touch-active="st,fts"` :2873 | r07 rail fixups :8252-8253 agree with mainline supplies |
| **Synaptics** `synaptics,dsx-i2c` @0x20 | absent (no upstream node modelled) | frag35 `synaptics_dsx@20` :2895-2917 (reg 0x20, irq TLMM9/0x2008, reset TLMM8/0x0 :2910-2911, same rails per fixups :8252-8253) | node-only evidence (`PHASE3B.md:143`); part string "s3908" appears in **no** scoped source (repo + mainline `dts/qcom` grep = 0 hits) — untraced, not claimed |
| Imagis @0x50 / Melfas @0x48 | absent | frag88 `touchscreen@50` imagis :4746-4764 + `mms_ts@48` melfas :4766-4791 (both `project-name/fw …a70s…`); **frag147 :7912-7918 disables both** | excluded: disabled in final r07 merge, a70s project strings; Melfas also collides @0x48 with SEC |

Selection mechanism (`PHASE3B.md:111-127`, kernel@1ba7a90): bootloader
cmdline `touch=<compatible>` gates ST/Synaptics drivers
(`check_assigned_tp`), DT fallback is `"st,fts"`; SEC Y771 does not gate —
it probes and fails I2C reads on non-SEC units. DT therefore carries every
population enabled and drivers self-select. Windows equivalent would be
probe-all by address + chip-ID read (`PHASE3B.md:137-139`) — but that needs
one ACPI device **per address** (0x48/0x49/0x20 differ), each with a real
`_HID` a Windows driver binds. Neither exists (below).

## Sister + BSP evidence

| Source | Touch device | Pattern |
|---|---|---|
| surya TSC1 (`Silicium-ACPI@d95abf4 …/Xiaomi/surya/Decompiled/DSDT.dsl:43486-43559`) | `_HID "NTTS36672C"` :43488, `_DEP {PEP0,GIO0,SPI1}`, `SpiSerialBusV2` :43500-43504, `GpioInt Edge/ActiveLow/ExclusiveAndWake/PullUp` pin 9 :43505-43510 | one device, single board-specific HID, **_CID count 0**, no reset GPIO |
| a52q TSC1 (`…/Samsung/a52q/Decompiled/DSDT.dsl:54406-54478`) | `_HID "STFT556A"` :54408, `_DEP {GIO0,I2C8,PEP0}`, `I2cSerialBusV2 0x0049` :54420-54423, `GpioInt Level/ActiveLow/Exclusive/PullUp` pin 9 :54424-54429 | same: one device, single HID, **_CID count 0**, no reset GPIO |
| Moorea BSP INFs (`windows_silicon_qcom_moorea@3a2f39b`, 109 INFs decoded utf-16/utf-8) | **no touch INF at all**: 0 touch-token hits (NTTS/STFT/FTTS/SNPT/GDGT/Synaptics/FocalTech/FTS/sec_ts/touchscreen), 0 HID/Input-class INFs, 0 `SEC07150` lines in pristine INFs. Only bus glue: `qci2c7150.inf:41` binds `ACPI\QCOM1411` | no `_HID` to emit, no driver to bind; BSP-INF-only citation cannot support any HID-over-I2C `_HID` claim for A71 |

Sisters emit one TSC1 per **board** because each sister board has one
population. There is no sister/BSP `_CID`-list probe-all pattern to follow
(verified programmatically: `_CID` count 0 in both TSC1 blocks). A71's
three addresses (0x48/0x49/0x20) also defeat the single-device form: one
`_CRS` I2C address can only ever reach one IC. Three devices would each
claim `GpioInt` pin 9 Exclusive (resource conflict; sisters model a single
Exclusive claimant) and each needs an invented `_HID` — the exact
silent-pick/invention the project rules forbid
(`PERFECT-AUDIT.md:11-14`; `DEVICE-GAP-AUDIT.md:120` already marks sister
TSC1 HARDWARE-ABSENT on A71: "Neither IC is on A71").

## Perfect3 current vs DT truth — proof table

| Item | Perfect3 now | DT truth | Match? |
|---|---|---|---|
| SE7 bus device | `I2C8` HID QCOM1411, MMIO 0xA84000/0x4000, IRQ 386 (:665-683) | dtsi:1969-1972 SPI354→386; stock:8115-8116 | **yes** |
| Touch child device | absent; comment :643-644 (now expanded by patch) | 3 conflicting populations, per-unit unknown | **yes (deliberate)** — see verdict |
| IRQ pin 9 / reset pin 8 | unclaimed (GIO0 present, :TLMM 0-119 dtsi:982) | all populations IRQ TLMM9; reset TLMM8 (ST/Syn only) | n/a — no claimant to conflict |
| `_DEP` anchor for future child | `I2C8`+`GIO0`+`PEP0` all exist | sister pattern `{GIO0,I2C8,PEP0}` (a52q) | yes, ready when unblocked |

Merged3 (`acpi/merged3/a71-merged3.dsl:670-671,692-710`) is identical:
same comment, same controller-only I2C8, no TSC device.

## Conflicts preserved (not silently picked)

1. **Populated IC per unit**: SEC (hakios-exercised) vs ST (r07 DT fallback
   default + mainline choice) vs Synaptics (node-only). Bootloader board-ID
   decides at runtime (`INVENTORY.md:46-48`); unknowable host-side.
2. **SEC DVDD enable**: r07 = PM6150 GPIO4 (`sec,dvdd_gpio` pm6150_gpios
   fixup :8261; frag87 pinctrl :4726-4738) vs mainline regulator on TLMM4
   (`tsp_dvdd`, a71dts:798-803). INVENTORY sides with r07 (PM6150 GPIO4).
3. **SEC IRQ flags**: r07 node `interrupts=<9 0>` :4798 vs `sec,irq_gpio
   <9 0x2008>` :4803; mainline `IRQ_TYPE_LEVEL_LOW` + sister a52q
   Level/ActiveLow converge on LevelLow for the gpio prop.
4. **SEC has no reset-gpio** in r07 or mainline (power/reset via dvdd
   rail); ST/Synaptics both TLMM8 ACTIVE_HIGH (flags 0x0 / explicit).
5. "s3908" Synaptics part string: absent from every scoped source.

## Patch rationale + merged4/5 integration

`patches/touch-complete.patch` vs `acpi/perfect3/a71-perfect3.dsl`:
comment-only, +13 lines at :643-644 anchor (populations, NO-INF/BSP
statement, why _CID/multi-device forms fail). Code tokens provably
unchanged (harness check). Integration: applies clean to perfect3;
merged3 carries the identical 2-line comment at :670-671, so merged4/5
take the same comment block by manual transplant above `Device (I2C1)`
(BTNS-style comment stacking; token-identical result makes order
irrelevant). No DSL was edited by this lane.

Unblock path (future lane): (1) traced ACPI `_HID` per population — stock
SEC07150 ACPI dump or vendor INF for SM7150 touch; (2) a Windows touch
driver in the BSP (none ships); (3) probe-all device model decision
(three address-disjoint devices vs `_STA`/chip-ID gating) with pin-9
sharing semantics traced. Then emit per-population TSC devices mirroring
a52q (`_DEP {GIO0,I2C8,PEP0}`, Level/ActiveLow pin 9, reset GpioIo pin 8
for ST/Synaptics only — note sisters emit no reset descriptor, so adding
one needs its own justification).

## Residual

Firmware touch-IC variant per unit is unknowable host-side (board-ID at
boot, `INVENTORY.md:46-48`); no host artifact in this repo identifies a
given unit's IC. Even a correct ACPI enumeration binds nothing until a
Windows touch driver exists for SM7150. Touch remains the known gap
`GPIO-AUDIT.md:95-98` Deferred #2 already recorded.

## Harness

`python3 scripts/test-touch-acpi.py` (stdlib): parses mainline + r07 DT
truth into per-family (addr, IRQ pin, reset pin) and asserts equals
expected {sec 0x48/9/None, st 0x49/9/8, synaptics 0x20/9/8}; scans Moorea
clone INFs (fallback constants mode stated when clone cleaned);
parses/clones-checks sister TSC1 (_CID=0); temp-applies patch under
`tmp/phase-touch/harness-*` (auto-removed), iasl base/patched both
0 errors; asserts comment-only token equality, no TSC device, I2C8 bus
truth; validator requires every touch SerialBus addr/GpioInt pin ∈ DT
truth. Seed `--seed`: TSC1 addr 0x4A (0x49+1) → `FAIL addr-traced …
NOT in DT truth`, exit 1 (`logs/phase-touch-seed.log`).
