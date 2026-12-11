# CAMP camera-platform ACPI audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope (proposed fragment only, no base DSL edited):
`acpi/extra-camp.dsl` + `scripts/test-camp-acpi.py` + this audit.
Host-only, no device. `merged4` and `extra-vfe.dsl` untouched.

## Verdict per device

| Path | Verdict | One-line reason |
|---|---|---|
| \_SB.CAMP | ADD-FRAGMENT | BSP INF `ACPI\QCOM1435` + sister `_CRS` subset of stock DT regs/IRQs (3 exact + 1 contained) + `_DEP {PEP0,PMIC}` verbatim satisfiable in merged4; `_STA` present-form deviation from surya (below) |
| \_SB.VFE0 | DEFER | ISP INF `ACPI\QCOM1428` exists, but with stock DT regs now re-sourced the verdict is unchanged: sister `_CRS` fails strict subset-DT (9/11 windows exceed DT node regs, table below); DT-clamped `_CRS` remains an unproven driver-contract guess |

Fragment therefore emits **CAMP only**; VFE0 is zero-scope in this lane
(second re-verdict of the VFE lane deferral, now against a fresh stock
clone — same basis, same result).

Proof: `python3 scripts/test-camp-acpi.py` → `logs/phase-camp-harness.log`
(**PASS**, exit 0; temp merged4+fragment+JPGE-full-`_DEP` iasl 0 errors /
0 warnings, `logs/phase-camp-iasl.log`).
Seed `--seed` (JPGE full `_DEP {CAMP,MMU0}` temp copy *without* the CAMP
fragment → `_DEP` target `\_SB.CAMP` assert FAIL) →
`logs/phase-camp-seed.log` (**FAIL**, exit 1; detector self-checked in
normal mode).
Sister/DT/INF verbatim extracts: `logs/phase-camp-sister-probe.log`,
`logs/phase-camp-dt-probe.log`, `logs/phase-camp-inf-probe.log`. Clones:
Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d,
Moorea BSP@3a2f39bc612f648c1e12c6dfa38821229b0e95c7 (sparse
`Drivers/Camera`), LineageOS `android_kernel_samsung_a71`@lineage-24.0
`1ba7a90fd164cd9e1137d72e63949178e73afc51` (sparse stock DTs) under
`tmp/phase-camp/` (removed at lane end; harness falls back to fixture
constants + manifest, modes stated in output).

Context read (unchanged): `acpi/VFE-AUDIT.md` (JPGE ADD-FRAGMENT in
`extra-vfe.dsl`, `_DEP` trimmed `{CAMP,MMU0}→{MMU0}` because CAMP absent,
VFE0 DEFER; CAMP INF `QCOM1435` exists, no `1429`),
`acpi/extra-vfe.dsl` JPGE (current trimmed `_DEP` line 50),
`acpi/DEVICE-GAP-AUDIT.md` CAMP row (:71: `\_SB.CAMP` =
**DEFERRED-BY-DESIGN**, one of the 36; rationale "disabled in both
sisters (`_STA Zero`); enabling on A71 needs sensor/clock retarget
decision in camera lane; verbatim copy binds nothing"). This lane is
that camera-lane decision — with one correction to the gap rationale:
a52q CAMP is **not** `_STA Zero` (probe below); only surya is.

## Sister ASL (both sisters, Silicium-ACPI@d95abf4)

| Device | surya (SM7150) | a52q (SM7125) | Difference that matters |
|---|---|---|---|
| CAMP | surya:41421 `QCOM1435` `_UID 0x1B`, `_DEP {PEP0,PMIC}`, `Alias (\_SB.PSUB,_SUB)`, **`_STA Return (Zero)` surya:41431-41434**, `_CRS` AC40000/1000 + AC42000/5000 + AC4A000/1000 + AC4B000/1000, IRQs 0x1EC/0x1ED/0x1EB, PCFG, PERF (CAMP_CLK1/CAMP_CLK2/NRT_UNCOMP_BANDWIDTH) | a52q:52223 `QCOM0835`, `_UID 0x1B`, `_DEP {PEP0,PMIC,PML0}`, **`_STA Return (0x0F)`**, `_CRS` same 4 bases with truncated lengths 0x6C/0x4E8C/0xC1C/0xC1C, IRQs 0x1F4/0x1EE/0x1EB | HID: only surya `1435` has a Moorea INF. `_STA`: surya disabled, a52q present — the enabling choice is real, see fragment note. `_DEP`: a52q `PML0` absent on A71 (merged4 lacks `\_SB.PML0`); surya form taken verbatim, no trim or invention needed |
| VFE0 (ISP) | surya:41866 `QCOM1428` `_UID 0x16`, `_DEP {MMU0,PEP0,CAMP}`, `_CRS` 11 windows + 10 IRQs (table below), PERF, no `_STA` | a52q:52686 `QCOM0828`, same `_DEP`, `_CRS` window set differs | a52q HID matches no INF; surya windows re-gated below |

Body scan: CAMP body is `_DEP/_HID/_UID/_SUB`-alias/`_STA`/`_CRS`/
PCFG/PERF only; the only `\_SB` refs are `_DEP` targets + `PSUB`
alias. No `_PS0/_PS3`/ABD writers to retarget. PCFG/PERF are
data-only packages (refs no absent object).

### `_STA` decision (the one intentional non-verbatim choice)

surya disables CAMP (`_STA Zero`), so on surya itself the sister
JPGE/VFE0 `_DEP CAMP` chains are runtime-unsatisfiable — consistent
with sister camera ❌. Copying surya verbatim would put a
namespace-present but never-present CAMP in the A71 DSDT and the
restored JPGE `_DEP` would be nominal-only. a52q shows the present
form (`Return (0x0F)`). The fragment follows a52q for `_STA` only
(explicit `Return (0x0F)`, harness-asserted): enabling CAMP with a
stock-DT-traced `_CRS` and the `1435` platform INF is the lane's
purpose, and DEVICE-GAP deferred CAMP pending exactly this decision.
No sensor retarget is needed inside CAMP: sensor bins live in CAMS
`SCFG` (absent, deferred), not in CAMP `PCFG/PERF`.

## DT trace (A71 / SM7150, stock source)

There is **no `camss@`/`cam-ss@` aggregate node** in stock
`sdmmagpie-camera.dtsi` either (1242 lines, fresh sparse clone):
stock organizes per-IP nodes under `&soc` — `cam_cci0/1`,
`cam_csiphy0-3`, `cam_csid0/1/lite0`, `cam_vfe0/1/lite0`, `cam-cpas`,
`cpas-cdm0`, `cam_jpeg_enc/dma`, `cam_a5`, `cam_fd/lrme/bps/ipe0/1`.
CAMP in ACPI is an aggregate claim over the CPAS + CCI subset of
those (its Windows-driver contract), not a DT node name. Mainline
`sm7150.dtsi` has 0 hits for `camss/jpegenc/cam_vfe/csiphy/csid/
ac40000/ac42000`; its only camera-adjacent nodes are reg-only stubs
`cam_cci0: cci@ac4a000` / `cam_cci1: cci@ac4b000` (:510-516, no
interrupts/clocks/compatible) — the DEVICE-GAP row cited those.
All `_CRS` trace below is against stock `sdmmagpie-camera.dtsi`
(+ stock `sdmmagpie.dtsi` for the DRAM window).

### CAMP — subset of stock DT (fragment gate)

| Sister window/IRQ (surya) | Stock DT | Result |
|---|---|---|
| 0xAC40000/0x1000 | `qcom,cam-cpas@ac40000` reg-names `cam_cpas_top`, reg `<0xac40000 0x1000>` (:1042-1044) | exact |
| 0xAC42000/0x5000 | same node reg2 `cam_camnoc` `<0xac42000 0x6000>` (:1044); also `cam_vfe0` reg2 (:597) / `cam_vfe1` reg2 (:670) | contained (shorter than DT window) |
| 0xAC4A000/0x1000 | `cam_cci0: qcom,cci@ac4a000` reg `<0xac4a000 0x1000>` (:151) | exact |
| 0xAC4B000/0x1000 | `cam_cci1: qcom,cci@ac4b000` reg `<0xac4b000 0x1000>` (:246) | exact |
| IRQ 0x1EC = SPI460+32 | cci0 `interrupts = <0 460 0>` (:155) | exact |
| IRQ 0x1ED = SPI461+32 | cci1 `interrupts = <0 461 0>` (:250) | exact |
| IRQ 0x1EB = SPI459+32 | cam-cpas `interrupts = <0 459 0>` (:1047) | exact |

CAMP clocks in DT (`CAM_CC_CPAS_AHB_CLK`/`CAM_CC_CAMNOC_AXI_CLK`
:1064-1066, `CAM_CC_CCI_0/1_CLK(_SRC)` cci0:159-162/cci1:254-257)
are represented in ACPI only as PERF PSTATE names
(`CAMP_CLK1/CAMP_CLK2`) — sister-verbatim, no PEP clock-name
invention in this lane.

### ISP/VFE0 re-verdict with stock regs — stay DEFER (9/11)

| Sister window (surya:41880-41923) | Stock DT node/reg | ⊆DT? |
|---|---|---|
| 0xAC00000/0x20000 | `cam_a5` :778-780 regs AC00000/6000 + AC10000/8000 + AC18000/3000 | ✗ spans inter-node gaps (AC06000–AC10000, AC1B000–AC20000) |
| 0xAC48000/0x1000 | `qcom,cpas-cdm0@ac48000` :527 reg :531 | ✓ exact |
| 0xAC5A000/0x4000 | `cam_fd` :974 regs AC5A000/1000 + AC5B000/400 (:978-979) | ✗ beyond AC5B400 |
| 0xAC6B000/0x1000 | `cam_lrme` :1010 reg AC6B000/A00 (:1014) | ✗ length |
| 0xAC6F000/0x8000 (RO) | `cam_bps` :877 reg AC6F000/3000 (:880) | ✗ length |
| 0xAC87000/0xA000 (RO) | `cam_ipe0` :807 reg AC87000/3000 (:810) | ✗ length |
| 0xAC91000/0xA000 (RO) | `cam_ipe1` :842 reg AC91000/3000 (:845) | ✗ length |
| 0xACAF000/0x6200 | `cam_vfe0` :592 regs ACA F000/5200 + AC42000/6000 (:596-597) | ✗ length; 2nd reg (camnoc) is the CAMP-claimed window above |
| 0xACB6000/0x6200 | `cam_vfe1` :665 regs ACB6000/5200 + AC42000/6000 (:669-670) | ✗ length |
| 0xACC4000/0x5000 | `cam_vfe_lite0` :735 reg ACC4000/4000 (:739) | ✗ length |
| 0x8AB00000/0x500000 | stock `pil_camera_mem: camera_region@8ab00000` (sdmmagpie.dtsi:526-529) | ✓ exact vs stock, but mainline `sm7150.dtsi:295-297` says `camera@8cb00000` — source conflict |

All 10 sister IRQs trace to stock SPIs+32 (459/463/465/467/434/462/
476/464/466/438), and all 11 bases trace to DT reg bases — lengths
and gaps are the failing part, exactly as the VFE lane found against
the same stock basis. Sourcing stock regs fresh does **not** rescue
VFE0: its `_CRS` is an aggregate claim over ≥10 DT subdevices whose
sister lengths systematically exceed the DT node regs (e.g. 0x6200
vs DT 0x5200 on identical SM7150 silicon). Clamping to DT lengths
passes the subset gate textually but is a `qccamisp7150.sys`
driver-contract guess with no host evidence. DEFER stands; the
fragment emits no VFE0. (Note csid0's window 0xACB3000 :554-558,
SPI464→0x1F0, is still claimed by no sister `_CRS` window — its IRQ
is in VFE0's list; MPCS ownership question unchanged.)

## merged4 premise

Present: `\_SB.PEP0`, `\_SB.PMIC`, `\_SB.MMU0`, `\_SB.PSUB="SEC07150"`.
Absent (harness-asserted): CAMP, JPGE, VFE0, MPCS, CAMS, CAMF, PML0
(merged4 was built before `extra-vfe.dsl` landed; JPGE is PENDING
re-merge there). No merged4 `_CRS` window overlaps CAMP's four
windows. CAMP `_DEP {PEP0,PMIC}` verbatim needs no trim — both
targets present. Adding CAMP makes the JPGE sister chain
`{CAMP,MMU0}` namespace- and `_STA`-satisfiable in merged4+CAMP+JPGE
(harness temp compile below).

## Moorea BSP INFs (Camera dirs, UTF-16 decoded @3a2f39b)

| INF | Models line | Service / notes |
|---|---|---|
| `Drivers/Camera/Platform/qccamplatform7150.inf` | `ACPI\QCOM1435` | Class=Camera `{ca3e7ab9-b4c3-4ae6-8251-579ef933890f}`; service `qcCameraPlatform` (`qccamplatform7150.sys`, demand-start); copies `com.qti.tuned.default.bin`; **no `&SUBSYS_` line** (manifest `subsys_lines=[]`; sister `_SUB` alias inert) |
| `Drivers/Camera/ISP/qccamisp7150.inf` | `ACPI\QCOM1428` | Class=Camera, SPECTRA 300 ISP, service `qcISP`, copies `qccamisp7150.sys` + `CAMERA_ICP_AAAAAA.elf` |
| `Drivers/Camera/JPEGEncoder/qccamjpege7150.inf` (+ `_ffu7150` twin) | `ACPI\QCOM1436` | Class=Camera, WIC MFT (`QcWICEncoder7150.dll`) |
| `Drivers/Camera/MIPICSI/qccammipicsi7150.inf` | `ACPI\QCOM14A4` | Class=Camera, service `qcCameraMipiCsi` (MPCS; context only, not this lane) |

All plain-HID matches: no `&SUBSYS_` line on any camera INF.
Negative facts: `1429` (CAMS) 0 hits, `1406` (CAMF) 0 hits, a52q
codes `0835/0828/0836` absent. Manifest (`out/driver-manifest.json`)
independently lists the Platform INF at `hid_codes=["1435"]`,
`subsys_lines=[]`. Exact CAMP INF filename is therefore
**`qccamplatform7150.inf`** (not a hypothetical `qccamp7150.inf`).

## Gates

| Gate | CAMP | VFE0 (ISP) |
|---|---|---|
| HID ∈ BSP INF | ✓ `QCOM1435` (plain, no SUBSYS) | ✓ `QCOM1428` (plain) |
| `_CRS` ⊆ stock DT (strict) | ✓ 3 exact + AC42000 contained; all 3 IRQs exact | ✗ 9/11 windows exceed DT regs (bases + IRQs all trace) |
| `_DEP` satisfiable in merged4+fragment | ✓ verbatim `{PEP0,PMIC}`, both present | would need trimmed `{MMU0,PEP0}` + CAMP present, but moot: `_CRS` gate fails |
| `_STA` present | ✓ `0x0F` (a52q form; surya `Zero` deviation noted) | no `_STA` in sister (default present) — moot |
| iasl temp-merged | ✓ 0/0 (harness, with JPGE full `_DEP`) | n/a (not emitted) |

## JPGE `_DEP` restore recipe for merged5 (exact lines, NOT applied here)

`acpi/extra-vfe.dsl` is **not edited** in this lane. At merged5
integration, change its current line 50:

```asl
        Name (_DEP, Package (0x01) { \_SB.MMU0 })
```

to the sister-full form (surya:41784-41788 order CAMP,MMU0):

```asl
        Name (_DEP, Package (0x02) { \_SB.CAMP, \_SB.MMU0 })
```

and refresh the stale trim comment block at `extra-vfe.dsl:25-30`
(trimmed-because-absent → restored-because-CAMP-present, cite this
audit). Insert `extra-camp.dsl` and the restored `extra-vfe.dsl`
both under `Scope (\_SB)` in merged5; textual order is irrelevant
(namespace), but CAMP must be in the same merged image — the
harness `--seed` proves the JPGE-full-`_DEP`-without-CAMP image
fails the `_DEP`-target assert (`logs/phase-camp-seed.log`).

## Consequence — acceptable scope, not a camera claim

**No camera in Windows is expected with or without this fragment.**
CAMP lets `qccamplatform7150.sys` potentially bind/start as the
camera-platform device and closes the JPGE `_DEP` chain — unproven
on hardware and not claimed here. The capture chain beyond CAMP is
still entirely absent on A71: VFE0/ISP (deferred above), MPCS/CSID-
CPHY (absent; `csid0@acb3000` ownership undecided), CAMS sensor
module (absent; no `1429` INF, A71 overlay sensors have no traced
tuned/sensormodule bins), CAMF flash (absent, no INF), AVS0/CHDV
enumeration via GPU0 `_DOD` (stub `Zero`, DOD-AUDIT), and no
MHC/FrameServer evidence in BSP text. CAMP is not boot-critical in
either direction: nothing in merged4 `_DEP`s on CAMP, and a platform
driver that fails to start degrades to a non-started Camera-class
device, not a boot failure (host-only claim limit: no device test
exists in this project for any camera device).

## Exact missing artifacts (to promote VFE0 / full camera)

1. VFE0 `_CRS` contract evidence: `qccamisp7150.sys` resource
   expectations (which of the 11 sister windows/lengths it maps),
   or stock A71/QRD SM7150 ACPI showing the A71 VFE0 `_CRS`;
   resolve stock-vs-mainline pil_camera_mem 0x8AB00000 vs 0x8CB00000.
2. MPCS ownership decision for CSID/CPHY windows+IRQs
   (csid0 0xACB3000/0x1F0 currently claimed by no sister `_CRS`
   window) before any aggregated VFE0 claim overlaps it.
3. CAMS sensor-module SCFG/tuned bins for the A71 overlay sensors
   (`qcom,cam-sensor@0/@1/@8/@3/@2/@4`) + a 1429-binding INF or
   ChiCDK-equivalent evidence; mainline A71 camera GPIOs.
4. AVS0/CHDV + GPU0 `_DOD` camera-child design (DOD-AUDIT residual)
   and any MHC/FrameServer BSP artifact naming the camera
   framework contract. None exists in the decoded camera INFs.
5. Device test: does `qccamplatform7150.sys` start on CAMP alone
   (CCI/CPAS windows + PERF votes) or fault without MPCS/CAMS?
   Host evidence cannot answer this; enumeration ≠ live platform.

## Harness

`python3 scripts/test-camp-acpi.py [--seed]` (stdlib): merged4
device parse (premise: camera devices absent, PEP0/PMIC/MMU0
present, PML0 absent); sister ground truth mode 1 tmp-clone live
parse → mode 2 embedded surya constants; INF HID set modes
1 tmp-clone (UTF-16 `tmp/phase-camp/moorea/Drivers/Camera/**/*.inf`,
incl. exact `qccamplatform7150.inf` filename/service/plain-HID
asserts) → 2 manifest → 3 embedded (mode printed); DT ground truth
mode 1 tmp-clone parse of stock `sdmmagpie-camera.dtsi` +
`sdmmagpie.dtsi` regs/SPIs/node lines (+ mainline absence/CCI-stub
facts when the sibling mainline tree is present) → mode 2 fixture
constants (embedded stock regs/SPIs, same gate counts; mode
printed, used post-cleanup); strict `_CRS⊆DT` gates for sister CAMP
(pass) and sister VFE0 (9/11 fail, asserted); DEVICE-GAP
classification coverage (CAMP DEFERRED-BY-DESIGN source row);
CAMP positive asserts (HID∈INF, `_UID`, verbatim `_DEP`, `_STA`
0x0F, `_CRS`/IRQ ⊆DT, no merged4 window overlap, PCFG/PERF present,
sister `_SUB` alias x1); JPGE chain: temp-copy `extra-vfe.dsl` with
full `_DEP {CAMP,MMU0}` — seed-detector self-check (without CAMP
misses exactly `[CAMP]`) + satisfiable with CAMP; temp
merged4+fragment+JPGE-full under `tmp/phase-camp/harness-temp/`
(iasl 0 errors/0 warnings, log `logs/phase-camp-iasl.log`).
`--seed` runs the no-CAMP chain as the main assert and must FAIL
(exit 1). Scratch removed; lane clones under `tmp/phase-camp/`
removed after logs captured (post-cleanup rerun in fixture mode:
`logs/phase-camp-harness-fixture.log`).
