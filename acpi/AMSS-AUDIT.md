# AMSS dependency-chain audit — every node traced (phase-AMSS)

Lane: fix the AMSS `_DEP` chain trimmed in `acpi/extra-wlan-bt.dsl`
and the qcsubsys (QCOM141E) INF binding gap. Host-only evidence;
`acpi/a71.dsl` and `acpi/extra-wlan-bt.dsl` read-only (not edited).
Deliverables: `acpi/extra-amss-deps.dsl`,
`patches/moorea-amss-subsys.patch`, `scripts/test-amss-acpi.py`.

Compile proof: `scripts/test-amss-acpi.py` → temp merged DSDT
734 lines (`a71.dsl` + `extra-wlan-bt.dsl` + `extra-amss-deps.dsl`)
→ iasl **0 errors**, 1 pre-existing warning (SDC2 `_DIS`/`_SRS`,
phase-2), 29 remarks (27 phase-3b + 2 new GLNK `_CRS` style
remarks mirroring the existing pattern), **3938-byte AML**.
Logs: `logs/phase-amss-pyharness.log` (harness PASS/FAIL lines),
`logs/phase-amss-iasl.log` (raw iasl). Duplicate-device and
_DEP-existence checks are harness assertions (see below).

Sources (cloned shallow/sparse into `tmp/phase-amss/`, removed
after run; commits verified by `git rev-parse`):

| Abbrev | Source |
|---|---|
| surya | Silicium-ACPI@d95abf4 `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7125 board, SM7150-family PSUB `IDP07150`) |
| a52q | Silicium-ACPI@d95abf4 `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (SM7125, PSUB `IDP07180`) |
| mb | windows_silicon_qcom_moorea@3a2f39b (SM7150 QRD/IDP BSP; INFs UTF-16LE) |
| ml-dtsi / ml-a71 | local `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` / `sm7150-samsung-a71.dts` |
| and-dtsi / r07 | Lineage android_kernel_samsung_a71@1ba7a90 `arch/arm64/boot/dts/qcom/sdmmagpie.dtsi` / `arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` |

GIC convention: ACPI `Interrupt()` = GIC_SPI + 32 (phase-2 AUDIT.md).

## _DEP chain (text)

Sister AMSS `_DEP` (surya:29382-29389, a52q:40885-40892 identical
names): `{GLNK, PILC, RFS0, RPEN, SSDD}` — no PEP0. The phase-3b
fragment trimmed it to `{PEP0}` (extra-wlan-bt.dsl:82). Restoring
the chain adds the transitive closure of each entry:

```
AMSS (QCOM141E, extra-wlan-bt)          _DEP today: {PEP0}
  |- GLNK  (QCOM148D)  -> RPEN
  |- PILC  (QCOM14DF)  -> (leaf)
  |- RFS0  (QCOM1417)  -> IPC0 -> GLNK -> RPEN
  |- RPEN  (QCOM14E0)  -> (leaf)
  `- SSDD  (QCOM1422)  -> GLNK
                         PDSR -> {PEP0, GLNK, IPC0}
                         TFTP -> IPC0
QWLN (AMSS child)                       _DEP: {PEP0, MMU0}  (both already in a71.dsl; unchanged)
QCMS / WLANPD                           no ACPI device exists (see below); nothing to depend on
```

Already present in a71.dsl and reused, not redefined: PEP0 (:17),
MMU0 (:84), SCM0 (:31), PMIC. QWLN's `_DEP`/`_CRS` (incl. the
sisters-only MMIO2 `0x0C250000` flagged in PHASE3B) are lane-B
territory and untouched here.

**QCMS/WLANPD:** there is no ACPI `QCMS` or WLANPD device on
surya/a52q or in Moorea. qcsubsys creates the QCMS-bus WLAN child
(QCOM142B) under AMSS from INF registry data
(mb qcsubsys7150.inf:191-202 `AMSS_Children_MSM Desktop\0
_HID="QCOM142B"`), and "WLANPD" is its protection-domain info
(`AMSS_PDInfo` inf:186-189: PDName `msm/modem/wlan_pd` inf:505,
GUID `{AAC57310-BE12-4727-8523-76C215D1EC39}`). So the only ACPI
`_DEP` work for WLAN is AMSS's own (above); QWLN already depends
on PEP0/MMU0 only, exactly as sisters (surya:29406-29410).

## Per-node evidence

Verdicts: **ADOPT** = sister definition kept verbatim (surya
spelling), A71-traced or resource-less. **ADAPT** = A71-traced
device identity, sister resource block not copied (would invent).
**SKIP** = not an AMSS dependency / sister-only, not emitted.

### Direct AMSS _DEP entries

| Node | Sister definition | A71 DT evidence | Moorea INF (driver-bound) | Verdict |
|---|---|---|---|---|
| GLNK | surya:39168-39208 HID `QCOM148D`, `_DEP {RPEN}`, `_UID 0`, `_CRS` IRQs `483,204,608,481,202,606` Edge. a52q:50202-50242 HID `QCOM088D`, differs only in HID + 2 IRQs (`0xBE,0xBC`). | All 6 surya IRQs trace to SM7150: SMP2P mpss SPI451 (ml-dtsi:2911-2914), lpass SPI172 (:2870-2873), cdsp SPI576 (:2891-2894); GLINK edges modem SPI449 (:2606-2611), adsp SPI170 (:2370-2375), cdsp SPI574 (:2515-2519). Android identical (and-dtsi:1738,1773,1808). ACPI = SPI+32, same order. a52q's `190/188` are SM7125 SMP2P values — not A71. | `Drivers/SOC/Buses/GLINK/qcglink7150.inf:37` plain `ACPI\QCOM148D` | **ADOPT** verbatim (surya). Only node in the chain with a `_CRS`; zero IRQ overlap vs a71.dsl+extra-wlan (harness/programmatic check). |
| PILC | surya:29197-29204 HID `QCOM14DF`, `_STA 0x0F`, no `_DEP`/`_CRS`. a52q:40704-40707 HID `QCOM04DF`, no `_STA`. Sister `Scope (\_SB.PILC) _SUB` (surya:29636-29647) returns `IDPA7150` for SOID `0x01EF`. | Android: `pil_modem` compatible `qcom,pil-tz-generic` reg `0x4080000+0x100` (and-dtsi:2619-2621, firmware `modem` :2633, PAS id 4 :2638); `pil_adsp` lpass@62400000 (:2437-2457). Mainline: `remoteproc_mpss` PAS node (ml-dtsi:2577-2588), stub `pil_modem: mss@4080000` (:484-486). A71 enables all three remoteprocs (ml-a71:1621-1631). | `Drivers/SOC/HexagonLoader/qcpil7150.inf:44` plain `ACPI\QCOM14DF` | **ADOPT** header + `_STA` (surya). No `_SUB` Scope copied: `\_SB.SOID` absent in a71.dsl and the sister method returns `IDPA7150`, wrong for SEC07150. No resources invented (sister has none). |
| RFS0 | surya:39233-39272 HID `QCOM1417`, `_DEP {IPC0}`, `_CRS` = 3 dummy `Memory32Fixed` (`0x88888888/0x99999999` etc.) overwritten from `\_SB.RMTB/RMTX/RFMB/RFMS/RFAB/RFAS`; the `Scope` `_STA` (surya:39274-39287) needs `SOID`/`PLST`. a52q:50267-50306 identical shape, HID `QCOM0817`. **The six `\_SB.RMT*`/`RF*` names are dummy constants (`0xAAAAAAAA`…) defined once (surya:92-97) and never assigned anywhere in either sister DSDT** — the stock `_CRS` is a placeholder. | Android: `qcom,rmtfs_sharedmem@0` reg `<0 0x200000>`, client-id 1 (and-dtsi:2482-2488) — a single shared-mem region; no 3-region RMT/RFM/RFA map traced in mainline (no rmtfs node), android, or r07. Mapping that one region onto any sister slot would be invented. | `Drivers/Cellular/RemoteFS/{Normal,ExternalFS1FS2,ReadOnlyFS1FS2}/qcremotefs7150.inf:43` plain `ACPI\QCOM1417` (all three variants; which variant ships is a BSP-packaging decision, not ACPI) | **ADAPT**: emit HID/`_SUB`/`_DEP` header only; **omit `_CRS` and the SOID/PLST `_STA`** (documented in fragment). Device identity is traced on 3 sources; resources are not, so none are emitted. |
| RPEN | surya:29191-29195 HID `QCOM14E0`, alias `_SUB`, no `_DEP`/`_CRS`. a52q:40698-40702 HID `QCOM04E0`. | No reset-protection DT node found (searched reset-protect/imem terms in ml/and/r07). Nearest traced substrate: `qcom,msm-imem@146aa000` (and-dtsi:1023-1025) + `restart@0xc264000` pshold (:1071-1074), apps_rsc mailbox (:1544-1547). Indirect only — flagged, not resolved. | `Drivers/SOC/ResetPower/ResetProtectionEnabler/qcrpen7150.inf:35` plain `ACPI\QCOM14E0` | **ADOPT** header (resource-less in both sisters; nothing to invent). DT substrate evidence is indirect. |
| SSDD | surya:29560-29570 HID `QCOM1422`, alias `_SUB`, `_DEP {GLNK,PDSR,TFTP}`, no `_CRS`. a52q:41063-41073 HID `QCOM0822`. | A71 enables ADSP/CDSP/MPSS remoteprocs (ml-a71:1621-1631) — the subsystems SSDD groups in qcsubsys. No standalone DT node (Windows-side grouping device). | `qcsubsys7150.inf:50` (16299 `SUBSYS_TI_Device`) / `:68` (18912 `SUBSYS_Device`), plain `ACPI\QCOM1422` — same combined-subsystem driver as ADSP/CDSP/SPSS | **ADOPT** header, conditional on transitive PDSR/TFTP/IPC0 (below), which are adopted. |

### Transitive closure (required by the _DEP packages above)

| Node | Sister definition | A71 DT evidence | Moorea INF | Verdict |
|---|---|---|---|---|
| IPC0 | surya:39158-39166 HID `QCOM140E`, alias `_SUB`, `_DEP {GLNK}`, no `_CRS`. a52q:50192-50200 HID `QCOM080E`. | GLink `IPCRTR` channels on modem/adsp/cdsp edges (and-dtsi:1744,1779,1814) — IPC-router is the GLNK transport in DT terms. | `Drivers/Cellular/IPCRouter/qcipcrouter7150.inf:41` plain `ACPI\QCOM140E` | **ADOPT** header. |
| PDSR | surya:29582-29592 HID `QCOM14DC`, alias `_SUB`, `_DEP {PEP0,GLNK,IPC0}`, no `_CRS`. a52q:41085-41094 HID `QCOM04DC`. | Protection domains named in DT: `qcom,protection-domain = "avs/audio","msm/adsp/audio_pd"` (ml-dtsi:2387,2393,2411,2425). | `Drivers/Subsystems/ProtectionDomainServiceRegistry/qcpdsr.inf:44` (:16299) + `:47` (:19041), plain `ACPI\QCOM14DC` | **ADOPT** header. |
| TFTP | surya:29626-29634 HID `QCOM148B`, alias `_SUB`, `_DEP {IPC0}`, no `_CRS`. a52q:41177-41185 HID `QCOM048B`. | **No TFTP node in any A71 DT searched** (ml-dtsi, ml-a71, and-dtsi, r07) — firmware download in DT is PIL-TZ (see PIL/TZ below); TFTP is the Windows-side GLNK/IPC transport. Absence preserved. | `Drivers/SOC/Transports/QcTftpKmdf.inf:34` plain `ACPI\QCOM148B`; qcsubsys requires the TFTP interface for AMSS image loading (qcsubsys7150.inf:402, omitted detail in PIL/TZ) | **ADOPT** header only (resource-less; flagged DT-absence). Needed verbatim by SSDD's sister `_DEP`. |

### SKIP (considered, not emitted)

| Node | Why skipped |
|---|---|
| ARPC (`QCOM1460`, surya:39210-39220, `_DEP {MMU0,GLNK,SCM0}`) | Not an AMSS dependency. It is in ADSP/CDSP `_DEP` (surya:29223-29232, 29596-29605) — reverse direction. Belongs to a future ADSP/CDSP lane; all its deps exist in a71.dsl + this fragment. |
| ADSP (`QCOM141D`, surya:29221) / CDSP (`QCOM1423`, surya:29594) | Sibling subsystems, not AMSS deps (they depend on SSDD/PILC/GLNK/ARPC…). Their `_CRS` IRQs do trace to A71 (ADSP `0xC2`=194 → SPI162 adsp wdog ml-dtsi:2346; CDSP `0x262`=610 → SPI578 ml-dtsi:2492) — noted for that future lane, not emitted here. |
| MPTM (`QCOM14AF`, surya:29572-29580) | `_DEP {AMSS}` — depends on AMSS, not vice versa. |
| TREE (`QCOM1476`, surya:39029-39054) | IPA-lane device (`_DEP` of IPA, surya:39291-39300); its `_CRS` is the same dummy-placeholder pattern as RFS0 (`0xDEADBEEF` ← `\_SB.TCMA`). Not in AMSS chain. |
| RFS0 `_CRS`; PILC/AMSS sister `Scope _SUB` methods (surya:29636-29665); RFS0/WRST `Scope _STA` (surya:29515-29528, 39274-39287) | All reference `\_SB.SOID`/`\_SB.PLST`/`\_SB.RMTB`… names absent from a71.dsl (and the PILC/AMSS `_SUB` returns `IDPA7150`). Copying them either breaks the merge compile or invents values. Omitted; documented as phase-4 follow-ups if SOID/PLST are ever added by the a71.dsl owner. |

Counts: **ADOPT 7** (GLNK, PILC, RPEN, SSDD, IPC0, PDSR, TFTP),
**ADAPT 1** (RFS0 header-only), **SKIP 5 nodes** (ARPC, ADSP,
CDSP, MPTM, TREE) + the sub-parts above. Emitted devices: 8.

HID-spelling rule applied throughout: surya spellings
(`QCOM14xx/148x/149x`) are the SM7150/Morea ones matching Moorea
INF Models lines; every a52q spelling (`QCOM04xx/08xx`, SM7125
family) differs and would not bind the Moorea 7150 INFs.
Conflicts preserved in the table, surya kept per-node.

## Duplicate / existence proof

Programmatic (in `scripts/test-amss-acpi.py`, log
`logs/phase-amss-pyharness.log`): Device-name sets of the three
source files — a71.dsl vs extra-wlan-bt.dsl vs extra-amss-deps.dsl
— have **zero pairwise intersection** (`{UAR4,BTH0,AMSS,QWLN,COEX}`
and `{RPEN,GLNK,IPC0,PILC,PDSR,TFTP,SSDD,RFS0}` added). All 32
`_DEP` targets in the merged namespace resolve to a defined
device/power-resource. GLNK's 6 IRQs `{483,204,608,481,202,606}`
overlap nothing in a71.dsl or extra-wlan-bt.dsl. `SEC07150`
present via `\_SB.PSUB`.

## qcsubsys INF (QCOM141E / AMSS)

Source: mb `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`,
UTF-16LE BOM (`ff fe`), 41996 bytes, CRLF. Models BEFORE (both
install sections, identical shape):

- 16299 section: `:55` MSM `…&SUBSYS_IDP07150`, `:56` MSM
  `…&SUBSYS_QRD07150`, `:57-58` NMODEM/APQ `…&SUBSYS_IDPA7150/QRDA7150`,
  `:59` plain `ACPI\QCOM141E`.
- 18912 section: `:73-77` same with `SUBSYS_Device_AMSS_MSM_MQBI`.

Gap (PHASE3B #2): with the fragment's AMSS `_SUB=SEC07150`, the
exact-match ID `ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` has no
Models line; bind would fall back to plain `ACPI\QCOM141E`.

Deliverable `patches/moorea-amss-subsys.patch` (decoded-text
unified diff, same form as `patches/moorea-a71-subsys.patch`):
adds exactly 2 lines — `…DEV_141E&SUBSYS_SEC07150` after `:55`
(MSM) and after `:73` (MSM_MQBI). A71 has a modem ⇒ MSM sections;
the NMODEM/APQ (`%AMSS_NM%`, IDPA7150) lines are deliberately
**not** duplicated. Verified: `git apply -p1` on a decoded temp
copy exits 0, UTF-16LE round-trip grep shows the 2 SEC lines and
no SEC NMODEM line — `logs/phase-amss-inf.log`. Patch sha256
`9ad0c807dec1729056964aceafbeca6dad0383cc282697f58598a948ed0b6203`.

**Needed script change (not made here)** — in
`scripts/patch-moorea-infs.py`: add
`"Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"` to
`TARGETS`, but the generic rule (duplicate every
`IDP07150|IDPA7150` line) must be special-cased for this file to
only duplicate lines matching `%AMSS.DeviceDesc%` +
`DEV_141E` + `&SUBSYS_IDP07150`. Unmodified generic logic would
also emit two bogus SEC07150 NMODEM/APQ lines (from `:57`/`:75`
IDPA7150) with the wrong install section. Alternatively apply
`patches/moorea-amss-subsys.patch` to a decoded copy and
re-encode UTF-16LE+BOM/CRLF, as verified in the log.

Note the other chain INFs (GLINK/PIL/RPEN/RemoteFS/IPCRouter/
PDSR/TFTP above) are all plain-HID — they need no SUBSYS edit;
only qcsubsys AMSS carries `&SUBSYS_` Models lines.

## PIL / TZ loading unknowns (preserved, not solved)

This lane fixes enumeration ordering (`_DEP`) and INF binding
only. Whether PIL/TZ-authenticated firmware loading works on
Windows/SM7150-A71 remains **unproven**:

- qcsubsys needs PIL-TZ + GLNK + TFTP interfaces for the AMSS
  image (qcsubsys7150.inf:402 `0\AMSS "Interfaces" =
  GUID_TFTP_INTERFACE, GUID_DEVINTERFACE_PIL_TZ,
  GUID_DEVINTERFACE_GLINK`; GUIDs :498-499), and the WLAN PD
  comes up via `AMSS_PDInfo` (`msm/modem/wlan_pd`,
  AAC57310-… :186-189,504-505) with firmware hash-mapped from
  `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` (:463-464).
- Firmware regions (INVENTORY/hakios PILDxe values, also
  ml-dtsi): modem `0x8D000000+0x8C00000` (ml-dtsi:376-379),
  ADSP `0x97F00000+0x2800000` (:304-307), CDSP
  `0x96100000+0x1E00000` (:371-374). **Conflict preserved:**
  the pre-overlay sdmmagpie base regions differ (modem
  `0x8B000000+0x8400000` and-dtsi:532-536, ADSP
  `0x95700000+0x1E00000` :550-554, CDSP `0x93900000+0x1E00000`
  :544-548), but the A71 r07 overlay overrides them to the
  INVENTORY/mainline values (r07:4139, :4155, :4163) — overlay
  wins for A71 EUR. No region is emitted in ACPI by this lane.
- DT loads via `qcom,pil-tz-generic` PAS (modem PAS id 4,
  and-dtsi:2620-2642). The Windows loader chain (qcpil +
  TFTP over GLNK/IPC0 + TZ auth) has no traced A71 success;
  RFS0 header-only (no `_CRS`) may also leave RemoteFS without
  its shared-memory windows. WLAN child creation therefore
  still depends on: PILC/GLNK/IPC0/TFTP drivers starting →
  AMSS image + WLAN PD up → QCMS child → qcwlan. Unproven.

## Exact phase-4 integration steps

1. **Include order.** In `acpi/a71.dsl` inside `Scope (\_SB)`,
   insert `acpi/extra-wlan-bt.dsl` contents followed by
   `acpi/extra-amss-deps.dsl` contents (both are self-contained
   `Scope (\_SB){…}` fragments — the merge `scripts/test-amss-acpi.py`
   proves, equivalent to PHASE3B step 1 for two fragments).
   Deps-before-wlan order also compiles (verified), but
   wlan-then-deps is canonical.
2. **AMSS `_DEP` edit** (do not skip — `extra-wlan-bt.dsl` was
   read-only for this lane). Line 82, replace:
   `Name (_DEP, Package (One) { \_SB.PEP0 })`
   with:
   `Name (_DEP, Package (0x06) { \_SB.PEP0, \_SB.GLNK, \_SB.PILC, \_SB.RFS0, \_SB.RPEN, \_SB.SSDD })`
   (cumulative: keeps the proven phase-3b PEP0 entry, adds the
   sister 5. Sister-verbatim alternative is the 5-entry package
   without PEP0, surya:29382-29389 — either compiles; cumulative
   measured AML 3958 bytes, `logs/phase-amss-dep-edit.log`.)
   Also refresh the stale comments at extra-wlan-bt.dsl:16-18
   and :74-76 ("_DEP trimmed … TODO") to point at this audit.
   No other _DEP changes: QWLN `{PEP0,MMU0}` (extra-wlan-bt:99)
   already resolves; UAR4/BTH0 deps unchanged.
3. **INF patch.** Make the script change described above (or
   apply `patches/moorea-amss-subsys.patch` to the decoded
   qcsubsys INF and re-encode UTF-16LE), in
   `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`.
   Re-run the INF audit (`scripts/audit-infs.py` pattern) after.
4. **Re-verify:** `python3 scripts/test-amss-acpi.py` → expect
   all PASS (after step 2 the merged AML grows to ~3958 bytes;
   harness asserts only 0 errors/dupes/_DEPs/SEC07150).
5. **Phase-4 follow-ups, in order:** (a) PIL/TFTP loader chain
   test (blocker above) — without it AMSS deps enumerate but
   the modem/WLAN PD may never start; (b) RFS0 real `_CRS`
   regions (RMT/RFM/RFA) if RemoteFS start requires them;
   (c) ADSP/CDSP/ARPC lane (SKIP list) if audio/compute wanted;
   (d) QWLN MMIO2 `0x0C250000` confirm/drop (PHASE3B #7);
   (e) PEP0/PMIC real bodies only once the chain starts.

## Blockers (remaining)

1. AMSS `_DEP` restoration + fragment include are documented,
   not applied (a71.dsl / extra-wlan-bt.dsl owned by other
   lanes). Until applied, AMSS starts with `{PEP0}` only.
2. qcsubsys SEC07150 INF line exists only as
   `patches/moorea-amss-subsys.patch` (verified on temp copy);
   `scripts/patch-moorea-infs.py` needs the special-case change
   above before a normal BSP patch run emits it.
3. PIL/TZ/TFTP firmware loading, WLAN PD startup, RFS0 `_CRS`,
   and suspend/power bodies: unproven (see PIL/TZ section).
   Enumeration ≠ start: header-only deps (RPEN/PDSR/TFTP/IPC0/
   PILC) start only if their Moorea drivers accept resource-less
   devices — true on sisters (identical headers), unproven on A71.
