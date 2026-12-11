# AUDWIN audit — vendor audio INFs vs merged8 (host-only static)

Lane AUDWIN. Sources: populated `vendor/drivers` (read-only grep),
`acpi/merged8/a71-merged8.dsl`, `acpi/AUDIO-AUDIT.md`,
`acpi/AUDIOSTK-AUDIT.md`, `acpi/SUBSYS-AUDIT.md`, `INVENTORY.md` audio
rows, BSP pristine `tmp/phase-drivers2/moorea-pristine` @3a2f39b
(read-only evidence; not this lane's scratch). Deliverables: this file,
`patches/audio-subsys-fix.patch` (POSITIVE, 2 lines),
`scripts/test-audwin.py`, `logs/phase-audwin-*.log`. No git ops, no
device ops. Scratch `tmp/phase-audwin/` only, cleaned at lane end.

Discrepancy flagged: brief says "109 INF tree"; live vendor tree has
**110 INFs = 109 BSP + `fingertips556a/FingerTipS556A.inf`** (external
touch driver stacked after populating, non-audio). Harness asserts both
counts.

**Verdict: every merged8 audio ACPI device binds in vendor except SPK1.
SPK1/TAS256X has no vendor INF — external `tas256X_win`, not BSP, never
in this tree. Two SUBSYS-only audio extensions need a SEC07150 line
(patch below).**

## 1. Audio INF census (vendor/drivers, populated tree)

Screen: paths `Drivers/Audio/**`, `Extensions/Audio/**`,
`Extensions/Subsystems/Audio/**`, `Drivers/USB/USBAudio/**` (14 INFs) +
upstream `CombinedSubsystem/qcsubsys7150.inf` (binds ADSP/QSM ACPI
devices, creates audio PDOs) + `HexagonLoader/qcpil7150.inf` (PIL
firmware, §4). HardwareID/model lines verbatim (UTF-16 decoded;
full dump `logs/phase-audwin-census.log`, services
`logs/phase-audwin-services.log`). No model line in any audio INF
carries a `Q6` or `LPA` token (0 hits, harness-asserted).

| INF (vendor-relative) | Models verbatim (HWIDs) | Class | Service .sys |
|---|---|---|---|
| `Drivers/Audio/Orientation/AudioService7150.inf`:36 | `ACPI\QCOM14D2` | SYSTEM | none — `svchost.exe -k AudioServiceGroup` :57 (NO_DRV) |
| `Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf`:57,60 | `ACPI\QCOM1460` ×2 (TI/plain) | SYSTEM | `qcadsprpc7150.sys` (+ti) |
| `Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf`:46,49 | `ACPI\QCOM148A` ×2 (TI/plain) | SYSTEM | `qcadsprpcd7150.sys` (+ti) |
| `Drivers/Audio/ADCM/qcadcm7150.inf`:40 | `ADSP\QCOM1424` | SYSTEM | `qcadcm7150.sys` |
| `Drivers/Audio/Device/qcauddev7150.inf`:42-57 | `ADCM\QCOM1425`, `AUDD\QCOM1437` (plain ×2 sets); `ADCM\VEN_QCOM&DEV_1425&SUBSYS_QRD07150/IDP07150`, `AUDD\VEN_QCOM&DEV_1437&SUBSYS_QRD07150/IDP07150` (×2 sets) | Media | `qcauddev7150.sys` (+ti) |
| `Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf`:43,46 | `AUDD\QCOM142C` ×2 (TI/plain) | MEDIA | `qcaudminiport7150.sys` (+ti) |
| `Drivers/Audio/Slimbus/qcslimbus7150.inf`:45 | `ADSP\QCOM1410` | SYSTEM | `qcslimbus7150.sys` |
| `Drivers/Audio/ListenSoundModel/QCListenSM7150.inf`:26 | `AUDD\QCOM142C` | Extension | none |
| `Drivers/Audio/ListenSoundModel/QCListenSM_swc7150.inf`:34 | `SWC\VEN_QCOM&DEV_QCListenSoundModel&PLAT_7150` | SoftwareComponent | none |
| `Drivers/USB/USBAudio/QcUSBAudio7150.inf`:38 | `ACPI\QCOM1490` | USBDevice | `QcUSBAudio7150.sys` |
| `Extensions/Audio/ACDB/qcacsp7150.inf`:61-62 | `ADSP\VEN_QCOM&DEV_1424&SUBSYS_CLS07150`, `ADSP\VEN_QCOM&DEV_1424&SUBSYS_QSIP7150` | Extension | none |
| `Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf`:23-25 | `AUDD\VEN_QCOM&DEV_142C&SUBSYS_CLS07150`, `AUDD\VEN_QCOM&DEV_142C&SUBSYS_CLSA7150`, `AUDD\VEN_QCOM&DEV_142C&SUBSYS_QSIP7150` | Extension | none |
| `Extensions/Audio/Device/qcauddev_ext7150.inf`:36-37 | `ADCM\QCOM1425`, `ADCM\VEN_QCOM&DEV_1425&SUBSYS_QSIP7150` | Extension | none |
| `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf`:132-146 | `ACPI\VEN_QCOM&DEV_141D&SUBSYS_IDP07150/SEC07150/IDPA7150/QRD07150/QRDA7150`; same 5 for `DEV_14DF` (PIL), `DEV_14DC` (PDSR) | Extension | none |
| `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`:46-81 (upstream) | audio-relevant: `ACPI\QCOM141D`, `ACPI\QCOM1420` (plain, TI+plain); rest AMSS/CDSP/SSDD/SPSS/thermal (see log) | SYSTEM | `qcsubsys7150.sys` (+ti) |
| `Drivers/SOC/HexagonLoader/qcpil7150.inf`:44 (PIL, §4) | `ACPI\QCOM14DF` | System | `qcpil7150.sys` |

Count: **14 audio-path INFs** (+2 upstream/firmware context rows).
`TAS256` token: **0 hits in all 110 vendor INFs** (harness-asserted).

## 2. Bind verdict per merged8 audio device

merged8 exact lines (`logs/phase-audwin-merged8.log`):
`\_SB.PSUB="SEC07150"` :35; SPK1 `TAS256X`+`_SUB` alias :908-909;
PILC `QCOM14DF`+alias :1619-1620; ARPC `QCOM1460`+alias :2569-2570;
ADSP `QCOM141D`+alias :2579-2580; ARPD `QCOM148A`+alias :2662-2663;
AUDS `QCOM14D2` :2706 with **no `_SUB` alias** (:2707 `_UID Zero`);
QSM `QCOM1420` :2718. `AUDD`/`AFT1`/`ADCM` Device definitions: absent
(0 hits — driver PDOs, AUDIOSTK §2).

| merged8 device (_HID) | Binding INF in vendor? | Verdict |
|---|---|---|
| `\_SB.AUDS` `QCOM14D2` | yes — `AudioService7150.inf:36` plain `ACPI\QCOM14D2` | **BOUND** (plain; no `_SUB` on device, SEC line would never generate) |
| `\_SB.ARPD` `QCOM148A` | yes — `qcadsprpcd7150.inf:46,49` plain `ACPI\QCOM148A` | **BOUND** |
| `\_SB.ARPC` `QCOM1460` | yes — `qcadsprpc7150.inf:57,60` plain | **BOUND** (upstream) |
| `\_SB.ADSP` `QCOM141D` | yes — `qcsubsys7150.inf:46,65` plain (+ ext SEC line, §3) | **BOUND** (upstream; creates `ADSP\QCOM1424` PDO, qcsubsys INF `Desktop\2 _HID="QCOM1424"` :330) |
| `\_SB.QSM` `QCOM1420` | yes — `qcsubsys7150.inf:47,66` plain | **BOUND** (service-manager context) |
| `\_SB.PILC` `QCOM14DF` | yes — `qcpil7150.inf:44` plain (+ ext SEC, §4) | **BOUND** (firmware loader) |
| `\_SB.SPK1` `TAS256X` | **no** — 0 INF hits for TAS256 in vendor tree | **GAP in vendor tree: external `tas256X_win.inf` binds `ACPI\TAS256X` (merged8:908 comment); not BSP, not in `vendor/drivers`** (TASWIN lane; source-only, needs adaptation+signing) |

Gap list (exact): **`\_SB.SPK1` (`TAS256X`) only.** AUDD/AFT1 ACPI
absence is by design (AUDIOSTK §3 harmless-absent; binding via
qcsubsys→qcadcm PDOs `ADSP\QCOM1424`/`ADCM\QCOM1425`/`AUDD\QCOM142C`/
`AUDD\QCOM1437`, all present above).

## 3. SUBSYS_SEC07150 coverage for bound audio INFs

BSP census (SUBSYS-AUDIT §1, UFSWIN §3): 90 `&SUBSYS_` lines / 21 files,
0 `SEC07150` pristine. Audio families among them: `qcauddev7150` (8),
`qcacsp7150` (2), `qcaudminiport_Extension7150` (3), `qcauddev_ext7150`
(1), `qcsubsys7150` (8), `qcsubsys_ext_adsp7150` (12). In the
*populated* vendor tree, SEC07150 lines exist only where the 4-stack
already added them: `qcsubsys7150` AMSS ×2 (amss patch) and
`qcsubsys_ext_adsp7150` DEV_141D/14DF/14DC ×3 (pil-ext patch) — 5 audio-
path SEC lines total, 17 tree-wide in 9 files.

Per SUBSYS §4 rule (plain suffices iff same INF carries same-DEV plain;
SUBSYS-only families need the SEC line):

| Audio INF | Family shape | SEC07150 in vendor? | Verdict |
|---|---|---|---|
| `AudioService7150` (14D2) | plain only; AUDS has no `_SUB` | no | not needed — plain binds, SUBSYS token never generated |
| `qcadsprpc` (1460) / `qcadsprpcd` (148A) | plain only | no | not needed — plain present (§4 base rule) |
| `qcadcm` (1424 PDO) | plain only | no | not needed — plain `ADSP\QCOM1424` present |
| `qcauddev` base (1425/1437) | plain + IDP/QRD SUBSYS | no | not needed — plain per-prefix lines (§4 "Audio Device base: Yes/Optional") |
| `qcaudminiport_Base` (142C PDO) | plain only | no | not needed — plain present |
| `qcslimbus` (1410 PDO) | plain only | no | not needed — plain present |
| `QCListenSM7150` (142C) | plain only (Extension class) | no | not needed — plain present |
| `QCListenSM_swc7150` | `&PLAT_7150` only | no | not needed — SWC child, no `_SUB` concept |
| `QcUSBAudio7150` (1490) | plain only | no | not needed — plain present; no merged8 device/`_SUB` |
| `qcauddev_ext7150` (1425) | plain + QSIP SUBSYS | no | not needed — plain `ADCM\QCOM1425` binds (§4 exception); SEC→`_Ext_QSP` install would also be wrong for A71 (QSP reg = Maxim/Realtek ext-codec profiles, INF:60-85) |
| `qcsubsys7150` base (141D/1420) | plain + AMSS SUBSYS | AMSS only | not needed for ADSP/QSM binding — plain present (§4 CombinedSubsystem base) |
| `qcsubsys_ext_adsp7150` (141D/14DF/14DC) | SUBSYS-only | **yes ×3** (pil-ext) | done — device `_SUB`=SEC07150 (merged8:2580), lines match |
| **`qcacsp7150` (1424 PDO)** | **SUBSYS-only (CLS/QSIP), no plain** | **no** | **NEEDED — patch** |
| **`qcaudminiport_Extension7150` (142C PDO)** | **SUBSYS-only (CLS/CLSA/QSIP), no plain** | **no** | **NEEDED — patch** |

Why the two SUBSYS-only extensions (§4 row: extensions needed per
pattern plus device exists): the PDO devices exist at runtime
(qcsubsys `Desktop\2 QCOM1424`; qcauddev AUDD PDO `QCOM142C`), and the
parent `.sys` binaries construct `&SUBSYS_` hardware IDs from the
`_HID`/`_SUB`/`_HRV` values (`qcsubsys7150.sys` strings
`_HID`/`_SUB`/`_HRV` adjacent `\VEN_`/`&DEV_`/`&SUBSYS_`/`&REV_` at
0xb7238-0xb72b8; `qcauddev7150.sys` same triplet 0x57478-0x57498).
merged8 ADSP `_SUB` = PSUB = `SEC07150`, so the stamped PDO hardware
ID is `…&SUBSYS_SEC07150`, which neither extension INF lists — ACDB
calibration files resp. miniport extension registry never install.
Install-section routing: `SEC07150` takes the CLS install —
`CLS07150`+`CLSA7150` are the MSM/APQ sibling pair already routed to
`Extension_Device_CLS`/`_CLS_Inst` in both INFs, and SEC07150 is the
MSM platform _SUB (cf. PLATIDs 07150=MSM, 7150-APQ suffix pattern);
the QSIP install (extra APO/QSP registry) is left untouched.
Residual: host-only static proof only; on-device PDO hardware-ID list
confirming `SUBSYS_SEC07150` is the acceptance check.

## 4. Patch + ADSP firmware load path

`patches/audio-subsys-fix.patch` (POSITIVE, 2 added lines, 0 removed):
targets **BSP pristine paths** `Extensions/Audio/ACDB/qcacsp7150.inf`
and `Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf`
(not vendor copies — vendor is generated). It is **stack position 5,
after `moorea-pil-ext-subsys.patch`** (current 4-stack:
a71-subsys → amss-subsys → pil-pgm → pil-ext; files disjoint from all
four). `scripts/stage-drivers.py` does not apply it yet — staging lane
must add it as 5th patch (same decode-UTF16 → `git apply` → re-encode
method). Apply-test on decoded pristine copies:
`logs/phase-audwin-patchapply.log` — 5-patch stack rc=0 all clean,
each target gains exactly 1 SEC07150 line.

ADSP firmware (Windows PIL path, 3 lines): PILC `QCOM14DF` binds
`qcpil7150.inf` (+ SEC ext line in `qcpilEXT7150.inf:32`, pil-ext);
ADSP device `_DEP` includes PILC (merged8:2578), so PIL starts first.
Image: `qcsubsys_ext_adsp7150.inf` `AdspImagePath=%13%\qcadsp7150.mbn`
:160 (+ `adspr.jsn`/`adsps.jsn`/`adspua.jsn` sidecars in same dir),
`SubsystemLoad\ADSP MemoryReservation=0x2800000` :180 (pil-ext value,
matches INVENTORY ADSP region `0x97F00000+0x2800000`). No `.mdt`
split-image labels in vendor audio/PIL INFs — single `.mbn` ELF path.

## 5. Harness

`python3 scripts/test-audwin.py` (stdlib, live vendor grep):
110 total / 109 BSP INFs, 14 audio INFs, per-INF model tokens above,
service `.sys` checks, 0 TAS256 hits, 0 Q6/LPA model tokens, merged8
_HID/_SUB/absent-device checks, patch shape (2 adds/0 dels, BSP
targets, no `diff --git` headers — stage format). Post-cleanup rerun
PASS (`logs/phase-audwin-harness.log`).
`python3 scripts/test-audwin.py --seed`: flips `QCOM14D2`→`QCOM14D9`
in tmp copy under `tmp/phase-audwin/seed/` → FAIL exit 1
(`logs/phase-audwin-seed.log`); seed dir self-removed.

## Evidence index

- Census/services: `logs/phase-audwin-census.log`,
  `logs/phase-audwin-services.log`.
- merged8 scopes: `logs/phase-audwin-merged8.log` (PSUB:35,
  SPK1:906-911, PILC:1617-1621, ARPC:2566-2570, ADSP:2576-2581,
  ARPD:2655-2663, AUDS:2704-2707, QSM:2716-2719).
- Patch apply (5-stack): `logs/phase-audwin-patchapply.log`.
- Harness/seed: `logs/phase-audwin-harness.log`, `phase-audwin-seed.log`.
- Prior lanes: AUDIO-AUDIT.md (PDO cascade :27-49, container
  verdicts), AUDIOSTK-AUDIT.md (AUDD/AFT1 harmless-absent, SPK1 _DEP),
  SUBSYS-AUDIT.md §1/§4 (90-line census, family rules),
  UFSWIN-AUDIT.md §3 (per-file SUBSYS counts), TASWIN-AUDIT.md
  (external tas256X_win), DRIVERS-AUDIT.md:239-241 (4-stack order).
