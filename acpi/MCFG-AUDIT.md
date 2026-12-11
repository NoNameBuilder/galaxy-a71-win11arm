# MCFG audit — mcfg NON_QSIP SEC=0 residual trace (phase-mcfg)

Lane MCFG. Host-only static grep: populated `vendor/drivers/` (110
`*.inf`, read-only) + `acpi/merged8/a71-merged8.dsl` (read-only) +
audits (`acpi/PILWIN-AUDIT.md`, `acpi/SUBSYS-AUDIT.md`,
`INVENTORY.md:70-81`). No device ops, no git ops on project.
Scratch only `tmp/phase-mcfg/` (removed at lane end).
Harness: `scripts/test-mcfg.py`. Logs: `logs/phase-mcfg-*.log`.

## Verdicts (answers first)

1. **Residual located exactly once:** `Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf`
   is the only INF in `vendor/drivers` containing `NON_QSIP` (4 hits:
   2 Models lines :287-288 + 2 section heads :290/:293) and the only
   INF referencing `mcfg` payloads. `SEC07150=0` in that INF, in both
   the vendor snapshot and pristine BSP
   (`tmp/phase-drivers2/moorea-pristine`, identical sha256 prefix
   `dc1e8db01cffdc75`, 282432 bytes, 1538 lines).
2. **Consequence: extension never applies on A71; modem primary bind
   and MPSS PIL load unaffected.** AMSS binds plain via
   `qcsubsys7150.inf` `ACPI\QCOM141E` (SEC07150=0 not load-bearing
   for primary binding, SUBSYS-AUDIT §2), and `qcsubsys_ext_mpss7150.inf`
   already carries the `DEV_141E&SUBSYS_SEC07150` line (:47). The
   mcfg extension loses only its own payload: 240 MCFG files +
   `qdsp6m.qdb` copy/mapping. Not boot-critical (file-copy-only INF,
   0 `SubsystemLoad`/`ImagePath`/`AddService`). Runtime effect on
   cellular registration: **inference only** (see §3).
3. **Patch: POSITIVE — `patches/mcfg-subsys-fix.patch` created**
   (1 added line, stacked #6 after `audio-subsys-fix.patch` #5;
   apply-test rc0 on pristine snapshot, `logs/phase-mcfg-apply.log`).
   Proven-needed chain in §4.

## 1. Residual exact location

vendor INF verbatim (UTF-16 decoded):

```
287: %AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150
288: %AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRD07150
290: [SUBSYS_Device_AMSS_NON_QSIP_Ext.NT]
291: CopyFiles = QDBFiles, MCFG_Files
293: [SUBSYS_Device_AMSS_NON_QSIP_Ext.NT.HW]
```

INF header: `:6` `mcfg_subsys_ext.INX`; `:9` `INF file for installing
the MCFG MBNs`; `:15` `Class = Extension`; `:26` `MCFG_Files = 13, \MCFG`;
`:276` `ExcludeFromSelect = *`. Census: `[SourceDisksFiles]` 231
`mcfg_*` entries (241 total: + 9 `mbn_hw/mbn_sw.*` dig/txt +
`qdsp6m.qdb`); `[MCFG_Files]` 240
entries; `[QDBFiles]` 1 (`qdsp6m.qdb`); on-disk
`Extensions/Subsystems/ModemConfig/MCFG/` = 240 files. Negatives in
this INF: `SEC07150` 0, `SubsystemLoad` 0, `ImagePath` 0,
`BinaryPath` 0, `AddService`/`[Services` 0, `QMI` 0.

merged8 modem scope (DSL token counts `MODEM`/`MCFG`/`QMI` = 0/0/0):

```
:35   Name (PSUB, "SEC07150")
:1466 Device (AMSS)
:1468     Name (_HID, "QCOM141E")
:1469     Alias (\_SB.PSUB, _SUB)
```

PILWIN-AUDIT §5 (lines 236-238) recorded the same 2 Models lines and
SEC=0; this lane re-verified live. `INVENTORY.md` has no `mcfg` row
(0 hits); modem row :77-81 notes MSA/IPA regions and "Windows
cellular = unproven".

## 2. Meaning: mcfg, NON_QSIP, consumer

**Facts (local INF/code evidence only):**

- The INF installs MCFG `.mbn` payloads (`mcfg_hw.mbn.240`,
  `mcfg_sw.mbn.10`…`.239` pattern, plus `mbn_hw.*`/`mbn_sw.*` dig/txt
  files in the same 240-file dir) to `%13%\MCFG`, and registers TFTP
  local→remote path mappings (`[HashMapping_COMMON]` :563+, 242
  `Mappings\TFTP` lines; remote root
  `\rfs\msm\mpss\readonly\firmware\image\modem_pr\mcfg\configs\...`,
  `modem_pr\mcfg` ×480). `[SUBSYSReg_common]` :297-302 comment:
  "where subsys will look for local-remote path mappings".
- Consumer driver is **qcsubsys** (CombinedSubsystem): the extension
  attaches to the AMSS device qcsubsys binds (`qcsubsys7150.inf`
  `ACPI\QCOM141E` plain :60/:79 + `DEV_141E&SUBSYS_SEC07150`
  :56/:75; `HKR, AMSS, "QMIDeviceName"` :415). **No QMI/modem INF
  consumes mcfg directly**: vendor-wide `mcfg` token hits exist only
  in `mcfg_subsys_ext7150.inf` (binary `.sys` scan: `mcfg` substring
  hits in `qcipa7150.sys` are `OciMemCfg`, unrelated).
- `QSIP` elsewhere in vendor is a SUBSYS value (`&SUBSYS_QSIP7150`
  on audio extensions: `qcacsp7150.inf:62`, `qcaudminiport_Extension7150.inf:25`,
  `qcauddev_ext7150.inf:37`; QSIP7150×3 in SUBSYS-AUDIT §1 census).
  No `AMSS_QSIP` section/INF exists in vendor (0 hits).

**Inferences (marked, not proven locally):**

- "MCFG = modem configuration partition/files (carrier configs)":
  consistent with `mcfg_hw`/`mcfg_sw` payload names + `modem_pr\mcfg\configs`
  remote path, but **no local text expands the acronym** — INF says
  only "MCFG MBNs". Treat carrier-config reading as inference.
- "NON_QSIP = non-Qualcomm-SIP variant": section-name token only;
  local evidence shows `QSIP7150` is a platform SUBSYS value, so
  `NON_QSIP` plausibly names the non-QSIP install variant of the
  AMSS extension. The expansion "Qualcomm SIP" is **unproven** in-tree.
- MPSS firmware reads the mapped files over TFTP/RFS at modem start:
  inference from `Mappings\TFTP\Default\...` keys only.

## 3. SEC=0 consequence (SUBSYS-AUDIT rules)

Per SUBSYS-AUDIT §2: plain `ACPI\QCOMxxxx` binds an `_HID`+`_SUB`
device, **iff the same INF carries a same-DEV plain line**; where the
INF family is SUBSYS-only, follow the family pattern and add the
SEC07150 line (§4 table: Subsystems/HexagonLoader extensions —
"Needed if extensions staged"; `vendor/drivers` is the staged
whole-BSP tree per VENDORPOP-AUDIT).

Applied here:

- This INF is SUBSYS-only (2 Models, IDP/QRD only, no plain line,
  `ExcludeFromSelect=*`). AMSS on A71 generates
  `ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` (+ plain compatible ID).
  No Models line matches the SEC form ⇒ extension ranking/install
  never fires on A71. **Fact** (by SUBSYS §1b HWID-generation premise
  + §2 rule).
- Primary modem device: **unaffected**. `qcsubsys7150.inf` carries
  plain `ACPI\QCOM141E` (×2 sections) — fallback binds AMSS
  regardless of `_SUB` (PILWIN §3: "_SUB load-bearing only for
  extension ranking, never for primary binding").
- MPSS PIL load: **unaffected**. `qcsubsys_ext_mpss7150.inf:47`
  carries `DEV_141E&SUBSYS_SEC07150` (pil-pgm applied in vendor);
  its `SubsystemLoad\MODEM` values (:80-88) drive the load. mcfg INF
  has 0 such keys — it is a file-copy/mapping extension, not a loader.
- Boot: **no impact** (no service, no image path; AMSS `_DEP`
  untouched).
- Cellular function: **inference only** — missing MCFG payloads may
  leave MPSS on default/no carrier config; host-only static evidence
  cannot prove registration outcome (`INVENTORY.md:81` Windows
  cellular already unproven). Verdict: blocks mcfg-extension payload
  only; not boot-critical; modem-runtime effect unproven.

## 4. Patch (POSITIVE, #6 after audio #5)

Proven-needed chain: (a) AMSS exists with `_SUB`=SEC07150 (merged8
:1468-1469); (b) target INF is SUBSYS-only Extension for that same
DEV_141E (§3); (c) whole-BSP vendor tree is staged (VENDORPOP), so
"if extensions staged" holds; (d) sibling DEV_141E extensions/base
already got SEC lines (`moorea-amss-subsys.patch`,
`moorea-pil-pgm.patch` ext_mpss) — same shape, same insertion point
between IDP and QRD neighbours; (e) no other INF installs MCFG
payloads, so the gap is not covered elsewhere.

`patches/mcfg-subsys-fix.patch` (BSP-relative paths, CRLF like
sibling patches, 1 added line, 0 removed):

```diff
 [Standard.NTARM64]
 %AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150
+%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150
 %AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRD07150
```

Apply-test (`logs/phase-mcfg-apply.log`): snapshot-copied pristine
BSP INFs (`tmp/phase-drivers2/moorea-pristine`, mcfg + 2 audio targets)
decoded UTF-16→UTF-8 CRLF-kept into `tmp/phase-mcfg/stack/`, then
`git apply --whitespace=nowarn` in order
`audio-subsys-fix.patch` (#5) rc=0 → `mcfg-subsys-fix.patch` (#6)
rc=0 (`STACK_RC=0`); post-stack SEC counts: mcfg 1, each audio 1.
(Pristine UTF-16 files fail `git apply` on encoding only, per
SUBSYS-AUDIT §3 — staging decodes/re-encodes.) Catalog (.cat)
re-signing at staging is out of this lane's scope, same caveat class
as sibling SUBSYS patches.

## 5. Harness

`scripts/test-mcfg.py` (stdlib only): merged8 (PSUB, AMSS `_HID` +
`_SUB` alias, MODEM/MCFG/QMI=0); vendor live grep (verbatim Models,
SEC07150=0 residual, NON_QSIP=4, Extension/ExcludeFromSelect,
CopyFiles, DestinationDirs, SubsystemLoad/ImagePath=0, TFTP
`modem_pr\mcfg\configs`, 231+240 entries, 240 on-disk files,
vendor-wide NON_QSIP set == {mcfg INF}); fallback/precedent
(qcsubsys plain + SEC, ext_mpss SEC); patch shape (1 added SEC line,
single BSP target, 0 removals); audit tokens. Seed (`--seed-only`):
flips `NON_QSIP→NON_SEED` in a tmp copy under
`tmp/phase-mcfg/test-mcfg-seed/` → check must FAIL, exit 1
(`SEED-ONLY RESULT: FAIL (expected…)`); scratch removed on exit.
Logs: `logs/phase-mcfg-harness.log` (PASS rc0),
`logs/phase-mcfg-seed.log` (seed FAIL rc1, expected),
`logs/phase-mcfg-harness-postcleanup.log`,
`logs/phase-mcfg-seed-postcleanup.log`,
`logs/phase-mcfg-census.log`, `logs/phase-mcfg-counts.log`,
`logs/phase-mcfg-apply.log`.
