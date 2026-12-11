# A71 ARPC/AUDS/QSM/SEN2 audit (phase-auds, lane BV)

Host-only audit. No DSL edited except the new fragment proposals in
`acpi/extra-auds.dsl`. Sister DSDTs cloned to scratch
`tmp/phase-auds/Silicium-ACPI` @ `d95abf48088db3ee186d9c218d924fdfecd0673d`
and Moorea BSP to `tmp/phase-auds/moorea`
@ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (logs
`logs/phase-auds-sister.log`, `logs/phase-auds-inf.log`,
`logs/phase-auds-dt.log`; scratch removed at end of lane). Harness:
`scripts/test-auds-acpi.py` (stdlib; PASS/FAIL + exit code;
`--seed` = invented-HID negative run). Classification source rows:
`acpi/DEVICE-GAP-AUDIT.md` ARPC/AUDS/QSM/SEN2 (all
PRESENT-MISSING-ACPI there).

Scope: only the four names ARPC, AUDS, QSM, SEN2. ADSP/CDSP are the
parallel BS lane (`acpi/extra-adspcdsp.dsl`); IPA/GSI are BU. Neither
is classified here.

## Verdict summary

| Path | Verdict | HID/_CID (fragment) | Moorea INF | In `extra-auds.dsl`? |
|---|---|---|---|---|
| \_SB.ARPC | ADD-FRAGMENT | QCOM1460 | qcadsprpc7150.inf plain `ACPI\QCOM1460` | yes (merged4 dedup vs BS, below) |
| \_SB.AUDS | ADD-FRAGMENT | QCOM14D2 _UID Zero | AudioService7150.inf plain `ACPI\QCOM14D2` | yes |
| \_SB.QSM | ADD-FRAGMENT | QCOM1420 | qcsubsys7150.inf plain `ACPI\QCOM1420` | yes |
| \_SB.SEN2 | ADD-FRAGMENT | QCOM149F _CID QCOM146C | qcSensors7150.inf plain `ACPI\QCOM146C` (via _CID; HID itself has no INF) | yes, _DEP trimmed (below) |

No device is PROXY-COVERED, NO-WINDOWS-DRIVER, or
HARDWARE-ABSENT-on-A71. Proxy disproof for all four: merged3
`\_SB.AMSS` carries HID `QCOM141E` (`acpi/merged3/a71-merged3.dsl:1184`),
which matches none of QCOM1460/QCOM14D2/QCOM1420/QCOM149F/QCOM146C,
and no `\_SB.SAM0` device exists in merged3, perfect3, surya, or
a52q (grep `Device (SAM0)`/`SAM0` = 0 hits in all four DSLs;
harness asserts AMSS HID + SAM0 absence). qcsubsys child PDOs
created from AMSS/ADSP (QCOM142B/1410/1424/…) are likewise none of
the four HIDs.

## Per-device evidence

DT file tags: `sm7150.dtsi` =
`a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`,
`sm7150-samsung-a71.dts` = same dir mainline A71 board DT,
`...r07.dts` =
`a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`.
INF lines are Moorea @3a2f39b decoded UTF-16 (109 INFs scanned,
`logs/phase-auds-inf.log`).

### \_SB.ARPC — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (ARPC)` surya:39210-39220: _DEP {MMU0,GLNK,SCM0}, _HID QCOM1460, Alias PSUB _SUB; no _CRS, no _STA |
| Sister a52q | a52q:50244-50254: same shape, HID QCOM0860 (SM7125, not used) |
| DT (A71) | No AP node of its own (firmware channel). sm7150.dtsi:2401-2404 `apr { compatible "qcom,apr-v2"; qcom,glink-channels = "apr_audio_svc" }` under remoteproc_adsp sm7150.dtsi:2365-2366 (`qcom,sm7150-adsp-pas`); overlay r07:3865 `g_glink_audio_data` wdsp channel |
| INF | Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf:57,60 `%ADSPRPC.DeviceDesc% = ..., ACPI\QCOM1460` (both NT sections). No &SUBSYS_ line at all → plain-HID bind |
| merged3 | Absent. _DEP targets MMU0 (:300), GLNK (:1292), SCM0 (:122) all present |

Verdict ADD-FRAGMENT: INF present + DT firmware-channel trace +
sister pattern with resolvable _DEP. Fragment drops the sister
_SUB Alias (no SEC SUBSYS INF line; see _SUB note). BS overlap:
`extra-adspcdsp.dsl:43-48` emits an identical-shape ARPC (with
_SUB Alias) as ADSP/CDSP _DEP closure — merged4 keeps exactly one
(see integration order).

### \_SB.AUDS — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (AUDS)` surya:104-108: _HID QCOM14D2, _UID Zero; nothing else |
| Sister a52q | a52q:144-148: same, HID QCOM08D2 (not used) |
| DT (A71) | sm7150-samsung-a71.dts:2136 `a71_snd: sound`; :2071 `wcd937x_tx: codec@0,3`, :2088 `wcd937x_rx: codec@0,4`, :2099-2100 bolero `qcom,wcd9375-codec`; overlay r07:3604-3711 wcd937x slaves/codec. No MMIO window for AUDS exists in DT or sister (no _CRS to trace) |
| INF | Drivers/Audio/Orientation/AudioService7150.inf:36 `%DeviceDesc% = AudioService_Inst, ACPI\QCOM14D2`. No &SUBSYS_ line. Install is `Include=machine.inf, Needs=NO_DRV` + service `AudioService` (svchost `-k AudioServiceGroup`, AudioService.dll) — a SYSTEM-class service driver, not a codec driver |
| merged3 | Absent. No _DEP in sister → nothing to resolve |

Verdict ADD-FRAGMENT: header-only binding device for a present
INF and present codec hardware. See audio-path consequence: AUDS
is the AudioService endpoint only, not the WCD codec path.

### \_SB.QSM — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (QSM)` surya:29531-29558: _HID QCOM1420, Alias PSUB _SUB, _DEP {GLNK,IPC0,PILC,RPEN}, _CRS Memory32Fixed 0x97F00000/0x00600000, _STA 0x0F |
| Sister a52q | a52q:41034-41061: same shape, HID QCOM0820, _CRS base 0x9A800000 (SM7125 ADSP mem, not used) |
| DT (A71) | sm7150.dtsi:304-305 `adsp_mem: adsp@97f00000 { reg = <0 0x97f00000 0 0x2800000> }`; remoteproc_adsp sm7150.dtsi:2365 references it (:2368 memory-region). Sister window 0x97F00000+0x600000 ⊆ DT window (same base, smaller len) — subset, not equality |
| INF | Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf:47 (TI) and :65 (Device) `%SERVICEMANAGER.DeviceDesc% = ..., ACPI\QCOM1420`. No &SUBSYS_SEC07150 line for DEV_1420 (SEC lines in this INF are AMSS DEV_141E only, and in ext ADSP/CDSP INFs for DEV_141D/1423/14DC/14DF) → plain-HID bind |
| merged3 | Absent. _DEP targets GLNK (:1292), IPC0 (:1320), PILC (:1333), RPEN (:1282) all present |

Verdict ADD-FRAGMENT: direct qcsubsys HID match (not AMSS proxy —
AMSS is DEV_141E), DT-traced _CRS.

### \_SB.SEN2 — ADD-FRAGMENT (fragment _DEP trimmed, restore gated on BS)

| Evidence | Value |
|---|---|
| Sister surya | `Device (SEN2)` surya:42221-42232: _DEP {IPC0,ADSP,ARPC}, _HID QCOM149F, Alias PSUB _SUB, _CID QCOM146C; no _CRS, no _STA |
| Sister a52q | a52q:53034-53045: same, HID QCOM089F _CID QCOM086C (not used) |
| DT (A71) | Stock only: sm7150-sec-a71-eur-overlay-r07.dts:5698-5701 `ssc_core { status "okay"; compatible "ssc_core" }`. Absence facts: mainline sm7150.dtsi and sm7150-samsung-a71.dts have 0 hits for `ssc_core`/`slpi` (machine parse, `logs/phase-auds-dt.log`) — SM7150 SSC/sensors run on ADSP, not an SLPI remoteproc in these DTs |
| INF | Drivers/Sensors/SSC/qcSensors7150.inf:44 `%DevDesc% = Sensor_Inst, ACPI\QCOM146C` (Sensor class, qcSensors7150.dll + libadsprpc.dll). HID QCOM149F itself has no INF anywhere in the 109; binding is via _CID QCOM146C only. No &SUBSYS_ line |
| merged3 | Absent. _DEP: IPC0 present, ARPC supplied by this fragment, **ADSP absent** (BS lane owns it) |

Verdict ADD-FRAGMENT with a stated trim: verbatim sister _DEP
fails against merged3 alone (measured: iasl Error 6084
`Object does not exist (\_SB.ADSP)`, `logs/phase-auds-dt.log`
companion test in lane scratch). Fragment therefore carries
_DEP {IPC0, ARPC} (both resolvable merged3+fragment) and merged4
integration restores `\_SB.ADSP` once BS ADSP lands. This matches
the standing trimmed-_DEP precedent (AMSS in extra-wlan-bt,
GPU0/TZ9 downgrades). SEN2 semantics unchanged: SSC driver talks
FastRPC to ADSP (libadsprpc.dll in its INF), so a present _DEP on
ADSP is the correct end state; the trim only affects pre-BS
enumeration.

## _SUB decision (all four)

Sisters carry `Alias (\_SB.PSUB, _SUB)` on ARPC/QSM/SEN2 (AUDS has
none). The fragment omits it everywhere: none of the four binding
INFs contains an `&SUBSYS_SEC07150` (or any &SUBSYS_) Models line
for its HID/_CID, so Windows PnP never consults _SUB for these
devices; both bind by plain HID (SEN2 by _CID). Adding _SUB would
be inert but non-minimal, and would falsely imply a SEC07150
SUBSYS-gated INF path that does not exist. (Contrast PILC/AMSS in
merged3, whose INFs do carry SEC07150 lines.) Harness asserts zero
_SUB Aliases in the fragment. If a future Moorea INF refresh adds
SEC SUBSYS lines for 1460/14D2/1420/146C, re-add the Alias per
device at that point.

## Audio-path consequence

AUDS is **not** the WCD codec device and adding it alone yields no
audio output. Chain, by lane:

1. **AUDS (this lane)** — enumerates the devnode that
   AudioService7150.inf binds: a SYSTEM service (AudioService.dll
   under svchost AudioServiceGroup, NO_DRV install). Without the
   ACPI device the INF has nothing to bind to and the service
   never installs. It is an orientation/service companion
   (Drivers/Audio/Orientation), not a DSP or codec driver.
2. **ADSP PD + firmware load (BS lane)** — ADSP device
   (QCOM141D) + qcsubsys ext_adsp SEC07150 sections load
   qcadsp7150.mbn/.so via PILC; ARPC (this lane or BS closure
   copy) is in ADSP's sister _DEP, so exactly one ARPC must exist
   before ADSP can start.
3. **Codec/DDAI path (audio lane, neither BS nor BV)** — qcsubsys
   ADSP child PDOs (QCOM1410/1424/142C…) created by the ADSP
   driver, qcaudminiport/qcauddev INFs, and the WCD9375 codec
   hardware (DT: wcd937x_tx/rx, bolero codec, sound node — cited
   for AUDS above). No sister ACPI device exists for the WCD
   codec itself; DAI wiring is DT/firmware, not ACPI
   (DEVICE-GAP-AUDIT.md suspect-verification). This lane adds no
   codec ACPI device.

So WoA audio still needs BS ADSP + the separate audio-codec lane
after BV lands; BV only removes the AUDS/ARPC/QSM ACPI gaps and
the SEN2 sensor endpoint (SEN2 additionally needs BS ADSP at
runtime via its FastRPC link, restored _DEP at merged4).

## merged4 integration order

1. Base `acpi/merged3/a71-merged3.dsl`.
2. BS fragment `acpi/extra-adspcdsp.dsl` (ADSP+CDSP+ARPC closure)
   — or BV first; order between BS/BV only matters for the ARPC
   dedup in step 4.
3. BV fragment `acpi/extra-auds.dsl` (ARPC, AUDS, QSM, SEN2).
4. **ARPC dedup**: drop one ARPC block (keep the BS copy, which
   carries the sister _SUB Alias; BV copy has no _SUB — binding
   by plain QCOM1460 is identical either way). BV standalone
   against merged3 has no duplicate; BS+BV without dedup fails
   iasl 6074.
5. **SEN2 _DEP restore**: expand BV's trimmed
   {\_SB.IPC0,\_SB.ARPC} to sister {\_SB.IPC0,\_SB.ADSP,\_SB.ARPC}
   now that BS ADSP is in the merged namespace.
6. BU lane (IPA/GSI) independent; no interaction with these four.

If BS is rejected/absent at merge time, BV steps 3 stands alone
(ARPC becomes the sole copy) and step 5 stays trimmed until an
ADSP device exists by any lane.

## Harness

`scripts/test-auds-acpi.py` (stdlib): parses merged3 + fragment
(scope-aware), fixture sister sets, DT presence (machine parse
with file:line output), and the Moorea INF HID set (mode 1:
tmp/phase-auds/moorea clone UTF-16 decode if present; mode 2:
`out/driver-manifest.json`; mode 3: embedded fallback constants —
mode always printed). Positive mode asserts per fragment device:
HID == surya HID, _CID match, HID/_CID ∈ INF set, _DEP ⊆
merged3+fragment, QSM _CRS ⊆ DT adsp_mem window, others no _CRS;
temp merged3+fragment iasl 0 errors / 0 warnings / no 6074/6084.
Negative coverage (either mode): audit table covers all 4 names
with ADD-FRAGMENT verdicts. Seed: `--seed` rewrites a temp
fragment HID to invented QCOM9999 → FAIL exit 1 (normal mode
self-checks the detector in-memory). Logs:
`logs/phase-auds-harness.log`, `logs/phase-auds-seed.log`,
`logs/phase-auds-iasl.log`.

## Limitations

- ARPC DT trace is the firmware GLINK channel (apr_audio_svc),
  not an AP MMIO node — same standard DEVICE-GAP-AUDIT.md used
  for modem-service header devices.
- SEN2 DT trace is stock-overlay only; mainline DT absence is
  stated, not smoothed over. A71 EUR population is the r07
  overlay's claim.
- AUDS has no _CRS in sister or DT; "hardware present" rests on
  the sound/codec nodes + INF, not on a resource window.
- QSM _CRS is a subset of the DT adsp_mem window; whether
  qcsubsys wants the full 0x2800000 or the sister 0x600000 is
  unproven on device (sister value copied).
- _STA/conditional logic: sisters have none for these four
  except QSM _STA 0x0F (copied); SOID-gated sister _SUB methods
  are not reproduced (see _SUB decision).

## Files

- `acpi/extra-auds.dsl` — fragment (ARPC, AUDS, QSM, SEN2)
- `acpi/AUDS-AUDIT.md` — this file
- `scripts/test-auds-acpi.py` — harness
- `logs/phase-auds-*.log` — sister extract, INF scan, DT parse,
  harness PASS, seed FAIL, iasl
