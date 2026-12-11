# VFE0 / JPGE camera ACPI audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope (proposed fragment only, no base DSL edited):
`acpi/extra-vfe.dsl` + `scripts/test-vfe-acpi.py` + this audit.
Host-only, no device. `merged3` untouched.

## Verdict per device

| Path | Verdict | One-line reason |
|---|---|---|
| \_SB.JPGE | ADD-FRAGMENT | BSP INF `ACPI\QCOM1436` + sister `_CRS` exact-equal to stock DT regs/IRQs + `_DEP` satisfiable after CAMP trim (below) |
| \_SB.VFE0 | DEFER | BSP INF `ACPI\QCOM1428` exists, but verbatim sister `_CRS` fails strict ⊆DT (9/11 windows exceed DT node regs) and `_DEP` CAMP is absent; DT-clamped `_CRS` is an unproven driver-contract guess |
| \_SB.GPU0.AVS0 | DEFERRED-BY-DESIGN | Unchanged (DOD-AUDIT.md): null-HID `_ADR 0x24321` camera child, no BSP INF, `_DEP {MMU0,IMM0,VFE0}` unsatisfiable by design |

Fragment therefore emits **JPGE only**; VFE0 is zero-scope in this lane.

Proof: `python3 scripts/test-vfe-acpi.py` → `logs/phase-vfe-harness.log`
(**PASS**, exit 0; temp merged3+fragment iasl 0 errors / 0 warnings).
Seed `--seed` (HID `QCOM1436→QCOM9999`) → `logs/phase-vfe-seed.log`
(**FAIL**, exit 1). Sister/DT/INF verbatim extracts:
`logs/phase-vfe-sister-probe.log`, `logs/phase-vfe-dt-probe.log`,
`logs/phase-vfe-inf-probe.log`. Clones:
Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d and Moorea
BSP@3a2f39bc612f648c1e12c6dfa38821229b0e95c7 under `tmp/phase-vfe/`
(removed at lane end; harness falls back to `out/driver-manifest.json`,
mode stated in output).

Context read (unchanged): `acpi/DEVICE-GAP-AUDIT.md` rows
`\_SB.VFE0`/`\_SB.JPGE` = A71-PRESENT-MISSING-ACPI (camera lane,
rank 10, blocked on CAMP `_STA`-Zero decision), `\_SB.GPU0.AVS0` +
CAMP/CAMS/CAMF/MPCS rows DEFERRED/PRESENT-MISSING as cited there;
`acpi/DOD-AUDIT.md` (sister `_DOD {0x24321}` = AVS0 camera `_ADR`,
A71 stub `Zero` kept); `INVENTORY.md:92-95` (cameras declared only).

## Sister ASL (both sisters, Silicium-ACPI@d95abf4)

| Device | surya (SM7150) | a52q (SM7125) | Difference that matters |
|---|---|---|---|
| JPGE | surya:41782 `QCOM1436` `_UID 0x17`, `_DEP {CAMP,MMU0}`, `_CRS` AC4E000/4000 + AC52000/4000, IRQ 0x1FA/0x1FB, PERF (JPEG0_CLK/DMA_CLK), no `_STA` | a52q:52601 `QCOM0836`, same shape, `_CRS` lengths truncated 0x340/0x1B4 | a52q HID matches no Moorea INF; surya lengths used |
| VFE0 | surya:41866 `QCOM1428` `_UID 0x16`, `_DEP {MMU0,PEP0,CAMP}`, `_CRS` 11 windows + 10 IRQs (below), PERF, no `_STA` | a52q:52686 `QCOM0828`, same `_DEP`, `_CRS` window set differs (e.g. DRAM 0x97A00000 vs surya 0x8AB00000; several surya windows absent) | a52q HID matches no INF; window sets are platform-specific aggregates, not a fixed contract |
| CAMP | surya:41421 `QCOM1435` `_UID 0x1B`, `_DEP {PEP0,PMIC}`, **`_STA Return (Zero)` surya:41431-41434**, `_CRS` AC40000/1000 + AC42000/5000 + AC4A000/1000 + AC4B000/1000, IRQ 0x1EC/0x1ED/0x1EB | a52q:52223 `QCOM0835`, `_DEP {PEP0,PMIC,PML0}`, `_STA Return (0x0F)` | Even on surya, CAMP never starts — so sister VFE0/JPGE `_DEP CAMP` chains are unsatisfiable there too (consistent with sister camera ❌) |
| MPCS/CAMS/CAMF | surya:41733/41585/41659, `_DEP {CAMP}` / `{MPCS}` / `{MPCS}`; CAMS/CAMF `_STA Zero` | a52q:52536/52388/52462, CAMS/CAMF `_STA 0x0F` | Context only; none emitted here |

Body scan (harness-log probe): VFE0/JPGE bodies contain only
`_DEP/_HID/_UID/_CRS/PERF`; the only `\_SB` refs are the `_DEP`
targets. No `_PS0/_PS3`/ABD writers to retarget.

## DT trace (A71 / SM7150)

Mainline `sm7150.dtsi` has **no camera nodes at all**: 0 hits for
`camss`, `jpegenc`, `cam_vfe`, `acaf000`, `ac4e000`, `acb7000`
(there is no `camss@acb7000` node in mainline — nor in stock; stock
`sdmmagpie-camera.dtsi` organizes per-IP nodes under `&soc`).
Mainline `sm7150-samsung-a715f.dts` likewise has no `cam-sensor`
nodes (camera GPIOs deferred there); the stock r07 overlay declares
`qcom,cam-sensor@0/@1/@8/@3/@2/@4` (overlay:6757/6809/6859/6909/6957/7006).
All `_CRS` trace below is therefore against stock
`sdmmagpie-camera.dtsi` (+ stock `sdmmagpie.dtsi` for the DRAM
window), the same basis DEVICE-GAP-AUDIT used for these rows.

### JPGE — exact

| Sister window/IRQ (surya) | Stock DT | Result |
|---|---|---|
| 0xAC4E000/0x4000 | `cam_jpeg_enc: qcom,jpegenc@ac4e000` reg `<0xac4e000 0x4000>` (sdmmagpie-camera.dtsi:921-925) | exact |
| 0xAC52000/0x4000 | `cam_jpeg_dma: qcom,jpegdma@ac52000` reg `<0xac52000 0x4000>` (:944-948) | exact |
| IRQ 0x1FA = SPI474+32 | jpeg_enc `interrupts = <0 474 0>` (:928) | exact |
| IRQ 0x1FB = SPI475+32 | jpeg_dma `interrupts = <0 475 0>` (:951) | exact |

### VFE0 — bases trace, lengths fail strict ⊆DT

| Sister window (surya:41880-41923) | Stock DT node/reg | ⊆DT? |
|---|---|---|
| 0xAC00000/0x20000 | `cam_a5` :775 regs AC00000/6000 + AC10000/8000 + AC18000/3000 (:778-780) | ✗ covers inter-node gaps |
| 0xAC48000/0x1000 | `qcom,cpas-cdm0@ac48000` :527 reg :531 | ✓ exact |
| 0xAC5A000/0x4000 | `cam_fd` :974 regs AC5A000/1000 + AC5B000/400 (:978-979) | ✗ gap AC5B400–AC5E000 |
| 0xAC6B000/0x1000 | `cam_lrme` :1010 reg AC6B000/A00 (:1014) | ✗ length |
| 0xAC6F000/0x8000 (RO) | `cam_bps` :877 reg AC6F000/3000 (:880) | ✗ length |
| 0xAC87000/0xA000 (RO) | `cam_ipe0` :807 reg AC87000/3000 (:810) | ✗ length |
| 0xAC91000/0xA000 (RO) | `cam_ipe1` :842 reg AC91000/3000 (:845) | ✗ length |
| 0xACAF000/0x6200 | `cam_vfe0` :592 regs ACA F000/5200 + AC42000/6000 (:596-597) | ✗ length; 2nd reg (camnoc) is claimed by sister CAMP, not VFE0 |
| 0xACB6000/0x6200 | `cam_vfe1` :665 regs ACB6000/5200 + AC42000/6000 (:669-670) | ✗ length |
| 0xACC4000/0x5000 | `cam_vfe_lite0` :735 reg ACC4000/4000 (:739) | ✗ length |
| 0x8AB00000/0x500000 | stock `pil_camera_mem: camera_region@8ab00000` (sdmmagpie.dtsi:526-529) | ✓ exact vs stock, but mainline `sm7150.dtsi:295` says `camera@8cb00000` — source conflict |

All 10 sister IRQs trace to stock SPIs+32 (459/463/465/467/434/462/
476/464/466/438 → 0x1EB/0x1EF/0x1F1/0x1F3/0x1D2/0x1EE/0x1FC/0x1F0/
0x1F2/0x1D6). But sister VFE0 `_CRS` is an aggregate claim over ≥10
DT subdevices (a5, cpas-cdm, fd, lrme, bps, ipe0/1, vfe0, vfe1,
vfe_lite0) + DRAM — note csid0's window 0xACB3000 (:554-558,
SPI464→0x1F0) is not even in it, while its IRQ is. DEVICE-GAP's
"0xAC42000 window matches DT reg" remark refers to CAMP's window /
vfe0's 2nd reg, not a VFE0 `_CRS` entry. Verbatim copy fails the
lane gate `_CRS⊆DT`; clamping each length to the DT node length
would pass the gate textually but whether `qccamisp7150.sys`
tolerates windows shorter than the sister HW blocks (0x6200 vs
DT 0x5200 on identical SM7150 silicon) is not knowable from BSP
text. Deferred, not guessed.

## merged3 premise

Present: `\_SB.PEP0` (:44), `\_SB.MMU0` (:300), `\_SB.PMIC` (:129),
`\_SB.PSUB="SEC07150"` (:36). Absent (harness-asserted): VFE0, JPGE,
CAMP, MPCS, CAMS, CAMF, `GPU0.AVS0`. GPU0 keeps `_DOD {Zero}` +
AVS0-camera comment (:768-772) — unchanged. No merged3 `_CRS`
window overlaps JPGE's two windows. Sister `_DEP` chains as-found:
VFE0 `{MMU0,PEP0,CAMP}`, JPGE `{CAMP,MMU0}` — both unsatisfiable
verbatim (CAMP absent here; `_STA Zero` even on surya). JPGE trim
`{CAMP,MMU0}→{MMU0}` follows the established precedent
(`extra-auds.dsl` SEN2 `_DEP` trim, restore-at-integration note);
the same trim alone does not rescue VFE0 (its `_CRS` gate above).

## Moorea BSP INFs (109 UTF-16 decoded @3a2f39b)

Camera-class INFs found — **yes, drivers bind both surya HIDs**:

| INF | Models line | Class / notes |
|---|---|---|
| `Drivers/Camera/ISP/qccamisp7150.inf` | `ACPI\QCOM1428` | Class=Camera `{ca3e7ab9-b4c3-4ae6-8251-579ef933890f}`, SPECTRA 300 ISP, copies `qccamisp7150.sys` + `CAMERA_ICP_AAAAAA.elf`, WDTFSOC category |
| `Drivers/Camera/JPEGEncoder/qccamjpege7150.inf` (+ `_ffu7150` twin, same HID) | `ACPI\QCOM1436` | Class=Camera, registers WIC MFT (`QcWICEncoder7150.dll`), interfaces `JpegKMD_Encoder`/`JpegKMD_DMA`, EXIF_Make QCOM-AA |
| `Drivers/Camera/Platform/qccamplatform7150.inf` | `ACPI\QCOM1435` | CAMP platform driver service; copies `com.qti.tuned.default.bin` |
| `Drivers/Camera/MIPICSI/qccammipicsi7150.inf` | `ACPI\QCOM14A4` | MPCS MIPI-CSI service |

All plain-HID matches: **no `&SUBSYS_` lines on any camera INF**
(manifest `subsys_lines=[]`; hence no `_SUB` in the fragment).
Negative facts (full 109-INF text grep): `1429` (CAMS) 0 hits,
`1406` (CAMF) 0 hits, `AVSTREAM`/`AvStream` 0 hits, a52q codes
`0828/0836` absent. No `chi-*`/`camx*` INF or file in the BSP clone
(camera dirs contain only the 4 qccam\* driver sets above). Manifest
(`out/driver-manifest.json`) independently lists `1428`/`1436` among
INF HID codes with no DSDT HID — the gap this fragment closes for JPGE.
From BSP text only: no MHC/FrameServer camera-framework INF or
reference was found; none is claimed.

## Gates

| Gate | JPGE | VFE0 |
|---|---|---|
| HID ∈ BSP INF | ✓ `QCOM1436` (plain, no SUBSYS) | ✓ `QCOM1428` (plain) |
| `_CRS` ⊆ DT (strict) | ✓ both windows + both IRQs exact | ✗ 9/11 windows exceed DT regs (bases all trace) |
| `_DEP` satisfiable in merged3+fragment | ✓ trimmed `{MMU0}` (CAMP restore noted) | would compile trimmed `{MMU0,PEP0}`, but moot: `_CRS` gate fails + CAMP platform absent |
| iasl temp-merged | ✓ 0/0 (harness) | n/a (not emitted) |

## Consequence — acceptable scope, not a camera claim

**No camera in Windows is expected with or without this fragment.**
Sisters mark Camera ❌ (`logs/mu-silicium-status-excerpts.txt:66,274,365`;
INVENTORY.md:95 "declared only"), and the capture chain beyond
JPGE/VFE0 is entirely absent on A71: CAMP platform (absent;
`_STA Zero` on surya), MPCS/CSID-CPHY (absent), CAMS sensor module
(absent; sister SCFG bins `sunny_imx519` are SM7125 modules, A71
overlay sensors have no traced tuned/sensormodule bins, no 1429
INF), CAMF flash (absent, no INF), AVS0/CHDV enumeration via
GPU0 `_DOD` (stub `Zero`, DOD-AUDIT), and no MHC/FrameServer
evidence in BSP text. JPGE enumeration closes an ACPI gap
(HID→INF→DT exact) and may let `qccamjpege7150.sys` bind/start as
a WIC JPEG encoder (its INF registers that MFT and the device
carries its own PEP PERF clock votes) — unproven on hardware and
not claimed here. It is not boot-critical in either direction:
nothing in merged3 `_DEP`s on JPGE. VFE0 deferral likewise costs
nothing beyond the already-absent ISP: a wrong-length `_CRS`
bound to a live ISP driver is a worse failure mode than no device.

## Exact missing artifacts (to promote VFE0 / full camera)

1. CAMP device design: A71 `_STA` (replace surya `Zero`), `_CRS`/
   PCFG/PERF retarget — then restore `\_SB.CAMP` in JPGE `_DEP`
   and add it to VFE0 `_DEP`.
2. VFE0 `_CRS` contract evidence: `qccamisp7150.sys` resource
   expectations (which of the 11 sister windows/lengths it maps),
   or stock A71/QRD SM7150 ACPI showing the A71 VFE0 `_CRS`;
   resolve stock-vs-mainline pil_camera_mem 0x8AB00000 vs 0x8CB00000.
3. MPCS ownership decision for CSID/CPHY windows+IRQs
   (csid0 0xACB3000/0x1F0 currently claimed by no sister device's
   `_CRS` window) before any aggregated VFE0 claim overlaps it.
4. CAMS sensor-module SCFG/tuned bins for the A71 overlay sensors
   (`qcom,cam-sensor@0/@1/@8/@3/@2/@4`) + a 1429-binding INF or
   ChiCDK-equivalent evidence; mainline A71 camera GPIOs.
5. AVS0/CHDV + GPU0 `_DOD` camera-child design (DOD-AUDIT residual)
   and any MHC/FrameServer BSP artifact naming the camera
   framework contract. None exists in the 109 decoded INFs.

## Harness

`python3 scripts/test-vfe-acpi.py [--seed]` (stdlib): merged3
device parse (premise: camera devices absent, MMU0/PEP0 present,
AVS0 absent); fixture sister HID checks; INF HID set mode
1 tmp-clone (UTF-16 `tmp/phase-vfe/moorea/**/*.inf`) →
2 manifest → 3 embedded (mode printed); DT parse of stock
camera/sdmmagpie regs+SPIs, mainline absence facts; strict
`_CRS⊆DT` gate for sister JPGE (pass) and sister VFE0 (fail,
asserted); DEVICE-GAP + VFE-AUDIT classification coverage incl.
AVS0-unchanged; JPGE positive asserts (HID∈INF, `_UID`, trimmed
`_DEP`, `_CRS`/IRQ ⊆DT, no merged3 window overlap, no `_SUB`);
temp merged3+fragment under `tmp/phase-vfe/harness-temp/`
(iasl 0 errors/0 warnings, log `logs/phase-vfe-iasl.log`); seed
self-check + `--seed` external run must FAIL. Scratch removed;
lane clones under `tmp/phase-vfe/` removed after logs captured.
