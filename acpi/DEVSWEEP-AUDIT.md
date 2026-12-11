# DEVSWEEP audit — every merged8 device vs vendor/drivers (host-only static)

Lane DEVSWEEP. Sources (read-only): `acpi/merged8/a71-merged8.dsl`,
`vendor/drivers/**.inf` (110 INFs), `INVENTORY.md`, `acpi/PILWIN-AUDIT.md`,
`acpi/AUDWIN-AUDIT.md`, `acpi/TOUCHHUNT-AUDIT.md`, `acpi/SUBSYS-AUDIT.md`
(plain-binds rule), `scripts/validate.py:53-57` (drivers-present = INF
count >0 only, no Models check). No device ops, no git ops, no patches.
Scratch `tmp/phase-devsweep/` only, removed at lane end.
Harness: `scripts/test-devsweep.py`. Logs: `logs/phase-devsweep-*.log`.

## Verdicts (answers first)

1. **Merged8: 95 scopes** (88 `Device` + 7 `ThermalZone`), **89 HID-bearing
   scopes, 72 distinct `_HID`, 6 no-HID scopes, 58 `_SUB` scopes**
   (`\_SB.PSUB="SEC07150"` :35; 57 `Alias(\_SB.PSUB,_SUB)` + PEP0 `Method(_SUB)`).
2. **Vendor: 110 INFs on disk = 109 BSP + `fingertips556a/FingerTipS556A.inf`.**
   `ACPI\` Models tokens: 252 total / **158 distinct** (BSP109: 251 / 157;
   +`ACPI\STFT556A`). `SEC07150` tree-wide: **20 lines / 12 files**.
3. **Join (per scope, external tiercode precedence): bound-plain 69,
   bound-VEN-SEC 1, bound-CID 2, bound-REV 2, SUBSYS-gated-missing 0,
   unbound-no-INF (vendor) 12, external-known 3, no-HID 6. Total 95.**
   Bound incl. subtypes excl. external = **74 scopes** (69 plain in BSP109;
   TSC1 plain only via on-disk fingertips, counted external). Distinct-HID
   view: bound-plain 60, VEN-SEC 1, CID 2, REV 1, gated 0, unbound 5,
   external 3 (=72).
4. **SUBSYS-gated-missing = 0** under SUBSYS-AUDIT §2 rule (plain suffices
   iff same INF carries plain; gated = HID only in `&SUBSYS_<other>` form,
   no plain/VEN-SEC/CID/REV). Naive "_SUB and no VEN-SEC line" count is
   51 scopes — **not** gated, plain/compatible binds (see §3).
5. **PILWIN + AUDWIN primary bound sets agree live.** Disagreements are
   SEC-count details superseded by later patches now in vendor copy
   (mcfg SEC 0→1; audio ext SEC now 1/1; tree SEC 17/9→20/12). No primary
   bound/unbound verdict flips. §5.

## 1. Extraction method + merged8 inventory

Method (stdlib `re`, in harness): strip `//` comments respecting strings;
walk events in order (`Device|ThermalZone|Scope(name)`, `{`, `}`,
`_HID "..."`, `_CID ...`, `_HRV`, `_SUB` alias/method/name) with a
brace-depth block stack. `Scope(\_SB...)` sets child prefix; nested
`Device` inherits parent path (`\_SB.AMSS.QWLN`, `\_SB.URS0.USB0.RHUB.PRT1`);
one-line `CPU0-7` handled by in-line event order. `_HID/_CID/_SUB/_HRV`
bind to innermost device block, or to `Scope(\_SB.X)` target device for
augmentations (SDC2 `_CID PNP0D40` at :1740 via `Scope(\_SB.SDC2)`).

Counts: 95 scopes = 88 Device + 7 ThermalZone (TZ1/3/5/9/15/18/40);
89 HID-bearing; 72 distinct HID (duplicates: ACPI0007×8, QCOM1411×4,
QCOM1409/140F/1412/1418/140A/1493/149B×2); 6 no-HID (`UFS0.DEV0`,
`URS0.USB0`, `…RHUB`, `…PRT1`, `GPU0.MON0`, `AMSS.QWLN`).
`_CID` scopes 7 (`PEP0 PNP0D80`, `SPMI PNP0CA2`, `PMIC PNP0CA3`,
`URS0 PNP0CA1+QCOMFFE1`, `SEN2 QCOM146C`, `SDC2 PNP0D40`, `SSVC ACPIQCOM1491`).
`_SUB`=SEC07150 on 58 scopes (all except SCM0/SPMI/PRTC/AGR0/CPU0-7/AUDS/QSM/
SEN2/7×TZ/JPGE/DBUS/DPLB/MPTM/QCDB/QDCI/QDIG/MPCS/SSVC/no-HID scopes).

## 2. vendor/drivers INF Models census

Method: UTF-16 decode (BOM/NUL heuristic), `;` comments stripped, tokens
after first comma on `%desc% = Install, HWID,...` lines, `\`-tokens only.

| Census | INFs | `ACPI\` tokens | distinct `ACPI\` |
|---|---|---|---|
| BSP109 (excl. fingertips) | 109 | 251 | 157 |
| + `fingertips556a/FingerTipS556A.inf` | 110 | 252 | 158 (`+ACPI\STFT556A`) |

Shapes (110): plain `ACPI\<id>` 169 tokens/113 distinct; `ACPI\VEN_QCOM&…`
83/45 (incl. `&SUBSYS_` 74/37, `&REV_` 3 distinct, VEN-plain). VEN-SEC
distinct DEVs (7): 141D, 141E, 1423, 143A, 1471, 14DC, 14DF — all merged8
`_SUB` DEVs with SUBSYS families. SEC lines per file (nonzero, 12):
qcbtfmuart 1, qcdx 1, qcsubsys 2, qcwlan 2 (`QCMS\…142B` child, no merged8
scope), qcacsp 1, qcaudminiport_Extension 1, qcbtfmuart_ext 1,
qcpilEXT 1, qcsubsys_ext_adsp 3, _cdsp 3, _mpss 3, mcfg_subsys_ext 1.

External trio — separate column (premise check: **only 1 of 3 on disk
in vendor**):

| Scope | External INF (per audits) | Models | In vendor/drivers? |
|---|---|---|---|
| `\_SB.TSC1` STFT556A | `fingertips556a/FingerTipS556A.inf` (TOUCHHUNT #2) | `ACPI\STFT556A` plain | **yes — 110th INF** |
| `\_SB.SPK1` TAS256X | `tas256X_win/tas256X_win.inf` (AUDWIN/TASWIN) | `ACPI\TAS256X` | **no** (0 `TAS256` tokens in 110) |
| `\_SB.UFS0` QCOM24A5 | `uke_ufs.inf` (UKEPORT2/UKEWINBUILD) | `ACPI\QCOM24A5` (+VEN-SEC patched) | **no** (0 `24A5` tokens; patches only)` |

## 3. Join table (per scope)

Definitions: **bound-plain** = exact `ACPI\HID` in Models. **bound-VEN-SEC**
= only `ACPI\VEN_QCOM&DEV_xxxx&SUBSYS_SEC07150`. **bound-CID** = exact
`ACPI\_CID`. **bound-REV** = only `…&DEV_1409&REV_0001` (MMU `_HRV 0x0001`
:304/:405 generates it). **SUBSYS-gated-missing** = `_SUB` device present
only as `&SUBSYS_<other>` (no plain/VEN-SEC/CID/REV) — **0**. **unbound-no-INF**
= no vendor Models match in any form. **external-known** = trio above
(precedence over plain for TSC1). Binder = first INF basename(s).

| Scope | HID | CID | _SUB | Verdict | Binder INF |
|---|---|---|---|---|---|
| `\_SB.PEP0` | `QCOM1419` | PNP0D80 | yes | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.ABD` | `QCOM1427` | - | yes | bound-plain | qcabd.inf |
| `\_SB.SPMI` | `QCOM140C` | PNP0CA2 | no | bound-plain | qcspmi7150.inf |
| `\_SB.SCM0` | `QCOM140B` | - | no | bound-plain | qcscm7150.inf |
| `\_SB.PMIC` | `QCOM142E` | PNP0CA3 | yes | bound-plain | qcpmic7150.inf |
| `\_SB.PM01` | `QCOM1430` | - | yes | bound-plain | qcpmicgpio7150.inf |
| `\_SB.PMAP` | `QCOM142F` | - | yes | bound-plain | QcPmicApps7150.inf |
| `\_SB.PRTC` | `ACPI000E` | - | no | unbound-no-INF | - |
| `\_SB.GIO0` | `QCOM140D` | - | yes | bound-plain | qcgpio7150.inf |
| `\_SB.MMU0` | `QCOM1409` | - | yes | bound-REV | qcsmmu7150.inf |
| `\_SB.MMU1` | `QCOM1409` | - | yes | bound-REV | qcsmmu7150.inf |
| `\_SB.UFS0` | `QCOM24A5` | - | yes | external uke_ufs (not in vendor) | - |
| `\_SB.UFS0.DEV0` | `-` | - | no | no-HID scope | - |
| `\_SB.SDC2` | `QCOM2466` | PNP0D40 | yes | unbound-no-INF | - |
| `\_SB.UCS0` | `QCOM14A9` | - | yes | bound-plain | qcusbcucsi7150.inf |
| `\_SB.URS0` | `QCOM1497` | PNP0CA1,QCOMFFE1 | yes | bound-CID (QCOMFFE1) | qcursext.inf |
| `\_SB.URS0.USB0` | `-` | - | no | no-HID scope | - |
| `\_SB.URS0.USB0.RHUB` | `-` | - | no | no-HID scope | - |
| `\_SB.URS0.USB0.RHUB.PRT1` | `-` | - | no | no-HID scope | - |
| `\_SB.UARD` | `QCOM1418` | - | yes | bound-plain | qcuart7150.inf |
| `\_SB.SPI2` | `QCOM140F` | - | yes | bound-plain | qcspi7150.inf |
| `\_SB.I2C3` | `QCOM1411` | - | yes | bound-plain | qci2c7150.inf |
| `\_SB.SP07` | `QCOM140F` | - | yes | bound-plain | qcspi7150.inf |
| `\_SB.I2C1` | `QCOM1411` | - | yes | bound-plain | qci2c7150.inf |
| `\_SB.I2C8` | `QCOM1411` | - | yes | bound-plain | qci2c7150.inf |
| `\_SB.TSC1` | `STFT556A` | - | yes | external fingertips556a (on disk, 110th INF) | - |
| `\_SB.SPK1` | `TAS256X` | - | yes | external tas256X_win (not in vendor) | - |
| `\_SB.IC10` | `QCOM1411` | - | yes | bound-plain | qci2c7150.inf |
| `\_SB.IMM0` | `QCOM149B` | - | yes | bound-plain | qciommu7150.inf |
| `\_SB.IMM1` | `QCOM149B` | - | yes | bound-plain | qciommu7150.inf |
| `\_SB.GPU0` | `QCOM143A` | - | yes | bound-plain | qcdx7150.inf |
| `\_SB.GPU0.MON0` | `-` | - | no | no-HID scope | - |
| `\_SB.ADC1` | `QCOM1412` | - | yes | bound-plain | qcadc7150.inf |
| `\_SB.ADC2` | `QCOM1412` | - | yes | bound-plain | qcadc7150.inf |
| `\_SB.AGR0` | `ACPI000C` | - | no | unbound-no-INF | - |
| `\_SB.BTNS` | `ACPI0011` | - | yes | unbound-no-INF | - |
| `\_SB.CPU0` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.CPU1` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.CPU2` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.CPU3` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.CPU4` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.CPU5` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.CPU6` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.CPU7` | `ACPI0007` | - | no | unbound-no-INF | - |
| `\_SB.UAR4` | `QCOM1418` | - | yes | bound-plain | qcuart7150.inf |
| `\_SB.BTH0` | `QCOM1471` | - | yes | bound-VEN-SEC | qcbtfmuart7150.inf,qcbtfmuart_ext7150.inf |
| `\_SB.AMSS` | `QCOM141E` | - | yes | bound-plain | qcsubsys7150.inf |
| `\_SB.AMSS.QWLN` | `-` | - | no | no-HID scope | - |
| `\_SB.COEX` | `QCOM145F` | - | yes | bound-plain | QcLteCoexMgr7150.inf |
| `\_SB.RPEN` | `QCOM14E0` | - | yes | bound-plain | qcrpen7150.inf |
| `\_SB.GLNK` | `QCOM148D` | - | yes | bound-plain | qcglink7150.inf |
| `\_SB.IPC0` | `QCOM140E` | - | yes | bound-plain | qcipcrouter7150.inf |
| `\_SB.PILC` | `QCOM14DF` | - | yes | bound-plain | qcpil7150.inf |
| `\_SB.PDSR` | `QCOM14DC` | - | yes | bound-plain | qcpdsr.inf |
| `\_SB.TFTP` | `QCOM148B` | - | yes | bound-plain | QcTftpKmdf.inf |
| `\_SB.SSDD` | `QCOM1422` | - | yes | bound-plain | qcsubsys7150.inf |
| `\_SB.RFS0` | `QCOM1417` | - | yes | bound-plain | qcremotefs7150.inf ×3 copies |
| `\_SB.TZ1` | `QCOM145C` | - | no | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.TZ3` | `QCOM145D` | - | no | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.TZ5` | `QCOM149D` | - | no | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.TZ9` | `QCOM149E` | - | no | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.TZ15` | `QCOM1462` | - | no | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.TZ18` | `QCOM1465` | - | no | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.TZ40` | `QCOM144B` | - | no | bound-plain | qcpep.wd7150.inf,qcpep.wp7150.inf |
| `\_SB.ARPC` | `QCOM1460` | - | yes | bound-plain | qcadsprpc7150.inf |
| `\_SB.ADSP` | `QCOM141D` | - | yes | bound-plain | qcsubsys7150.inf |
| `\_SB.CDSP` | `QCOM1423` | - | yes | bound-plain | qcsubsys7150.inf |
| `\_SB.ARPD` | `QCOM148A` | - | yes | bound-plain | qcadsprpcd7150.inf |
| `\_SB.AUDS` | `QCOM14D2` | - | no | bound-plain | AudioService7150.inf |
| `\_SB.QSM` | `QCOM1420` | - | no | bound-plain | qcsubsys7150.inf |
| `\_SB.SEN2` | `QCOM149F` | QCOM146C | no | bound-CID (QCOM146C) | qcSensors7150.inf |
| `\_SB.GSI` | `QCOM1483` | - | yes | bound-plain | qcgsi7150.inf |
| `\_SB.TREE` | `QCOM1476` | - | yes | bound-plain | QcTrEE7150.inf |
| `\_SB.IPA` | `QCOM1470` | - | yes | bound-plain | qcipa7150.inf |
| `\_SB.BAM1` | `QCOM140A` | - | yes | bound-plain | qckmbam7150.inf |
| `\_SB.BAME` | `QCOM140A` | - | yes | bound-plain | qckmbam7150.inf |
| `\_SB.QGP0` | `QCOM1493` | - | yes | bound-plain | qcgpi7150.inf |
| `\_SB.QGP1` | `QCOM1493` | - | yes | bound-plain | qcgpi7150.inf |
| `\_SB.LLC` | `QCOM148C` | - | yes | bound-plain | qcsyscache7150.inf |
| `\_SB.RMNT` | `QCOM14A1` | - | yes | bound-plain | qcrmnetbridge7150.inf |
| `\_SB.MBRG` | `QCOM1407` | - | yes | bound-plain | qcmbrg7150.inf |
| `\_SB.RMAT` | `QCOM1408` | - | yes | bound-plain | qcremoteat7150.inf |
| `\_SB.CCID` | `QCOM14A7` | - | yes | bound-plain | qcccidbridge7150.inf |
| `\_SB.GPS` | `QCOM1472` | - | yes | bound-plain | qcgnss7150.inf |
| `\_SB.RVRM` | `QCOM14A8` | - | yes | bound-plain | qcrevrmnet7150.inf |
| `\_SB.CAMP` | `QCOM1435` | - | yes | bound-plain | qccamplatform7150.inf |
| `\_SB.JPGE` | `QCOM1436` | - | no | bound-plain | qccamjpege7150.inf,qccamjpege_ffu7150.inf |
| `\_SB.DBUS` | `QCOM14CF` | - | no | bound-plain | qcdatabus7150.inf |
| `\_SB.DPLB` | `QCOM1477` | - | no | bound-plain | qcdplbridge7150.inf |
| `\_SB.MPTM` | `QCOM14AF` | - | no | bound-plain | qcsubsys7150.inf |
| `\_SB.QCDB` | `QCOM1461` | - | no | bound-plain | QCDiagBridge.inf |
| `\_SB.QDCI` | `QCOM1413` | - | no | bound-plain | qcdiagcsi7150.inf |
| `\_SB.QDIG` | `QCOM1414` | - | no | bound-plain | qcdiagrouter7150.inf |
| `\_SB.MPCS` | `QCOM14A4` | - | no | bound-plain | qccammipicsi7150.inf |
| `\_SB.SSVC` | `QCOM1491` | ACPIQCOM1491 | no | bound-plain | qcshutdownsvc.inf |

Subtype notes: BTH0 base+ext SEC=1/1 (qcbtfmuart7150.inf,
qcbtfmuart_ext7150.inf) — SUBSYS-only family, SEC present, bound.
MMU0/1: qcsmmu7150.inf SEC=0, REV-only bind via `_HRV`. SEN2 scope is
header-only (`_DEP/_HID/_CID`, DSL :2742-2747) — Models match via CID,
no `_CRS`. SDC2 CID `PNP0D40` has **0** vendor Models (inbox contract,
§4). Naive gated count: 51 `_SUB` scopes lack a VEN-SEC line for their
DEV, but 46 have a vendor plain/CID/REV bind (exceptions: SDC2/BTNS
no vendor Models at all; SPK1/UFS0/TSC1 external tier) — per
SUBSYS-AUDIT §2 plain binds `_SUB` devices, `_SUB` only
ranks/gates SUBSYS-only families. Calling those 51 gated would
contradict PILWIN/AUDWIN bound verdicts.

## 4. Gap table (unbound, grouped by subsystem)

Vendor-unbound (`unbound-no-INF`, 12 scopes / 5 distinct HID):

| Subsystem | Scopes | HID / CID | Note |
|---|---|---|---|
| CPU / processor | `CPU0`-`CPU7` (8) | `ACPI0007` | no vendor INF (standard ACPI processor ID; inbox class) |
| RTC / time | `PRTC` (1) | `ACPI000E` | no vendor INF |
| Generic ACPI misc/buttons | `AGR0`, `BTNS` (2) | `ACPI000C`, `ACPI0011` | no vendor INF; BTNS `_SUB` inert (no plain either) |
| Storage microSD | `SDC2` (1) | `QCOM2466` / CID `PNP0D40` | no vendor INF; DSL :1708-1735 doc-proven **inbox** SD `_CID` (Microsoft SDA contract), untested on MSM SDCC |

External-known, not in vendor tree (gap vs vendor, counted §3 external):

| Subsystem | Scope | HID | External binder |
|---|---|---|---|
| Audio speaker amp | `SPK1` | `TAS256X` | `tas256X_win.inf` (not staged in vendor) |
| Storage UFS | `UFS0` | `QCOM24A5` | `uke_ufs.inf` (patches only, not staged in vendor) |

Not gaps: 6 no-HID scopes are child/holder nodes (`DEV0` UFS child,
USB hub/port hierarchy, `MON0` GPU child, `QWLN` WLAN holder — PILWIN:
driver-created `QCMS\…142B` child binds via qcwlan SEC×2). TSC1 is not
a gap in the 110 tree (fingertips on disk), only vs BSP109.
Inventory-only, no merged8 scope (not counted): NFC child + fingerprint
child (DSL comments :681/:702 — I2C3/SP07 controllers bound, child
devices deliberately absent), camera sensor chips (only CAMP/MPCS/JPGE
platform scopes exist, all bound-plain). INVENTORY.md:92-109.

`scripts/validate.py` drivers-present (`:53-57`) checks only that
`vendor/drivers` holds >0 INFs — it cannot see any gap above.

## 5. Cross-check PILWIN / AUDWIN

**Agree (primary bound sets, live):**

- PILWIN core 8 (PILC/AMSS/ADSP/CDSP/PDSR/TFTP/SSDD/RFS0) + adjacent 6
  (SCM0/QSM/ARPC/ARPD/IPA/GPS): all **bound-plain** live (§3). QWLN
  no-HID, VENUS/MODEM/SLPI/GFXSUC/MBA absent scopes: agree.
  PILWIN SEC counts qcpilEXT 1 / ext_mpss 3 / ext_adsp 3 / ext_cdsp 3 /
  qcsubsys 2: **agree live**.
- AUDWIN audio 6 (AUDS/ARPD/ARPC/ADSP/QSM/PILC bound-plain) + SPK1
  external gap: **agree live**. AUDWIN 110-INF census (109+fingertips):
  agree. TAS256 0-in-vendor: agree.

**Disagree / superseded details (no primary verdict flip):**

1. PILWIN §3/§5: `mcfg_subsys_ext7150.inf` SEC=0 — **live SEC=1**
   (`patches/mcfg-subsys-fix.patch` now applied in vendor copy; AMSS
   NON_QSIP ext section gained `&SUBSYS_SEC07150`). AMSS still
   bound-plain via qcsubsys; PILWIN bound verdict stands.
2. AUDWIN §3: `qcacsp7150` (1424 PDO) + `qcaudminiport_Extension7150`
   (142C PDO) SEC **needed** — **live SEC=1/1** (`patches/audio-subsys-fix.patch`
   now in vendor). AUDWIN merged8 verdicts unchanged (1424/142C are
   driver PDOs, not merged8 scopes).
3. AUDWIN §3 tree-wide SEC "17 lines / 9 files" — **live 20 / 12**
   (+mcfg 1, +audio ext 2, +files BT×2/DXKM counted in later stack).
   Consequence: PILWIN residual "mcfg unpatched" note is stale.

No other disagreements. Report only — no patches this lane.

## 6. Harness

`python3 scripts/test-devsweep.py` (stdlib): live re-extraction —
95 scopes / 89 HID / 72 distinct / 58 `_SUB` / SDC2 Scope-CID / MMU
`_HRV`; vendor 110 INF (109 BSP), 252 ACPI tokens / 158 distinct,
TAS256+24A5+2466 absences; join counts bound-plain 69 / VEN-SEC 1 /
CID 2 / REV 2 / gated 0 / unbound 12 / external 3 / no-HID 6; subtype
binders + SEC counts (20/12, mcfg 1, audio ext 1/1); PILWIN-14 +
AUDWIN-6 agree asserts; audit tokens. Seed: `STFT556A→STFT9999` in tmp
DSL copy under `tmp/phase-devsweep/seed/` → TSC1 checks FAIL
(normal run asserts this; `--seed-only` exits 1, expected). Scratch
self-removed. Logs: `logs/phase-devsweep-harness.log`,
`phase-devsweep-seed.log`, `phase-devsweep-harness-postcleanup.log`,
`phase-devsweep-seed-postcleanup.log`, `phase-devsweep-census.log`,
`phase-devsweep-final-check.log`.
