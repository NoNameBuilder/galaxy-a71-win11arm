# ADSP/CDSP subsystem-load binding audit — positive fragment (phase-adsp)

Lane BS (host-only, no device). Scratch `tmp/phase-adsp/` only,
cleaned at lane end. Deliverables: `acpi/extra-adspcdsp.dsl`
(POSITIVE, sha256 `bfb2d580…`), `scripts/test-adspcdsp.py`,
this audit, `logs/phase-adsp-{extract,harness,seed,iasl}.log`.
No existing DSL edited.

**Verdict: fragment is POSITIVE.** The ext INFs bind through
three different ACPI devices, and only two of them exist on A71:

- `PIL_Device_Ext` sections (`DEV_14DF`) bind via **PILC**
  (`QCOM14DF`, merged2, `_SUB=SEC07150`) — already works.
- `PDSR_Device_JSN_EXT` sections (`DEV_14DC`) bind via **PDSR**
  (`QCOM14DC`, merged2) — already works.
- Own-device sections (`DEV_141D` / `DEV_1423`) have **no A71
  device at all**: no AMSS proxy, no SAM0/PROXY device exists in
  any A71 DSL, and AMSS (`QCOM141E`) cannot match `DEV_141D`/
  `DEV_1423` by exact HID logic. These sections are therefore
  inert today, and they carry the load-bearing payload (DSP
  firmware `.mbn`/`.so` copy, `AdspImagePath`/`CdspImagePath`,
  hash mappings). The fragment adds `ADSP`/`CDSP` (+ traced
  `ARPC` `_DEP` closure) with sister-verbatim `_HID`/`_DEP`/
  `_STA`/`_CRS`, DT-traced to A71. Temp merged2+fragment:
  iasl **0 errors** (12842-byte AML, 73 remarks), duplicates 0.
  Harness `scripts/test-adspcdsp.py` → **PASS** exit 0, 61
  checks (`logs/phase-adsp-harness.log`); `--seed-invented-hid`
  → **FAIL** exit 1, 5 checks (`logs/phase-adsp-seed.log`).

## Snapshot note (BF lane)

`acpi/DEVICE-GAP-AUDIT.md` was **absent at lane start** and
landed mid-lane (BF). Its classification — `\_SB.ADSP`,
`\_SB.CDSP`, `\_SB.ARPC` = `A71-PRESENT-MISSING-ACPI` (rank 1/7/5
audio/compute), nested ADCM tree `DEFERRED-BY-DESIGN` — is
adopted here without duplication. This lane goes deeper on
subsystem-load binding only (which INF sections bind via which
device, and what the own-device sections actually do), which
the gap audit does not cover. BF's "firmware load already runs
through PILC" (DEVICE-GAP-AUDIT:44) is precise for the PIL
*parameter* registration; subsystem *start* (below) still
requires the ADSP device.

## Evidence 1 — Moorea BSP INFs @3a2f39b (decoded)

Clone `tmp/phase-adsp/moorea` @`3a2f39bc…`, 109 INFs scanned.
`DEV_141D/1423/14DC/14DF` occur in exactly 7 INFs. Extension
matching rule (PILC-AUDIT): an ext section applies only when
the ACPI device's generated hardware ID
(`ACPI\VEN_QCOM&DEV_xxxx&SUBSYS_<\_SUB value>`) equals a Models
line. Source Models (`&SUBSYS_IDP07150` shown; IDPA/QRD/QRDA
twins omitted) and the SEC07150 lines added by
`patches/moorea-pil-ext-subsys.patch` (staged; manifest
`hid_models` confirms):

| INF | DEV→install section (source) | SEC07150 after patch | What the section does |
|---|---|---|---|
| `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf:132-143` | `141D→SUBSYS_Device_ADSP_ext`, `14DF→PIL_Device_Ext`, `14DC→PDSR_Device_JSN_EXT` (×4 SUBSYS each) | +3 (141D/14DF/14DC) | ADSP_ext: CopyFiles `qcadsp7150.mbn` + ~40 `.so`, `AdspImagePath=%13%\qcadsp7150.mbn` (:157), `HashMapping_ADSP` (:150,:281). PIL_Ext: `SubsystemLoad\ADSP` alignment `0x100000` (:173), reservation `0x1E00000→0x2800000` patched (:177). PDSR_JSN: `PDToSubsysDeviceMapping\audio\|sensor → \Device\SUBSYS_ADSP` (:186-187) + JSON copy |
| `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf:103-114` | `1423→SUBSYS_Device_CDSP_ext`, `14DF→PIL_Device_Ext`, `14DC→PDSR_Device_JSN_EXT` (×4 each) | +3 (1423/14DF/14DC) | CDSP_ext: CopyFiles `qccdsp7150.mbn`/`RCDS.bin` + `.so`, `CdspImagePath` (:129), `HashMapping_CDSP`. PIL_Ext: alignment/reservation `0x1E00000` (:149,:153, already DT size). **PDSR: Models lines exist but no `PDSR_Device_JSN_EXT` section in this INF — dead lines, harmless** |
| `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf:46,51,64,69` | plain `ACPI\QCOM141D→SUBSYS_TI_Device_ADSP`/`SUBSYS_Device_ADSP`, `ACPI\QCOM1423→SUBSYS_TI_Device`/`SUBSYS_Device`, `ACPI\QCOM1422→…SSDD`, `ACPI\QCOM141E→…AMSS` (+ SUBSYS lines for 141E only) | n/a (base, plain HID) | ADSP: `AddService qcsubsys`, `ADSP_PDInfo` (1 PD: `msm/adsp/audio_pd`, :302-305), `ADSP_Children` → QCOM1410×2 Slimbus + QCOM1424 Audio (:307-). CDSP: generic `SUBSYS_Device` section (no PDInfo/children) |
| `Drivers/SOC/HexagonLoader/qcpil7150.inf:44` | plain `ACPI\QCOM14DF` | none (base) | `AddService qcPILC` (:119); PGCM via pil-pgm patch |
| `Drivers/Subsystems/ProtectionDomainServiceRegistry/qcpdsr.inf:47` | plain `ACPI\QCOM14DC` | none (base) | `AddService qcpdsr` |

Exact-match consequences: (a) with no `QCOM141D`/`QCOM1423`
ACPI device, **neither** the base qcsubsys binding **nor** the
ext own-device sections can ever apply — there is no device
for PnP to match; (b) PILC/PDSR sections already match once
`_SUB=SEC07150` (merged2: PILC/PDSR both `Alias(\_SB.PSUB,_SUB)`,
SUBSYS-AUDIT OK-ALIAS-SEC) and the pil-ext patch supplies the
SEC lines. AMSS proxy hypothesis: **rejected** — grep
`SAM0|PROXY` over merged2/perfect3/merged3 = 0 devices, and
AMSS HID `QCOM141E` ≠ `141D`/`1423`. PILC hypothesis:
**partially true** — PILC binds only the `PIL_Device_Ext`
sections it is named for; it cannot apply `SUBSYS_Device_ADSP_ext`
(MBN copy + image path land on the ADSP device's HKR).
`QCOM04DF` (a52q SM7125 spelling) would not match any Moorea
7150 Models line.

## Evidence 2 — sisters surya/a52q @d95abf4

Surya (SM7150, verbatim in `logs/phase-adsp-extract.log`):
ADSP `:29221-29249` `_DEP{PILC,GLNK,IPC0,RPEN,SSDD,ARPC,PEP0}`,
`_HID QCOM141D`, `_STA 0x0F`, `_CRS` Interrupt Edge `0xC2`;
`_SUB` via `Scope(\_SB.ADSP)` Method returning `\_SB.PSUB`
(`:29667-29673`). CDSP `:29594-29624` identical `_DEP`,
`_HID QCOM1423`, `Alias(\_SB.PSUB,_SUB)`, `_STA 0x0F`, `_CRS`
Edge `0x262`. ARPC `:39210-39220` `_DEP{MMU0,GLNK,SCM0}`,
`_HID QCOM1460`, Alias `_SUB`, no `_CRS`. a52q (`:40724`,
`:41097`, `:50244`): identical `_DEP`/`_STA`/`_CRS` values,
SM7125 HIDs `QCOM081D/QCOM0823/QCOM0860` (**not** Moorea-binding;
conflict preserved, surya spelling kept). Nested ADSP children
SLM1/ADCM/AUDD/MBHC/QCRT (`surya:29251-29377`) are **not**
emitted — BF classed them `DEFERRED-BY-DESIGN`; qcsubsys
creates the real audio children (QCOM1410/1424) itself.

## Evidence 3 — A71 DT trace (sm7150.dtsi / a71.dts)

| Item | Sister value | A71 DT | Match |
|---|---|---|---|
| ADSP region | (none in ACPI; PIL registry) | `adsp@97f00000 <0 0x97f00000 0 0x2800000>` (`sm7150.dtsi:304-307`), patched ext reservation `0x2800000` == DT size | traced, not emitted in ACPI (sisters emit none) |
| CDSP region | (none in ACPI) | `cdsp@96100000 <…0x1e00000>` (`:371-374`), ext reservation already `0x1E00000` | traced, not emitted |
| ADSP _CRS IRQ | `0xC2` Edge | remoteproc_adsp `interrupts-extended <&intc GIC_SPI 162 EDGE_RISING>` named **wdog** (`:2367-2376`) → 162+32=194=`0xC2` | exact |
| CDSP _CRS IRQ | `0x262` Edge | remoteproc_cdsp `GIC_SPI 578` wdog (`:2513-2522`) → 578+32=610=`0x262` | exact |
| Enablement | — | `&remoteproc_adsp/cdsp/mpss { status="okay" }` (`sm7150-samsung-a71.dts:1998-2010`) | hardware present (BF: A71-PRESENT-MISSING-ACPI) |

No `Memory32Fixed` is emitted (sister pattern; the PAS regions
are PIL-registry/`memory-region` owned, and inventing ACPI
windows for them would diverge from both sisters).

## A71 coverage verdict per subsystem

| Subsystem | Baseline (merged2/perfect3) | With fragment |
|---|---|---|
| ADSP own (`DEV_141D`) | **INERT** — no device; base qcsubsys + ext firmware copy/image-path/hash-mapping unreachable. perfect3 same | **BINDS** — ADSP `QCOM141D`+`_SUB=SEC07150`, `_DEP` closure resolves, wdog IRQ traced |
| CDSP own (`DEV_1423`) | **INERT** — same | **BINDS** — CDSP `QCOM1423`+`_SUB`, same closure |
| PIL via ext (`DEV_14DF`) | BINDS in merged2 (PILC+SEC lines); inert in perfect3 (no PILC) | unchanged (PILC already present) |
| PDSR (`DEV_14DC`) | BINDS in merged2 (PDSR device+alias); inert in perfect3 | unchanged; ext_cdsp PDSR lines remain dead (no section in INF) |
| ARPC (`QCOM1460`, bonus) | absent — qcadsprpc7150.inf plain binding also inert | BINDS (closure device; also unblocks SEN2-class followers per BF rank 6) |

## Audio-path consequence

ADSP load is **required** for audio: without the ADSP ACPI
device, qcsubsys never binds, `\Device\SUBSYS_ADSP` is never
created, the audio PD (`msm/adsp/audio_pd`) never starts, and
the Slimbus/Audio children (QCOM1410/1424) + PDSR
`audio→SUBSYS_ADSP` mapping have no target — even though PIL
parameters register fine via PILC. With the fragment +
already-staged SEC INF lines, enumeration/binding is complete
end-to-end (modulo PIL/TZ load proof below). CDSP is
**compute-optional**: no proven Windows consumer (BF rank 7);
its device is emitted with the same traced shape so FastRPC
compute can bind later without another ACPI lane. Enumeration
≠ start: TZ-authenticated PIL loading, GLNK/IPC0/TFTP transport
and PD bring-up remain unproven on device (AMSS-AUDIT PIL/TZ
unknowns apply unchanged).

## Fragment (positive mode) + integration recipe for merged4

`acpi/extra-adspcdsp.dsl` = one `Scope(\_SB)` block, devices
in dependency-first order: **ARPC** (header only, sister
`_DEP{MMU0,GLNK,SCM0}`), then **ADSP**, **CDSP** (sister
`_DEP` 7-set, `_STA 0x0F`, single-Edge-IRQ `_CRS`, `Alias
(\_SB.PSUB,_SUB)` — the merged2 adaptation of surya's ADSP
Scope-Method default, same precedent as PILC/AMSS).

1. Build base = merged2 (or merged3 if it supersedes it; same
   53-device set). The fragment **requires** the merged2
   AMSS-deps closure (`PILC/GLNK/IPC0/RPEN/SSDD`); do not
   insert into bare perfect3.
2. Insert the fragment text before the `\_SB` close (merged2
   header convention: fragments go before the final
   `    }`/`}` pair), e.g. immediately after the
   `extra-amss-deps` Scope block.
3. INF side: nothing new — `moorea-pil-ext-subsys.patch` SEC
   lines are already in the staged set (manifest `hid_models`
   shows `DEV_141D/1423&SUBSYS_SEC07150`); confirm
   `scripts/stage-drivers.py` includes the pil-ext patch
   (PIL-EXT-AUDIT integration step 2).
4. Re-verify: `python3 scripts/test-adspcdsp.py` → PASS;
   `--seed-invented-hid` → FAIL. Also re-run
   `scripts/test-subsys-acpi.py` (ADSP/CDSP move from
   residual-absent to OK-ALIAS-SEC) and
   `scripts/test-pil-ext.py`.

## Residuals (not solved here)

1. **PIL/TZ load unproven** — binding complete ≠ DSP start;
   on-device load test still required before claiming audio/
   compute up.
2. **Nested audio tree** (SLM1/ADCM/AUDD/MBHC/QCRT, AUDS/QSM/
   SEN2/ARPD) — BF audio-lane follow-ups; deliberately not
   emitted (qcsubsys creates 1410/1424/142C children itself).
3. **ext_cdsp PDSR dead lines** — Models without install
   section in the BSP INF; harmless, flagged for BSP
   completeness only.
4. **CDSP base section is generic** (`SUBSYS_Device`, no
   PDInfo) unlike ADSP's dedicated section — BSP design, not
   an ACPI gap; noted so nobody expects a CDSP PD from
   enumeration alone.

## Harness

`scripts/test-adspcdsp.py` (stdlib): brace-aware merged2/
perfect3/fragment DSL parse (HID/_SUB-effective/_DEP/_CRS),
baseline gap asserts (141D/1423 absent, PILC/PDSR bound,
SAM0/PROXY negative, AMSS=141E), INF Models decode in
**live-moorea mode** when a clone exists under
`tmp/phase-adsp/moorea` else **fixture mode** (embedded
constants, cross-checked vs pil-ext patch + manifest in both
modes; mode printed), DT reserved-memory + wdog-SPI trace,
sister-guard when the Silicium clone is present, temp
merged2+fragment iasl compile (inserted before `\_SB` close),
duplicate-name and `_DEP`-resolution asserts, per-INF bind
asserts. Logs: `logs/phase-adsp-harness.log` (PASS, 61
checks), `logs/phase-adsp-seed.log` (FAIL exit 1: invented
`QCOM1FFF/QCOM1FFE` → fragment-HID + sister-HID + both
own-device bind asserts fail), `logs/phase-adsp-iasl.log`
(0 Errors, 12842-byte AML), `logs/phase-adsp-extract.log`.
Scratch `tmp/phase-adsp/` removed at lane end; post-cleanup
reruns use fixture mode and still pass.
