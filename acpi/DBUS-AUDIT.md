# A71 DBUS/DPLB/MPTM/QCDB/QDCI/QDIG/MPCS audit (phase-dbus, lane BZ)

Host-only audit. No existing DSL edited; only the new fragment
proposal `acpi/extra-dbus.dsl`. Sister DSDTs cloned to scratch
`tmp/phase-dbus/Silicium-ACPI` @ `d95abf48088db3ee186d9c218d924fdfecd0673d`
and Moorea BSP to `tmp/phase-dbus/moorea`
@ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (109 INFs decoded;
logs `logs/phase-dbus-clone.log`, `logs/phase-dbus-sister.log`,
`logs/phase-dbus-infs.log`, `logs/phase-dbus-dt.log`,
`logs/phase-dbus-merged3.log`; scratch clones removed at lane end).
Harness: `scripts/test-dbus-acpi.py` (stdlib; PASS/FAIL + exit code;
`--seed`/`--seed-invented-hid` = invented-HID negative run).
Classification source: `acpi/DEVICE-GAP-AUDIT.md` rows for the seven
names (all `A71-PRESENT-MISSING-ACPI` there).

Scope: only DBUS, DPLB, MPTM, QCDB, QDCI, QDIG, MPCS. CAMP (MPCS
_DEP target), SSVC (QDIG consumer), and all other device-gap
clusters belong to other lanes and are mentioned only as
interaction notes.

## Verdict summary

| Path | Verdict | HID (fragment) | Moorea INF | In `extra-dbus.dsl`? |
|---|---|---|---|---|
| \_SB.DBUS | ADD-FRAGMENT | QCOM14CF | qcdatabus7150.inf plain `ACPI\QCOM14CF`; child `DBUS\QCOM14D0` in qclinklocal.wp7150.inf | yes, CHLD + _STA 0x0B |
| \_SB.DPLB | ADD-FRAGMENT | QCOM1477 | qcdplbridge7150.inf plain `ACPI\QCOM1477` | yes |
| \_SB.MPTM | ADD-FRAGMENT | QCOM14AF | qcsubsys7150.inf plain `ACPI\QCOM14AF` (TI + plain sections) | yes, _DEP {AMSS} |
| \_SB.QCDB | ADD-FRAGMENT | QCOM1461 | QCDiagBridge.inf plain `ACPI\QCOM1461` | yes |
| \_SB.QDCI | ADD-FRAGMENT | QCOM1413 | qcdiagcsi7150.inf plain `ACPI\QCOM1413` | yes, _DEP {GLNK} |
| \_SB.QDIG | ADD-FRAGMENT | QCOM1414 | qcdiagrouter7150.inf plain `ACPI\QCOM1414` | yes, _DEP {GLNK} |
| \_SB.MPCS | ADD-FRAGMENT | QCOM14A4 _UID 0x18 | qccammipicsi7150.inf plain `ACPI\QCOM14A4` | yes, _CRS DT-exact, _DEP trimmed (below) |

No device is PROXY-COVERED, STUB-SISTER-ONLY, NO-DRIVER, or
DT-ABSENT. Proxy disproof for all seven: merged3 `\_SB.AMSS`
(`acpi/merged3/a71-merged3.dsl:1182`, HID `QCOM141E` at :1184)
matches none of the seven HIDs, and merged3 has no `\_SB.SAM0`
or `\_SB.PROXY` device (harness asserts both). MPTM is a separate
plain-HID section of qcsubsys7150.inf, not an AMSS child PDO;
DBUS's QCOM14D0 is a child PDO the DBUS driver creates *from* the
DBUS device (via CHLD), not a proxy covering DBUS itself.

Interaction with the ADSP/CDSP lane (checked, per tasking):
none of the seven names appears as a `_DEP` target in
`acpi/extra-adspcdsp.dsl` or `acpi/ADSPCDSP-AUDIT.md` — ARPC
there deps {MMU0,GLNK,SCM0} and ADSP/CDSP dep
{PEP0,PILC,GLNK,IPC0,RPEN,SSDD,ARPC}. The two fragments neither
depend on nor duplicate each other; merged4 order between them
is free (only constraint is the usual one ARPC copy if the BV/BS
audio fragments also land). Conversely, QDIG (this lane) *is* a
sister `_DEP` target of SSVC (surya:41326, _DEP {IPC0,QDIG});
adding QDIG here makes SSVC's dep resolvable for its own lane.

## Per-device evidence

DT file tags: `sm7150.dtsi` / `sm7150-samsung-a71.dts` =
`a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/…`;
`sdmmagpie-camera.dtsi` / `sdmmagpie.dtsi` =
`a71-mainline/linux-android/arch/arm64/boot/dts/qcom/…` (stock
SM7150 DTs, used only where mainline has no node). INF lines are
Moorea @3a2f39b decoded UTF-16 (`logs/phase-dbus-infs.log`,
`logs/phase-dbus-inf-detail.log`).

Shared DT trace for the six modem/diag services (DBUS, DPLB,
MPTM, QCDB, QDCI, QDIG): there is **no per-service AP node** —
machine-checked 0 hits for `databus|diagbridge|dplbridge|csiphy`
in mainline `sm7150.dtsi` and `sm7150-samsung-a71.dts`
(harness asserts). The trace is the modem firmware channel they
run over: `sm7150.dtsi:2601` `remoteproc_mpss: remoteproc@4080000`
(`qcom,sm7150-mpss-pas` at :2602), its `glink-edge { label =
"modem" }` at :2630-2632, and A71 enablement `&remoteproc_mpss {
status = "okay" }` at `sm7150-samsung-a71.dts:2005`. This is the
same firmware-channel standard DEVICE-GAP-AUDIT.md applied to
modem-service rows and the AUDS lane applied to ARPC
(`apr_audio_svc`); it is stated here, not smoothed over: these
six devices have no MMIO/IRQ window to trace because their
transport is GLINK/IPCRTR to MPSS firmware (stock
`sdmmagpie.dtsi:1733` `glink_modem`, channels incl. `IPCRTR` at
:1744), and their drivers are the BSP services named below.
Names that look similar in DT but are *not* these devices
(`qdss`/`coresight` nodes = QDSS debug device, deferred
elsewhere; `mpm2-sleep-counter` in `sdmmagpie.dtsi:1078` = MPM
sleep, not MPTM) were checked and do not count as traces.

### \_SB.DBUS — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (DBUS)` surya:43666-43688: _HID QCOM14CF, Alias PSUB _SUB, `CHLD` returning `{{"DBUS\QCOM14D0", Zero, 0x09, One}}`, `_STA 0x0B`; no _DEP, no _CRS |
| Sister a52q | a52q:54561-: same shape, HID QCOM08CF, child `DBUS\QCOM08D0` (SM7125, not used) |
| DT (A71) | Firmware channel: sm7150.dtsi:2601/2630-2632 (above); no AP node of its own |
| INF | Drivers/Cellular/DataBus/qcdatabus7150.inf:50 `Databus_Device, ACPI\QCOM14CF`, service qcdatabus7150.sys (:60-68). Child: Drivers/Cellular/LinkLocal/qclinklocal.wp7150.inf:44 `wwan.ndi, DBUS\QCOM14D0`, service qclinklocal7150.sys |
| merged3 | Absent; no _DEP to resolve |

Semantics evidenced: DBUS is the DataBus binding device; the
LinkLocal/WWAN child PDO (QCOM14D0) exists only because the
databus driver creates it from the sister `CHLD` package — the
fragment therefore copies `CHLD` verbatim (surya spelling), not
just the header. Consequence of absence: neither qcdatabus nor
the LinkLocal child can ever bind; of addition: both enumerate
(modulo GLINK/MPSS transport already in merged3 via AMSS/GLNK).

### \_SB.DPLB — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (DPLB)` surya:41274-41278: _HID QCOM1477, Alias PSUB _SUB; nothing else |
| Sister a52q | a52q:52115-: same, HID QCOM0877 (not used) |
| DT (A71) | Firmware channel (above); 0 `dpl` AP-node hits in mainline DTs |
| INF | Drivers/Cellular/DPL/qcdplbridge7150.inf:37 `ACPI\QCOM1477`, "Qualcomm(R) Data DPL Bridge Device", service qcdplbridge7150.sys (:49-57) |
| merged3 | Absent; no _DEP to resolve |

Consequence: header-only diag/logging bridge. Absent today the
DPL bridge INF binds nothing; adding it is inert-cheap (no
resources claimed) and debug-path only — no boot or data-path
impact either way (DEVICE-GAP rank 12, debug-only).

### \_SB.MPTM — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (MPTM)` surya:29572-29580: _HID QCOM14AF, Alias PSUB _SUB, _DEP {AMSS} |
| Sister a52q | a52q:41075-: same shape, HID QCOM08AF (not used) |
| DT (A71) | Firmware channel (above), corroborated by modem thermal zone `mdm-dsp-thermal` at sm7150-samsung-a71.dts:563 (`thermal-sensors = <&tsens1 7>`). Not the `mpm2-sleep-counter` node (unrelated) |
| INF | Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf:61 (TI) and :79 (plain) `SUBSYS_*_AMSS_MPTM, ACPI\QCOM14AF`; string "Qualcomm(R) Modem Limiting Thermal Device" (:489); install sections :156-176 run the qcsubsys service |
| merged3 | Absent. _DEP target AMSS present (merged3:1182) |

Consequence: MPTM is the modem-processor limiting-thermal
device (MPSS firmware service, _DEP AMSS only). Without it the
qcsubsys MPTM sections are inert; AP-side thermal zones
(PEP0/TSENS) are unaffected — modem-side limiting is the part
that stays unavailable until this lands (and MPSS loads).

### \_SB.QCDB — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (QCDB)` surya:41250-41254: _HID QCOM1461, Alias PSUB _SUB; nothing else |
| Sister a52q | a52q:52091-: same shape, HID QCOM0461 (SM7125-family spelling, not used; matches no Moorea INF) |
| DT (A71) | Firmware channel (above). The stock `diag_dload` imem node (sdmmagpie.dtsi:1060) is crash-download diag, not this bridge, and is not claimed as its trace |
| INF | Drivers/Cellular/DiagBridge/QCDiagBridge.inf:36 `ACPI\QCOM1461`, "Qualcomm(R) Diag Bridge Device", service QCDiagBridge.sys (:57-64) |
| merged3 | Absent; no _DEP to resolve |

Consequence: diag bridge only. Inert today; adding the header
lets QCDiagBridge bind for diag tooling (debug last per
DEVICE-GAP rank 12). No functional path depends on it.

### \_SB.QDCI — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (QDCI)` surya:43698-43706: _DEP {GLNK}, _HID QCOM1413, Alias PSUB _SUB |
| Sister a52q | a52q:54593-: same shape, HID QCOM0813 (not used) |
| DT (A71) | Firmware channel (above); _DEP transport is the modem glink-edge |
| INF | Drivers/Cellular/DiagCSI/qcdiagcsi7150.inf:37 `ACPI\QCOM1413`, "Qualcomm(R) Diagnostic Consumer Interface Device", service QCDIAGCSI7150.sys (:52-67) |
| merged3 | Absent. _DEP target GLNK present (merged3:1292) |

Consequence: diag consumer interface. Inert today; addition
binds qcdiagcsi7150 behind GLNK. Debug-path only.

### \_SB.QDIG — ADD-FRAGMENT

| Evidence | Value |
|---|---|
| Sister surya | `Device (QDIG)` surya:39362-39370: _DEP {GLNK}, _HID QCOM1414, Alias PSUB _SUB |
| Sister a52q | a52q:50396-: same shape, HID QCOM0814 (not used) |
| DT (A71) | Firmware channel (above); diag routing runs over GLINK to MPSS |
| INF | Drivers/Cellular/DiagRouter/qcdiagrouter7150.inf:40 `ACPI\QCOM1414`, "Qualcomm(R) System Manager DiagRouter Device", service QCDIAGROUTER7150.sys (:60-83) |
| merged3 | Absent. _DEP target GLNK present (merged3:1292) |

Consequence: diag router. Inert today; addition binds
qcdiagrouter7150 and — noted for its owner lane — satisfies the
sister `_DEP {IPC0,QDIG}` of SSVC should that lane add SSVC.
Debug-path only.

### \_SB.MPCS — ADD-FRAGMENT (fragment _DEP trimmed, restore gated on camera lane)

| Evidence | Value |
|---|---|
| Sister surya | `Device (MPCS)` surya:41733-41780: _DEP {CAMP}, _HID QCOM14A4, _UID 0x18, _CRS 4× Memory32Fixed 0xACE0000/0x2000 stride 0x2000 + IRQs 0x1FD/0x1FE/0x1FF/0x27F (all Edge) |
| Sister a52q | a52q:52536-: same shape but SM7125 _CRS (0xAC65000 windows len 0x1000 + 0xACE0000 len 0x200) and IRQ 0x1ED last (not used) |
| DT (A71) | Stock exact: sdmmagpie-camera.dtsi `cam_csiphy0` :19 reg `<0x0ace0000 0x2000>` :22 IRQ 477 :25; `csiphy1` :49 reg 0xACE2000 :52 IRQ 478 :55; `csiphy2` :82 reg 0xACE4000 :85 IRQ 479 :88; `csiphy3` :114 reg 0xACE6000 :117 IRQ 607 :120. ACPI IRQs = SPI+32 = 0x1FD/0x1FE/0x1FF/0x27F — surya _CRS verbatim. Mainline DTs have no csiphy nodes (0 hits, asserted) |
| INF | Drivers/Camera/MIPICSI/qccammipicsi7150.inf:42 `ACPI\QCOM14A4`, "Qualcomm(R) Spectra(TM) 300 ISP Camera MipiCsi Device", service qccammipicsi7150.sys (:63-71) |
| merged3 | Absent. **_DEP target CAMP absent** (and CAMP is `_STA Zero` in surya itself, surya:41431-41434) |

Verdict ADD-FRAGMENT with a stated trim: verbatim sister
_DEP {CAMP} cannot resolve against merged3 (CAMP belongs to
the camera lane, out of this scope) — copying it would leave
MPCS dangling/never-started. The fragment therefore emits
MPCS with **no _DEP** and exact DT _CRS; merged4 must restore
`Name (_DEP, Package (0x01) { \_SB.CAMP })` only when the
camera lane lands an *enabled* CAMP (SEN2-style trimmed-_DEP
precedent). One caveat kept visible: DT interrupt cells carry
type `0` (unspecified), whereas both sisters declare Edge —
Edge is copied from the sisters, the only polarity evidence
available; the windows/IRQs themselves are DT-exact. The CSID0
node (sdmmagpie-camera.dtsi:554) is deliberately *not* added to
_CRS: neither sister includes it and no evidence says the
MIPICSI driver wants it in ACPI resources.

Consequence: without MPCS the MIPI-CSI receiver driver binds
nothing and no camera sensor PHY/CSI path can start; with it,
qccammipicsi7150 enumerates its four csiphy windows. Actual
capture still needs the camera lane (enabled CAMP, sensors,
VFE0) — no Windows camera consumer is proven yet
(DEVICE-GAP-AUDIT.md rank 10); this lane removes only the MPCS
ACPI gap.

## _SUB decision (all seven)

Sisters carry `Alias (\_SB.PSUB, _SUB)` on all seven. The
fragment omits it everywhere: none of the seven binding INFs
contains any `&SUBSYS_` Models line for its DEV code (109-INF
scan, `logs/phase-dbus-infs.log`; manifest `subsys_lines`
likewise empty for all seven), so Windows PnP binds them by
plain HID and never consults _SUB. (Contrast AMSS/PILC in
merged3, whose INFs do carry SEC07150 lines.) Harness asserts
zero _SUB Aliases in the fragment and zero SEC/SUBSYS hits for
the seven codes. Re-add the Alias per device only if a future
Moorea refresh adds SUBSYS lines for it.

## merged4 integration

1. Base `acpi/merged3/a71-merged3.dsl` (53 devices; fragment
   premise is merged3 — same absence set in merged2).
2. Insert `acpi/extra-dbus.dsl` text before the `\_SB` close
   (merged3 tail convention: before the final `    }`/`}` pair,
   cf. harness insert point). No dedup needed against merged3.
3. Interaction with the ADSP/CDSP fragment: none — disjoint
   device sets, no shared _DEP targets among the seven
   (verified above); order vs `extra-adspcdsp.dsl` is free.
4. MPCS restore (gated): when the camera lane adds an enabled
   CAMP, restore MPCS _DEP {\_SB.CAMP}. Until then the trimmed
   form is the correct merged4 shape.
5. Re-verify: `python3 scripts/test-dbus-acpi.py` → PASS;
   `--seed-invented-hid` → FAIL. All seven HIDs move from
   DEVICE-GAP residual-absent to present; SSVC's _DEP gains its
   QDIG target (SSVC itself stays its lane's decision).

## Harness

`scripts/test-dbus-acpi.py` (stdlib): scope-aware parse of
merged3 + fragment (HID/_UID/_DEP/_CRS mem+IRQ), fixture sister
sets (`acpi/devicegap-fixture.json`), machine DT parse
(mpss/glink-edge, A71 enablement, mdm-dsp-thermal, absence
facts, csiphy reg/IRQ derivation), and the Moorea INF HID set
in three stated modes — 1: tmp-clone UTF-16 decode of
`tmp/phase-dbus/moorea` (109 INFs) when present; 2:
`out/driver-manifest.json` `hid_codes`/`subsys_lines`;
3: embedded fallback constants — mode always printed.
Positive-mode asserts per device: HID == surya HID, HID ∈ INF
set, _DEP == expected (MPCS trimmed) and ⊆ merged3+fragment,
MPCS _CRS == DT-derived windows/IRQs (all Edge), others no
_CRS, DBUS CHLD/`_STA 0x0B`, zero _SUB Aliases; temp
merged3+fragment iasl 0 errors / 0 warnings / no 6074/6084,
duplicate paths 0. Negative coverage (either mode): audit
classification table covers all 7 names with ADD-FRAGMENT
verdicts, and merged3 premises (7 absent, AMSS=QCOM141E, GLNK
present, CAMP absent, no SAM0/PROXY). Seed: DBUS HID →
invented QCOM9999 in the temp fragment → FAIL exit 1 (normal
mode self-checks the detector in-memory). Logs:
`logs/phase-dbus-{clone,sister,infs,inf-detail,dt,merged3,
harness,seed,iasl}.log`. Post-cleanup reruns use INF mode 2
(manifest) and still pass.

## Limitations

- Six of seven DT traces are the shared modem firmware channel
  (remoteproc_mpss + modem glink-edge), not per-service AP
  nodes — by design of the hardware/firmware split, same
  standard as DEVICE-GAP modem rows and the ARPC lane. Per-
  service channel names inside MPSS are not in any DT searched
  and are not invented here.
- MPCS _CRS IRQ polarity (Edge) is sister-evidenced only; DT
  cells are type 0. Windows camera bring-up is unproven on
  device regardless (no consumer proven).
- DBUS `CHLD` child creation depends on the databus driver
  honouring the ACPI package at runtime; enumeration proof is
  host-side only (iasl), as for every fragment in this project.
- "_STA 0x0B" and header-only shapes are copied from sisters;
  no on-device start proof is claimed for any of the seven.

## Files

- `acpi/extra-dbus.dsl` — fragment (DBUS, DPLB, MPTM, QCDB, QDCI, QDIG, MPCS)
- `acpi/DBUS-AUDIT.md` — this file
- `scripts/test-dbus-acpi.py` — harness
- `logs/phase-dbus-*.log` — clone, sister extract, INF scans,
  DT parse, merged3 snapshot, harness PASS, seed FAIL, iasl
