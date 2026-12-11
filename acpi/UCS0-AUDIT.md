# UCS0 device + pin104 + USB-C PD path audit (lane CW)

Scope: `\_SB.UCS0` in `acpi/perfect3/a71-perfect3.dsl:458-465` (identical
stub in `acpi/merged5/a71-merged5.dsl:483-490`): HID `QCOM14A9`,
`_DEP{PEP0}`, `_SUB` alias→PSUB, `_UID 0` — **no `_CRS`, no methods**.
PERFECT-AUDIT.md:57,113 UNRESOLVED #8: sister GpioIo pin104 conflicts
with A71 fuel_irq gpio104; CCOT/HPDF shim unverified → omitted.
This lane closes #8 with a **REAL** patch (`patches/ucs0-complete.patch`):
sister shim added, pin104 deliberately still not added, no UCSI
device. No DSL edited.

## Verdicts

| Question | Answer |
|---|---|
| UCS0 purpose in Windows | Qualcomm proprietary Type-C connector driver device (`qcusbcucsi7150`), **not** standard ACPI UCSI. Driver reads connector/CC/mux/HPD state by evaluating UCS0 shim getters over `_SB` state names. |
| pin104 correct on A71? | **No — wrong pin, conflict proven.** TLMM104 = fuel-gauge IRQ on A71 in every DT source. No A71 TLMM pin is traced to Type-C at all (PM6150 Type-C is SPMI), so `_CRS` stays absent. |
| Missing UCSI device needed? | **No.** No Moorea INF binds `USBC000`/`ACPI0016`/`PNP0CA0`; surya/a52q (the SM7150/SM7325 Moorea sisters) have no `Device(UCSI)`; a52q PMGK is `_STA Zero` + External-only. UCS0 alone is the sister pattern. |
| Patch | **REAL**: shim (`_SB` state + 6 UCS0 methods + `HPDF`) vs perfect3. Pin resource: negative-by-design (proof below). |

## 1. UCS0 semantics (evidenced, not inferred)

Moorea BSP @3a2f39b (`tmp/phase-ucs0/moorea`, removed at lane end;
`logs/phase-ucs0-sisters-inf.log`):

- `Drivers/USB/UCSI/qcusbcucsi7150.inf`: Class `USBDevice`, models
  `ACPI\QCOM14A9` in both OS sections, comment
  `USB Type-C driver (HID_UCS0)`; services `qcusbcucsi7150.sys` /
  TI variant. **Only** HID in the whole BSP for Type-C/UCSI.
- Whole-BSP INF scan: `USBC000` 0, `ACPI0016` 0, `PNP0CA0` 0,
  `QCOM089A` (a52q PMGK) 0, `QCOM14A9` exactly that one INF.
- `qcusbcucsi7150.sys` strings: `CCVL`, `MUXV`, `DPVL`, `HPDM`,
  `HSEN` present (also `USBC_UCSI_CONTEXT`); `CCOT`/`HPDF` absent
  from the driver (writers are firmware/AML-side). Harness checks
  these live (`logs/phase-ucs0-harness.log: driver-calls-shim-getters`).

Sisters @d95abf4 (Silicium-ACPI clone in scratch,
`logs/phase-ucs0-sisters-inf.log`):

| Element | surya (SM7125) | a52q (SM7325) | A71 patch |
|---|---|---|---|
| UCS0 HID | `QCOM14A9` (42659) | `QCOM08A9` (53579) | `QCOM14A9` kept (INF-bound, SM7150 prefix 14) |
| `_DEP` | `{PEP0}` | `{PEP0}` | kept |
| `_CRS` | `GpioIo(Exclusive,PullDown,IoRestrictionNone,\_SB.GIO0){0x68}` (42669-42674) | identical pin `0x68` (53589-53594) | **not copied** (see §2) |
| Methods | `CCOT(2)` sets CCST/HSFL; getters `CCVL→CCST`, `MUXV→MUXC`, `DPVL→DPPN`, `HPDM→HPDS`, `HSEN→HSFL` (42679-42708) | byte-identical (53599-53628) | **added verbatim-shape** |
| `_SB` state | `HPDS=0, PINA=0, CCST={02}, HSFL={01}, USBC={0B}, DPPN=0x0D, MUXC={00}, PHYR=0x0D, PHYA={00}` (42634-42655) | identical (53554-53575) | only referenced subset added: HPDS/CCST/HSFL/DPPN/MUXC (+HDFL) |
| `HPDF(5)` at `_SB` | sets MUXC/CCST/DPPN/HDFL/HPDS, `Notify(GPU0,DPPN)`, `Notify(UCS0,0xA0)` (42711-42720) | identical (53631-53640) | **added** (GPU0 exists perfect3:709) |
| `Device(UCSI)` | none | none (`External(\_SB.UCSI.*)` :107-110 only) | none added |
| `Device(PMGK)` | none | `QCOM089A`, `_STA→Zero`, `_DEP{GLNK,ABD}`, ABD.Rop1 field `UCSI,384` (640-823) | none added (below) |

CEDROS contrast (why it does not transfer): Cedros IDP
(SM8350-class, Silicium `Silicon/Qualcomm/Cedros/DSDT_IDP.dsl:16755`)
has `Device(UCSI)` HID `USBC000`, `_CID PNP0CA0`, `_DEP{PMGK,UCS0}`,
MMIO `0xA0000000/0x30` VERS/CCI/CTRL/MSGI/MSGO fields, `_DSM`
`6f8398c2-…` OPMW/OPMR via `PMGK.UCSI` ABD field, and UCS0
`QCOM09A4` with MMIO `0xA0000040/0x20` + `USBR/USBW`. None of that
exists on Moorea SM7150: no such INF, no such MMIO window in A71 DT
(Type-C is SPMI, §3), PMGK HID unbound, and a52q's copy of PMGK is
disabled (`_STA Zero`) while its `\SB.UCSI` is External (defined in
no shipped a52q table in the clone). Adding it would be a dead,
unbound device invented from another SoC's BSP.

`HDFL` note: sisters declare `External(\_SB.HDFL)` (surya:26,
a52q:53) — defined outside their DSDTs. Patch defines
`Name(HDFL,Zero)` at `_SB` so `HPDF` compiles in this single-DSDT
build; initial-value semantics = sister-External, flagged here.

Skipped sister names `PINA/USBC/PHYR/PHYA`: no consumer in the
added shim (`PINA` is read at surya:38665 by an unrelated device).
Add only if a future consumer lands.

Writer-side caveat (preserved): no A71 evidence shows who calls
`CCOT`/`HPDF` (PEP firmware? GPU/DP driver?). With no writer the
getters return sister defaults (`CCST=2, HSFL=1, MUXC=0,
DPPN=0x0D, HPDS=0`) forever — inert but evaluable, which is
strictly better than the stub, where every driver evaluation
fails (method missing). Semantics of the getters themselves are
sister-identical across surya/a52q and method names are
driver-string-proven; that is the trace PERFECT-AUDIT lacked.

## 2. pin104 trace / conflict answer

Sister pin `0x68` = 104 is board wiring on surya/a52q/mi atoll
(other Silicium boards use 0x23, MMIO, etc. — pin is per-board).
On A71 every DT source assigns TLMM104 to the fuel gauge
(`logs/phase-ucs0-dt.log`, harness-parsed):

| Source | TLMM104 assignment |
|---|---|
| mainline `sm7150-samsung-a715f.dts:826-830` | `fuelgauge@3b` (`samsung,s2mu106-fuelgauge`) `interrupts = <104 IRQ_TYPE_EDGE_BOTH>` |
| mainline a715f:1287-1289 | `fg_irq_default: pins = "gpio104"` ("Stock fuel_irq (r07): gpio104, bias-disable") |
| stock r07 overlay:5013 | pinctrl `pins = "gpio104"` (fg state) |
| stock r07 overlay:6302 | `s2mu106-fuelgauge@3B`: `fuelgauge,fuel_int = <0xffffffff 0x68 0x0>` (tlmm fixup r07:8198) |
| stock r07 overlay:6296-6298 | `s2mu107-fuelgauge@3B` (r00-r07 population): `fuel_int` TLMM104 (0x68) — charger audit |

Copying sister `_CRS` would make qcusbc claim the FG IRQ line as
an exclusive sibling output (`GpioIo Exclusive PullDown`) —
same pin, wrong function, destructive conflict. **Not copied.**

Is there a correct A71 UCS0 TLMM pin instead? **None traced.**
Harness parses every Type-C node's TLMM refs: mainline
`&pm6150_typec` override (a715f:1489) — none; `pm6150.dtsi:73-110`
`typec@1500` — none (16 SPMI interrupts at slave0 0x15/0x17);
stock live `qcom,typec@1500`/`qcom,usb-pdphy@1700` — none.
The only Type-C-adjacent TLMM pins in A71 DT belong to other
chips: TLMM32 = s2mu106/107-usbpd IRQ (§3), TLMM42 = disabled
FSA4480 `ana_en`. So `_CRS` GpioIo for UCS0 has no A71-traced
value; absence is the correct resource. (TLMM32 is an input IRQ
for the absent Samsung MFD child — charger/GPIO audits already
assign it there, not to UCS0/URS0; not repurposed here.)

## 3. DT USB-C / PD path (re-verified, a715f + r07/r05 + stock)

| Node | mainline a715f | stock r07 overlay | stock r05 overlay | stock base DTB (live) |
|---|---|---|---|---|
| PM6150 Type-C (`typec@1500`, SPMI slave0) | `&pm6150_typec` **okay** (a715f:1489-1490; dtsi base disabled :109), `usb-c-connector` dual/dual try-sink, sink PDOs 5V/3A+9V/3A+12V/2.25A, source 5V/1.5A, HS/SS/SBU ports | base DTB (unchanged by overlay) | same | `qcom,typec@1500` reg 0x1500/0x100, 8 typec-* SPMI ints |
| PM6150 PD-PHY (`usb-pdphy@1700`) | in sm7150.dtsi as SPMI range stub (:561-563); supply via typec node | `qcom,dp-usbpd-detection` added frag@23 | same | `qcom,qpnp-pdphy@1700`, 8 sig/msg SPMI ints, `qcom,default-sink-caps` (=mainline sink PDOs), vdd/smb5 vbus+vconn supplies |
| PM6150 VBUS regulator (`usb-vbus-regulator@1100`) | **okay** 0.5-3A (a715f:1483-1487; dtsi base disabled) | base | base | `smb5-vbus` regulator present |
| Samsung USB-PD (`s2mu106-usbpd@3C` / `s2mu107-usbpd@3C`) | absent (mainline models FG only; comment a715f:814-816) | **okay** frag@133: reg 0x3C on i2c-gpio TLMM101/102 bus, `usbpd_int` TLMM32 (`0x20`), `usbpd_irq` state gpio32 input-enable/bias-disable | **okay** (s2mu107 variant, same TLMM32/int) | absent (overlay-applied) |
| FSA4480 analog mux (`fsa4480@43`, I2C SE9) | `status="disabled"` (a715f:1855-1863, stock r06 frag@84); sm7150.dtsi stub disabled | frag@84 target disables | frag@77 target disables | `qcom,fsa4480-i2c@43` present, no disabled status in base |
| DWC3 / QMP-DP PHY | `usb_1` okay `maximum-speed="high-speed"`, HS phy only; `&usb_1_qmpphy` **disabled** (a715f:1439-1481) | dwc3 `maximum-speed="high-speed"` frag@118; frag@119 disables QMP target | same | base `maximum-speed="super-speed"` (superseded by overlay) |
| TCPCi / Maxim TCPC / `qcom,usb-pdphy` I2C controller | **none** (0 hits, harness) | none | none | none — PD-PHY is SPMI `qpnp-pdphy`, not an I2C TCPC |

DOD-audit claims re-verified: DP disabled (QMP PHY + FSA4480
disabled in stock overlays and mainline), USB2-only wiring.

## 4. USB-C/PD verdict for Windows

- **PD negotiation is not done by Windows DWC3/UCSI software.**
  The contract (CC attach, SOP messaging, sink caps) is handled
  by PM6150 Type-C+pdphy hardware/firmware (SPMI slave0
  `typec@1500`/`pdphy@1700`, VBUS regulator) and, in the r06/r07
  stock population, the Samsung s2mu106-usbpd @3C behind the MFD
  (charger audit: no Windows device for it, correctly absent).
  Both are hardware/firmware paths that operate below the OS.
- **Windows-visible part**: connector role/CC/mux/HPD state via
  `qcusbcucsi7150` (QCOM14A9/UCS0) + shim getters, and DWC3 role
  via URS0 `_DEP{UCS0}` (already in perfect3). Before this patch
  the stub made every shim evaluation fail; after it, defaults
  are evaluable and a PEP/firmware writer (`CCOT`/`HPDF`) can
  update them when that path is proven.
- **Charging consequence**: basic sink charging per the PM6150
  sink caps (5V/9V/12V) can proceed in PMIC/PD-PHY hardware even
  if the Windows Type-C driver never starts — ACPI here gates
  *reporting/control*, not the analog contract. Do not claim
  measured charging: host-only lane, no device.
- **DP/altmode**: impossible on A71 wiring regardless (USB2-only,
  QMP+FSA4480 disabled) — no UCSI/HPD work can change that.

## 5. Patch + proof

`patches/ucs0-complete.patch` vs `acpi/perfect3/a71-perfect3.dsl`
(UCS0 block only): adds `_SB` state HPDS/CCST/HSFL/DPPN/MUXC/HDFL,
UCS0 methods CCOT/CCVL/MUXV/DPVL/HPDM/HSEN, `_SB.HPDF(5)`;
adds **no** `_CRS` pin, **no** `Device(UCSI/PMGK)`, no HID change.

`scripts/test-ucs0-acpi.py` (stdlib): parses DT ground truth
(mainline a715f + pm6150.dtsi + stock r07/r05 + stock live),
live-scans Moorea INFs + driver `.sys` strings and sister DSDTs
when the scratch clones exist (fallback constants stated in-file:
INF `{QCOM14A9}`, driver getters, sister HIDs/methods/pin),
temp-applies the patch under `tmp/phase-ucs0/`, compiles base and
patched with iasl, asserts HID∈INF∪sister, UCS0 pins⊆∅-traced-set
(pin104∈FG set, ∉UCS0 set), shim completeness, no UCSI/PMGK.

- `logs/phase-ucs0-harness.log`: **PASS 39/0**, iasl base
  `(0,0,58)` → patched `(0,0,58)`, exit 0. Fallback re-run
  (no clones): PASS 39/0.
- Seed: pin absent in DSL by design → seed-HID branch
  (`QCOM14A9→QCOM14ZZ`, deliberately not `…14A8` = real Moorea
  Rmnet HID) → `logs/phase-ucs0-seed.log` FAIL (HID-not-in-set +
  seed-detected), exit 1.
- Extraction: `logs/phase-ucs0-dt.log`,
  `logs/phase-ucs0-sisters-inf.log`.

## 6. merged6 integration

Apply `patches/ucs0-complete.patch` to the perfect3-based merged6
DSDT at the UCS0 block (merged5 UCS0 is the identical stub,
perfect3:458-465 = merged5:483-490, so the patch context applies
to both; re-check context if merged6 UCS0 moved). Do **not** add
sister `_CRS` pin104, `Device(UCSI)`, or a52q `PMGK` at merge
time — each is disproven above. Unblocks that would reopen pin/
PMGK: (a) a traced A71 TLMM pin owned by Type-C (none in any DT
source today), (b) a Moorea/SPB INF binding `QCOM089A`/`USBC000`
with an MMIO/ABD channel proven for SM7150, (c) on-device evidence
of who writes `CCOT`/`HPDF`. Until then UCS0 = HID + shim, no
`_CRS` — same stated absence as charger lane, different reason:
here the driver contract is satisfiable without pins.
