# IPA/GSI ACPI devices — PRESENT-MISSING cluster traced (lane BU)

Host-only, no device. Scratch `tmp/phase-ipa/` only, clones removed
at lane end. Deliverables: `acpi/extra-ipa.dsl` (fragment, NOT
merged — no DSL edited), `scripts/test-ipa-acpi.py` (stdlib),
`logs/phase-ipa-*.log`. Context read-only: `DEVICE-GAP-AUDIT.md`
(IPA/GSI rows, PRESENT-MISSING rank 2), `devicegap-fixture.json`,
`MEMMAP-RESERVED-AUDIT.md` (pil_ipa_fw/gsi_mem carved in FD stack),
`INVENTORY.md` modem rows, `SUBSYS-AUDIT.md` PSUB pattern,
`AMSS-AUDIT.md` (TREE placeholder note). ADSP/CDSP are lane BS
(`extra-adspcdsp.dsl`) — not duplicated here.

**Verdict: POSITIVE fragment.** Both devices have a Moorea BSP INF
binding their sister HID **and** an A71 DT-traced `_CRS`; the sister
`_DEP` chain is satisfiable in merged3 + this fragment (TREE emitted
header-only, see below). `extra-ipa.dsl` = GSI + TREE + IPA, sister
HID/_DEP/_UID/_STA pattern, `_CRS` DT-traced (not sister-verbatim),
`Alias (\_SB.PSUB, _SUB)` → SEC07150. Harness PASS (51 checks,
live-clone mode and fixture mode); seed (IPA MMIO +0x1000) FAIL
exit 1. Enumeration ≠ enablement: DT IPA node is `disabled`
pending RPMH BCM "IP0" verification (device-test gate, §6).

## 1. Sister devices (Silicium-ACPI@d95abf4)

Clone `tmp/phase-ipa/Silicium-ACPI` @
`d95abf48088db3ee186d9c218d924fdfecd0673d` (`logs/phase-ipa-clone.log`).
surya primary (SM7150-family HID spellings = Moorea-binding); a52q
same shapes with SM7125 spellings `QCOM0870/QCOM0883/QCOM0876`
(not used — would not match Moorea 7150 INF Models).

```asl
// surya:39289 IPA
Name (_DEP, Package (0x07) { \_SB.PEP0, \_SB.RPEN, \_SB.TREE,
    \_SB.MMU0, \_SB.GSI, \_SB.GLNK, \_SB.IPC0 })
Name (_HID, "QCOM1470")            // a52q:50323 "QCOM0870"
Alias (\_SB.PSUB, _SUB)
Name (_UID, Zero)
_CRS: Memory32Fixed (0x01E40000, 0x0001FFFF)
      Interrupt (Edge, ActiveHigh, Exclusive) { 0x157 }   // 343
Scope (\_SB.IPA) _STA = 0x0F       // surya:39320

// surya:39328 GSI (separate sister device -- own HID/_CRS/_STA)
Name (_DEP, Package (0x01) { \_SB.PEP0 })
Name (_HID, "QCOM1483")            // a52q:50362 "QCOM0883"
Alias (\_SB.PSUB, _SUB)
Name (_UID, Zero)
_CRS: Memory32Fixed (0x01E00000, 0x00030000)
      Interrupt (Edge, ActiveHigh, Exclusive) { 0x1D0 }   // 464
Scope (\_SB.GSI) _STA = 0x0F       // surya:39354

// surya:39029 TREE (IPA _DEP closure)
Name (_HID, "QCOM1476")            // a52q:50064 "QCOM0876"
Alias (\_SB.PSUB, _SUB)
Name (_UID, Zero)
_STA = 0x0F
_CRS: Memory32Fixed (0xDEADBEEF, 0xBEEFDEAD) overwritten from
      \_SB.TCMA / \_SB.TCML        // surya:39050-39051
```

## 2. A71 DT trace (single `ipa` node, three reg windows)

| Source | Node | Regs | Interrupts |
|---|---|---|---|
| mainline `sm7150-samsung-a71.dts:896` (`qcom,sm7150-ipa`) | `ipa@1e40000` | `ipa-reg 0x1E40000+0x7000` (:901), `ipa-shared 0x1E47000+0x2000` (:902), `gsi 0x1E04000+0x2C000` (:903) | SPI311 `EDGE_RISING` "ipa" (:908), SPI432 `LEVEL_HIGH` "gsi" (:909), +2 smp2p (clock-query/setup-ready) |
| stock `sdmmagpie.dtsi:2760` (`qcom,ipa`, IPAv4.2 hw-ver 16) | `ipa_hw @1e00000` | `ipa-base 0x1E00000+0x34000`, `gsi-base 0x1E04000+0x2C000` (:2762-2764) | `<0 311 0>`, `<0 432 0>` "ipa-irq"/"gsi-irq" (:2765-2766) |
| overlay r07 | — | no IPA device-node override (only `pil_ipa_fw/gsi_mem` reserved labels :8299-8300) | — |

ACPI IRQ = SPI+32: IPA 343 = sister `0x157` ✓, GSI 464 = sister
`0x1D0` ✓ (numbers agree everywhere; trigger differs, §3).
SMP2P interrupts (`ipa-clock-query`, `ipa-setup-ready`) are
modem-signalled via `qcom,smp2p` states, not GIC lines — no ACPI
IRQ emitted for them (sisters likewise emit only the one GIC IRQ
per device).

Firmware regions (NOT ACPI `_CRS`): stock `qcom,ipa_fws`
pil-tz-generic pas-id 15 (`sdmmagpie.dtsi:3128-3134`) →
`pil_ipa_fw_mem`; runtime overlay values `0x9A900000+0x10000` (fw) /
`0x9A910000+0x5000` (gsi) already carved Reserv in the FD stack
(MEMMAP-RESERVED-AUDIT.md §4, patch1). `pil_ipa_gsi_mem` has no
direct DT `memory-region` reference (documented exception there).
Mainline `sm7150.dtsi:319-327` carries the same runtime values.

## 3. `_CRS` adaptation (conflicts preserved, DT wins)

| Device | Sister window | Fragment (DT-traced) | Why |
|---|---|---|---|
| IPA | `0x1E40000+0x1FFFF`, IRQ 343 Edge | `0x1E40000+0x7000` + `0x1E47000+0x2000`, IRQ 343 Edge | Sister len `0x20000` ⊄ any DT reg: mainline regs end `0x1E49000`, stock `ipa-base` ends `0x1E34000` (before the window even starts). Fragment = mainline `ipa-reg`+`ipa-shared` verbatim (contiguous `+0x9000`, emitted as the two DT regs). Risk: if qcipa maps/expects the full sister aperture it gets only the DT regs — unproven until device test; mainline Linux IPA driver works with exactly these windows. |
| GSI | `0x1E00000+0x30000`, IRQ 464 **Edge** | `0x1E04000+0x2C000`, IRQ 464 **Level** | Sister base is `0x4000` below the DT `gsi`/`gsi-base` window both DTs agree on (`[0x1E04000,0x1E30000)`; sister adds `[0x1E00000,0x1E04000)`, inside stock `ipa-base` but outside every `gsi` reg). Trigger: mainline DT says `LEVEL_HIGH` (also sm8250/sdm845 pattern); sister ACPI says Edge. DT wiring wins over sister copy (extra-gpu.dsl precedent). |
| TREE | `0xDEADBEEF+0xBEEFDEAD` ← `\_SB.TCMA/TCML` | header only, no `_CRS` | `TCMA/TCML` defined once (surya:100-101, a52q:137-138), never assigned anywhere in either sister (grep: definition + TREE `_CRS` use only, `logs/phase-ipa-clone.log`). No A71 DT node traces a real value. ADAPT = RFS0 precedent (extra-amss-deps): HID/_UID/_SUB/_STA verbatim, `_CRS` and the `TCMA/TCML` names omitted. |

## 4. Moorea BSP INF evidence (decoded @3a2f39b)

Clone `tmp/phase-ipa/moorea` @
`3a2f39bc612f648c1e12c6dfa38821229b0e95c7`; 109 INFs scanned
UTF-16 (`logs/phase-ipa-inf-decode.log`). Only true Models hits
(other `1470/1483` matches are SHA substrings in ext INF mappings):

| INF | Models lines | SUBSYS |
|---|---|---|
| `Drivers/Cellular/IPA/qcipa7150.inf:46,49` | `ACPI\QCOM1470` ×2 (TI + plain sections) | none |
| `Drivers/Cellular/GSI/qcgsi7150.inf:36,39` | `ACPI\QCOM1483` ×2 (TI + plain) | none |
| `Drivers/SOC/TrEE/QcTrEE7150.inf:38` | `ACPI\QCOM1476` ×1 | none |

No `&SUBSYS_` line in any of the three ⇒ no INF patch needed;
`_SUB=SEC07150` alias is harmless (plain-HID match binds;
SUBSYS-AUDIT.md:50-52) and matches the sister pattern.
`out/driver-manifest.json` agrees (qcipa/qcgsi `hid_models`
present, `subsys_lines: []`, `patched: false`). No modem-proxy
form: nothing in qcsubsys creates IPA/GSI children (it creates
the QCMS WLAN child `QCOM142B` under AMSS only) — own ACPI
devices are the only binding form, as on sisters.

## 5. Verdict per device

| Device | INF? | DT `_CRS`? | Sister `_DEP` in merged3? | Verdict |
|---|---|---|---|---|
| `\_SB.GSI` QCOM1483 | ✓ qcgsi7150 plain | ✓ `gsi` reg + SPI432 both DTs | ✓ `{PEP0}` verbatim, PEP0 present | **POSITIVE** — emit as traced |
| `\_SB.IPA` QCOM1470 | ✓ qcipa7150 plain | ✓ `ipa-reg`/`ipa-shared` + SPI311 (mainline only; stock has no `0x1E40000` reg) | ✓ verbatim 7-entry set once GSI+TREE emitted; PEP0/RPEN/MMU0/GLNK/IPC0 already in merged3 | **POSITIVE (adapted `_CRS`)** — window-length + GSI-trigger conflicts preserved in §3 |
| `\_SB.TREE` QCOM1476 | ✓ QcTrEE7150 plain | ✗ no DT node, sister `_CRS` placeholder | n/a (closure device) | **ADAPT header-only** — `_DEP` closure, no invented `_CRS` |

Baseline checked by harness: merged3 (53 devices) contains none
of IPA/GSI/TREE; all other IPA `_DEP` targets present.

## 6. Modem data-path consequence

AMSS (`QCOM141E`, merged3) is modem **control**: qcsubsys +
PILC load the MPSS image and create the QCMS bus (WLAN child).
IPA/GSI are the **data plane** and are not covered by AMSS:
GSI is the DMA/bus engine every modem pipe traverses, IPA is
the offload accelerator (routing/NAT/filter) plus the
`ipa_fws` firmware qcipa copies (`qcipa7150.inf` CopyFiles
`:24,32,39`; loads via PIL-TZ pas-id 15 into the carved
`pil_ipa_fw_mem`). Without these ACPI devices qcipa/qcgsi have
nothing to bind ⇒ no RmNet path — and RMNT/RVRM bridges
(device-gap rows) are still absent, so cellular **data** needs
RMNT+RVRM lanes after this fragment regardless. Modem control
(AMSS/WLAN-via-QCMS, CCID/GPS header devices) does not depend
on IPA. Remaining enablement gates (not ACPI): RPMH BCM "IP0"
clock vote (mainline DT `status=disabled`, a71.dts:889-895,932 —
stock DT has the node enabled-side with `qcom,use-ipa-pm`), PIL-TZ
auth for `ipa_fws.elf`, and TrEE driver start for TREE.

## 7. Harness + seed (`scripts/test-ipa-acpi.py`, stdlib)

Parses merged3 device/HID set, DT ipa nodes (mainline A71 + stock
sdmmagpie, local trees), INF HID set (live Moorea clone when
present — MODE stated in output — else embedded constants
cross-checked vs `out/driver-manifest.json`), sister guard when
the Silicium clone is present, and temp-merges merged3 snapshot
+ fragment (drop final `}`, append fragment, close) for iasl.

- Main: **PASS** exit 0, 51 checks — live-moorea mode
  (`logs/phase-ipa-seed.log` header) and post-cleanup fixture
  mode (`logs/phase-ipa-harness.log`, `-harness-fixture.log`).
  iasl: **0 errors, 0 warnings**, 73 remarks (pre-existing
  merged3 style), **AML 12875 bytes** — `logs/phase-ipa-iasl.log`.
  Asserts include fragment MMIO ⊆ DT reg union **and** exactly
  the DT-named regs, IRQ number+trigger == DT, HID ∈ INF set,
  duplicates = 0, all `_DEP` targets resolve.
- Seed `--seed-shift-mmio` (IPA base +0x1000 in temp copy):
  **FAIL** exit 1, exactly the 2 MMIO checks —
  `logs/phase-ipa-seed.log`.

## 8. merged4 integration

Append `acpi/extra-ipa.dsl` after `extra-amss-deps.dsl` contents
in merged3's fragment order (after wlan-bt/amss-deps/usb-sdc-fix/
storage/power/pep0/thermal/abd/display/tmp/gpu-clean; BS lane's
`extra-adspcdsp.dsl` orders anywhere — no shared `_DEP` edges
between ADSP/CDSP and IPA except via GLNK/IPC0/PEP0 already
present). Inside the fragment order is dependency-first
(GSI, TREE, IPA) though ASL `_DEP` resolves forward references.
No INF patch, no FD descriptor change (IPA FW/GSI already carved
by `a71pkg-memmap-reserved.patch` — do not build an IPA-enabled
FD without that stack). Re-run `python3 scripts/test-ipa-acpi.py`
expect PASS; then RMNT/RVRM lane for the data path.

## Residuals (preserved, not solved)

- qcipa expected IPA aperture size (sister `0x20000` vs DT
  `0x9000`) and GSI trigger (sister Edge vs DT Level): device
  test decides; fragment follows DT.
- TrEE `_CRS` design (real TCMA/TCML source) unknown; header-only
  may leave QcTrEE start unproven — same status as RFS0.
- RPMH BCM "IP0" live check + PIL-TZ `ipa_fws` load: on-device.
